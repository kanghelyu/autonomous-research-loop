"""The verification battery.

Nine channels, each returning PASS / FAIL / WAIVED / SKIP with machine-readable
evidence. The battery exists to make three failure modes impossible to hide.
All three are taken from the PRBench taxonomy of agent failures:

  fabricated data        -> determinism + hardcode_scan + probe_sensitivity
  formula implementation -> symbolic_identity + independent_recompute
  algorithm fidelity     -> limits_special_cases + counterexample_search
  silently weakened goal -> lean_kernel + lean_statement_fidelity + lean_obligations

A claim is marked "verified" only when it survives the structural channels
(execution integrity) AND at least one independent mathematical channel.
"""
from __future__ import annotations

import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import time

# sympy is optional. The docs promise that a missing dependency degrades the
# affected channels to SKIP rather than breaking the tool, and that promise was
# false: importing sympy at module level meant a machine without it could not
# run `ar` at all -- `ar --help` raised ImportError. A dependency that is
# genuinely optional must not be imported as if it were required.
try:
    import sympy as sp
    from . import symbolic as symb
except ImportError:  # pragma: no cover - exercised by running without sympy
    sp = None
    symb = None

from . import exec as ex
from . import lean as leanch
from . import roundtrip as rt

#: Returned by every channel that needs sympy when sympy is unavailable.
#: SKIP, never FAIL: an absent tool is not a refuted claim, and SKIP does not
#: satisfy `_aggregate`, so the claim stays open instead of being blessed.
NO_SYMPY = {
    "status": "SKIP",
    "why": "sympy is not importable in this interpreter, so this channel cannot "
           "run; install it with `python -m pip install sympy`. The claim stays "
           "open rather than being treated as verified or refuted.",
}


def _parse(text: str, free: list[str], assumptions=None):
    """Parse a claim expression.

    Delegates to `symbolic.parse` so that the symbol-assumption logic exists in
    exactly one place. The previous local version here built integer symbols and
    then overwrote them with plain ones, silently discarding every assumption;
    that bug is the root cause of the symbolic channel hanging. See
    references/pitfalls.md, item 15.
    """
    if symb is None:
        raise RuntimeError("sympy is unavailable in this interpreter")
    return symb.parse(text, free, assumptions)


def _rel_err(a, b) -> float:
    a, b = sp.N(a, 30), sp.N(b, 30)
    if a == b:
        return 0.0
    denom = max(abs(a), abs(b), sp.Float(1e-30))
    return float(abs(sp.N(a - b, 30) / denom))


# ---------------------------------------------------------------- structural
def ch_determinism(run, claim) -> dict:
    script = run.root / claim["script"]
    if not script.exists():
        return {"status": "SKIP", "why": f"script missing: {claim['script']}"}
    a = ex.run_script(run, script, claim["artifact"] + ".rerun_a", probe=False)
    b = ex.run_script(run, script, claim["artifact"] + ".rerun_b", probe=False)
    same = a["out_sha"] == b["out_sha"] and a["out_sha"] is not None
    return {
        "status": "PASS" if same else "FAIL",
        "why": ("two reruns produced byte-identical output" if same
                else "reruns disagree; the result is not reproducible"),
        "evidence": {"sha_a": a["out_sha"], "sha_b": b["out_sha"]},
    }


def ch_hardcode(run, claim) -> dict:
    """A genuinely computed table does not have its own values typed into the source."""
    rec = ex.get_provenance(run, claim["artifact"])
    if not rec:
        return {"status": "SKIP", "why": "no provenance record"}
    if not rec.get("out_sha"):
        return {"status": "SKIP",
                "why": "the recorded run did not produce a fresh output file, so there is "
                       "nothing this run can vouch for"}
    out_p = run.root / rec["out"]
    sp_ = run.root / rec["script"]
    script_p = sp_ if sp_.exists() else pathlib.Path(rec["script"])
    if not out_p.exists() or not script_p.exists():
        return {"status": "SKIP", "why": "artifact or script file missing"}
    src = script_p.read_text(encoding="utf-8")
    lits = ex.numeric_literals(out_p.read_text(encoding="utf-8"), run.meta["budgets"]["hardcode_sig_digits"])
    if not lits:
        return {"status": "PASS", "why": "no high-precision literal in the output could be hardcoded",
                "evidence": {"literals": 0}}
    hits = [s for s in lits if s in src]
    ratio = len(hits) / len(lits)
    ok = ratio < 0.5
    return {
        "status": "PASS" if ok else "FAIL",
        "why": (f"{len(hits)}/{len(lits)} output literals appear verbatim in the script source"
                + ("" if ok else "; classified as fabricated output")),
        "evidence": {"literals": len(lits), "in_source": len(hits),
                     "ratio": round(ratio, 3), "sample": hits[:5]},
    }


def ch_probe(run, claim) -> dict:
    if claim.get("probe_waiver"):
        return {"status": "WAIVED", "why": claim["probe_waiver"]}
    script = run.root / claim["script"]
    if not script.exists():
        return {"status": "SKIP", "why": "script missing"}
    base = ex.get_provenance(run, claim["artifact"])
    p = ex.run_script(run, script, claim["artifact"] + ".probe", probe=True)
    if p["out_sha"] is None:
        return {"status": "FAIL", "why": "probe run produced no output"}
    changed = base is None or p["out_sha"] != base["out_sha"]
    return {
        "status": "PASS" if changed else "FAIL",
        "why": ("perturbing a parameter changed the output, so the numbers are computed"
                if changed else
                "output is byte-identical under perturbation; suspected hardcoding or no real computation"),
        "evidence": {"base_sha": base["out_sha"] if base else None, "probe_sha": p["out_sha"]},
    }


# ------------------------------------------------------------------- symbolic
def ch_symbolic_identity(claim, tol, timeout: float | None = None) -> dict:
    """Prove or refute an identity symbolically, inside a bounded worker process.

    A naive `simplify(lhs - rhs)` gives false negatives on summation
    identities: `Sum(binomial(n,k)^2,(k,0,n)) - binomial(2*n,n)` leaves a
    gamma/factorial difference that is identically zero but does not simplify
    to 0. So the check escalates through a ladder; see `symbolic.LADDER`.

    The decision runs in a subprocess with a wall-clock deadline. A single
    sympy call cannot be interrupted from inside the process, and the observed
    failure was a `combsimp` call that never returned, wedging the whole run.
    A killed decision is reported as SKIP -- never PASS, never FAIL -- because
    an unfinished computation is evidence of nothing. SKIP does not satisfy
    `_aggregate`, so the claim stays open rather than being silently blessed.
    """
    sym = claim.get("sympy") or {}
    if not (sym.get("lhs") and sym.get("rhs")):
        return {"status": "SKIP", "why": "sympy.lhs / sympy.rhs not declared"}
    if sp is None:
        return dict(NO_SYMPY)
    free = sym.get("free", [])
    assumptions = sym.get("assumptions") or {}

    if timeout is None:
        timeout = float(os.environ.get("AR_SYMBOLIC_TIMEOUT_S", "120"))

    spec = {
        "lhs": sym["lhs"],
        "rhs": sym["rhs"],
        "free": free,
        "assumptions": assumptions,
        "max_seconds": max(1.0, timeout - 10.0),
    }
    work = pathlib.Path(tempfile.mkdtemp(prefix="ar-symbolic-"))
    proc = None
    try:
        spec_p = work / "spec.json"
        spec_p.write_text(json.dumps(spec, ensure_ascii=False), encoding="utf-8")

        env = dict(os.environ)
        pkg_root = str(pathlib.Path(__file__).resolve().parent.parent)
        env["PYTHONPATH"] = pkg_root + os.pathsep + env.get("PYTHONPATH", "")
        env["PYTHONDONTWRITEBYTECODE"] = "1"

        try:
            proc = subprocess.run(
                [sys.executable, "-m", "arlib.symbolic", str(spec_p)],
                capture_output=True, text=True, timeout=timeout, env=env, cwd=str(work),
            )
        except subprocess.TimeoutExpired:
            return {
                "status": "SKIP",
                "why": f"symbolic decision did not finish within {timeout:.0f}s and was killed; "
                       f"undecided, and an unfinished computation is not a refutation",
                "evidence": {"lhs": sym["lhs"], "rhs": sym["rhs"],
                             "assumptions": assumptions, "timeout_s": timeout},
            }
    finally:
        shutil.rmtree(work, ignore_errors=True)

    if proc is None or proc.returncode != 0:
        return {
            "status": "SKIP",
            "why": "symbolic worker failed: "
                   + (proc.stderr.strip()[:300] if proc else "no result"),
            "evidence": {"lhs": sym["lhs"], "rhs": sym["rhs"]},
        }
    try:
        out = json.loads(proc.stdout.strip().splitlines()[-1])
    except Exception as e:  # noqa: BLE001
        return {"status": "SKIP", "why": f"unreadable worker verdict: {e}",
                "evidence": {"stdout_tail": proc.stdout[-500:]}}
    out.setdefault("evidence", {})
    out["evidence"]["assumptions"] = assumptions
    return out


def ch_independent_recompute(run, claim, tol) -> dict:
    """Recompute the closed form with sympy and compare against the executed table."""
    sym = claim.get("sympy") or {}
    if not sym.get("rhs"):
        return {"status": "SKIP", "why": "sympy.rhs not declared"}
    if sp is None:
        return dict(NO_SYMPY)
    table = ex.load_table(run, claim["artifact"])
    if not table:
        return {"status": "SKIP", "why": "artifact table unreadable"}
    cols = table["columns"]
    params = claim.get("params", {})
    if not params:
        return {"status": "SKIP", "why": "params not declared"}
    free = list(params.keys())
    assumptions = sym.get("assumptions") or {}
    try:
        expr = _parse(sym["rhs"], free + sym.get("free", []), assumptions)
    except Exception as e:  # noqa: BLE001
        return {"status": "SKIP", "why": f"parse failed: {e}"}
    target_col = (claim.get("columns") or {}).get("rhs")
    if target_col not in cols:
        return {"status": "SKIP", "why": f"table has no column {target_col}"}
    # ...and neither may a PARAMETER be absent from the columns. The guard above covers
    # the target column and nothing else, while the loop below indexes each row by the
    # parameter names -- so one parameter that is not a column raised a `KeyError` out of
    # this channel, out of `verify_claim`, and out of `run_battery`, which destroyed the
    # run's whole evidence chain: no verdicts written, no `verified=N failed=M open=K`
    # line, no `G4`. One malformed claim hid the single line this workflow treats as
    # proof integrity, and a battery that prints nothing is indistinguishable from one
    # that never ran.
    missing_cols = [k for k in free if k not in cols]
    if missing_cols:
        return {"status": "SKIP",
                "why": "table has no column(s) " + ", ".join(missing_cols)
                       + " declared in `params`"}

    # Substitution symbols must be built by the SAME rule as the parse symbols.
    # In sympy two symbols with the same name but different assumptions are
    # distinct objects, so substituting a bare `Symbol('n', integer=True)` into
    # an expression whose `n` was built with `nonnegative=True` silently matches
    # nothing and the row is skipped -- which would quietly reduce `checked` to 0
    # and turn the channel into a SKIP.
    subs_symbols = {k: symb.build_symbol(k, assumptions.get(k)) for k in free}

    worst, worst_row, checked = 0.0, None, 0
    for row in table["rows"]:
        rec = dict(zip(cols, row))
        subs = {subs_symbols[k]: sp.Integer(rec[k]) for k in free}
        try:
            expected = sp.N(expr.subs(subs), 30)
        except Exception:  # noqa: BLE001
            continue
        got = sp.N(rec[target_col], 30)
        e = _rel_err(got, expected)
        checked += 1
        if e > worst:
            worst = e
            worst_row = {"params": {k: rec[k] for k in free},
                         "table": str(got), "sympy": str(expected)}
    if checked == 0:
        return {"status": "SKIP", "why": "no comparable rows"}
    ok = worst <= tol

    # If the claim declares both an lhs and an rhs column, compare them directly.
    # This is the on-table form of the identity: it fails on the first row that
    # disagrees, which is exactly how a false conjecture gets refuted.
    lhs_col = (claim.get("columns") or {}).get("lhs")
    table_vs = None
    if lhs_col in cols:
        mismatch = None
        for row in table["rows"]:
            rec = dict(zip(cols, row))
            if sp.N(rec[lhs_col], 30) != sp.N(rec[target_col], 30):
                mismatch = {"params": {k: rec[k] for k in free},
                            lhs_col: str(rec[lhs_col]), target_col: str(rec[target_col])}
                break
        table_vs = {"columns": [lhs_col, target_col], "mismatch": mismatch,
                    "agree": mismatch is None}
        if mismatch is not None:
            ok = False

    return {
        "status": "PASS" if ok else "FAIL",
        "why": (f"{checked} row(s) independently recomputed, max relative error {worst:.3e}"
                + ("" if ok else "; the claim does not survive recomputation")),
        "evidence": {"checked": checked, "max_rel_err": worst, "worst": worst_row,
                     "lhs_vs_rhs": table_vs},
    }


def ch_limits(claim, tol) -> dict:
    limits = claim.get("limits") or []
    if not limits:
        return {"status": "SKIP", "why": "limits not declared"}
    if sp is None:
        return dict(NO_SYMPY)
    results, all_ok = [], True
    for item in limits:
        var = item["var"]
        try:
            lhs = _parse(item["lhs"], [var] + item.get("free", []))
            rhs = _parse(item["rhs"], item.get("free", []))
            got = sp.limit(lhs, sp.Symbol(var), sp.sympify(item["to"]))
            diff = sp.simplify(got - rhs)
            ok = diff == 0
        except Exception as e:  # noqa: BLE001
            ok, got, diff = False, None, str(e)
        all_ok &= ok
        results.append({"desc": item.get("desc", f"{var} -> {item['to']}"),
                        "ok": ok, "limit": str(got), "diff": str(diff)})
    return {"status": "PASS" if all_ok else "FAIL",
            "why": f"{len(results)} limit / special-case check(s)", "evidence": results}


def ch_counterexample(run, claim) -> dict:
    ce = claim.get("counterexample_search")
    if not ce:
        return {"status": "SKIP", "why": "no counterexample search scheduled"}
    script = run.root / ce["script"]
    if not script.exists():
        return {"status": "SKIP", "why": f"counterexample script missing: {ce['script']}"}
    art = ce.get("artifact", claim["id"] + "_CE")
    rec = ex.run_script(run, script, art, probe=False)
    if rec["exit"] != 0:
        return {"status": "FAIL", "why": f"counterexample search exited {rec['exit']}",
                "evidence": {"stderr": rec["stderr_tail"]}}
    table = ex.load_table(run, art) or {}
    found = table.get("counterexample")
    if found:
        return {"status": "FAIL", "why": "counterexample search found a counterexample",
                "evidence": found}

    # A search that has never failed on anything is not evidence that the claim has no
    # counterexample -- it is a search that cannot fire, and its silence is worth
    # nothing. So the search must exhibit its teeth: the SAME search applied to nearby
    # FALSE statements, each reported with the counterexample it did find there.
    #
    # Measured on a real run: 28 of 36 claims declared a counterexample search, the
    # engine read two keys (`counterexample`, `scope`), and never asked whether the
    # search could fail. The artifacts carried hand-rolled variants of this idea
    # (`teeth_below_threshold`, `f1_certificate_hits`, ...) under three different names,
    # so none of them was checkable.
    teeth = table.get("teeth")
    if isinstance(teeth, dict):
        teeth = [teeth]
    if not teeth:
        return {"status": "SKIP",
                "why": "UNEVIDENCED: the search reports no `teeth`. A counterexample "
                       "search that has never been shown to fail on anything does not "
                       "evidence the absence of a counterexample -- report `teeth`: a "
                       "list of {statement, counterexample} for nearby FALSE statements, "
                       "each carrying the counterexample the same search found there",
                "evidence": {"scope": table.get("scope")}}
    toothless = [t for t in teeth
                 if not (isinstance(t, dict) and t.get("counterexample"))]
    if toothless:
        return {"status": "FAIL",
                "why": f"the search has no teeth: it did not find the counterexample of "
                       f"{len(toothless)} of its {len(teeth)} teeth test(s), so its "
                       f"silence on the claim is not evidence of anything",
                "evidence": {"toothless": toothless[:3]}}
    return {"status": "PASS",
            "why": f"no counterexample found (search scope: {table.get('scope', 'n/a')}); "
                   f"teeth: {len(teeth)} false neighbour(s) the same search did refute",
            "evidence": {"scope": table.get("scope"), "teeth": len(teeth)}}


# --------------------------------------------------------------- Lean channels
def ch_lean_kernel(run, claim) -> dict:
    return leanch.check(run, claim)


def ch_statement_fidelity(run, claim) -> dict:
    """Anchor + back-translation + too-weak probe, aggregated to the worst verdict.

    This is the channel that stops an LLM from silently weakening a statement
    until it compiles. It cannot be satisfied by asserting success.
    """
    if not claim.get("lean"):
        return {"status": "SKIP", "why": "lean channel not declared"}
    rep = rt.fidelity_report(run, claim)
    parts = {"anchor": rep["anchor"], "roundtrip": rep["roundtrip"], "too_weak": rep["too_weak"]}
    fails = [k for k, v in parts.items() if v["status"] == "FAIL"]
    if fails:
        return {
            "status": "FAIL",
            "why": "; ".join(f"[{k}] {parts[k]['why']}" for k in fails),
            "evidence": {k: parts[k].get("evidence") for k in fails},
        }
    if all(parts[k]["status"] == "SKIP" for k in parts):
        return {"status": "SKIP", "why": "; ".join(parts[k]["why"] for k in parts)}
    return {
        "status": "PASS",
        "why": "anchors preserved, back-translation agrees with the original, no weak tactic closes it",
        "evidence": {k: parts[k].get("evidence") for k in parts if parts[k]["status"] == "PASS"},
    }


def ch_obligations(run, claim) -> dict:
    if not claim.get("lean"):
        return {"status": "SKIP", "why": "lean channel not declared"}
    lake, mathlib = leanch.find_lake(), leanch.find_mathlib()
    spec = claim.get("lean") or {}
    src_p = run.root / spec["file"] if spec.get("file") else None
    src = src_p.read_text(encoding="utf-8") if src_p and src_p.exists() else ""
    led = rt.obligation_ledger(run, claim, lake, mathlib, src)
    if led["status"] == "SKIP":
        return {"status": "SKIP", "why": led["why"]}
    return {"status": led["status"], "why": led["why"], "evidence": led}


# ---------------------------------------------------------------------- driver
STRUCTURAL = ("determinism", "hardcode_scan", "probe_sensitivity")
INDEPENDENT = ("lean_kernel", "lean_statement_fidelity", "lean_obligations",
               "symbolic_identity", "independent_recompute", "limits_special_cases")


def verify_claim(run, claim) -> dict:
    tol = run.meta["budgets"]["tolerance"]
    channels = {}
    cid = claim.get("id")
    has_script = bool(claim.get("script"))

    def _ch(name, fn):
        """Run one channel with a start/finish beat around it.

        A channel that wedges must be identifiable by name from progress.log
        alone. Without this, a stalled battery is a single opaque gap.
        """
        run.heartbeat("channel", result="start", id=cid, channel=name)
        t0 = time.time()
        try:
            v = fn()
        except Exception as e:  # noqa: BLE001
            # A channel that raises is RECORDED, not propagated. The claim's other
            # channels are evidence about the claim, and losing them would punish a
            # claim for one channel's defect. `SKIP` is this file's existing word for
            # "the check could not be performed" (see the parse, column and
            # no-comparable-rows guards above); the exception's own words go into
            # `why`, so a sweep can grep `raised` and find every occurrence instead of
            # trusting that none exists.
            v = {"status": "SKIP",
                 "why": f"channel raised {type(e).__name__}: {e}"}
        run.heartbeat("channel", result=v["status"], id=cid, channel=name,
                      seconds=round(time.time() - t0, 2))
        return v

    if claim.get("kind") != "context":
        if has_script:
            channels["determinism"] = _ch("determinism", lambda: ch_determinism(run, claim))
            channels["hardcode_scan"] = _ch("hardcode_scan", lambda: ch_hardcode(run, claim))
            channels["probe_sensitivity"] = _ch("probe_sensitivity", lambda: ch_probe(run, claim))
        channels["lean_kernel"] = _ch("lean_kernel", lambda: ch_lean_kernel(run, claim))
        channels["lean_statement_fidelity"] = _ch("lean_statement_fidelity",
                                                  lambda: ch_statement_fidelity(run, claim))
        channels["lean_obligations"] = _ch("lean_obligations", lambda: ch_obligations(run, claim))
        channels["symbolic_identity"] = _ch("symbolic_identity", lambda: ch_symbolic_identity(claim, tol))
        channels["independent_recompute"] = _ch("independent_recompute",
                                                lambda: ch_independent_recompute(run, claim, tol))
        channels["limits_special_cases"] = _ch("limits_special_cases", lambda: ch_limits(claim, tol))
        channels["counterexample_search"] = _ch("counterexample_search", lambda: ch_counterexample(run, claim))
        # Last, because it reads its siblings' verdicts. Its FAIL is handled explicitly in
        # `_aggregate`: it belongs to neither STRUCTURAL nor INDEPENDENT, and a channel
        # whose FAIL is silently ignored is a channel that does nothing.
        channels["prose_vs_scope"] = _ch("prose_vs_scope",
                                         lambda: ch_prose_vs_scope(claim, channels))

    status = "context" if claim.get("kind") == "context" else _aggregate(channels, has_script)
    claim["channels"] = {k: {"status": v["status"], "why": v["why"]} for k, v in channels.items()}
    claim["status"] = status
    claim["channel_evidence"] = channels
    return claim


def _aggregate(channels, has_script: bool) -> str:
    if channels.get("counterexample_search", {}).get("status") == "FAIL":
        return "failed"
    if any(channels.get(k, {}).get("status") == "FAIL" for k in STRUCTURAL + INDEPENDENT):
        return "failed"
    # A claim whose own prose asserts a proof that its channels did not produce is not
    # `open` (nothing is unfinished -- the evidence came in) and not `verified`. It is
    # failed, and it fails here rather than in a refusal so that the run keeps its other
    # claims and the deliverable names this one.
    if channels.get("prose_vs_scope", {}).get("status") == "FAIL":
        return "failed"
    structural_ok = [k for k in STRUCTURAL if channels.get(k, {}).get("status") in ("PASS", "WAIVED")]
    independent_ok = [k for k in INDEPENDENT if channels.get(k, {}).get("status") == "PASS"]
    if has_script and len(structural_ok) < 2:
        return "open"
    if not independent_ok:
        return "open"
    return "verified"


#: Words that assert a proof. Deliberately broad: a claim whose own text says
#: "THEOREM" or "is proved" and whose declared kind is not `formal` is a proof
#: obligation that has been routed away from the kernel, and every false positive
#: here pushes toward the two honest resolutions (write the proof, or stop claiming
#: one). Kept next to the refusal it feeds so the two cannot drift apart.
PROOF_WORDS = re.compile(
    r"\b("
    r"theorem|lemma|proposition|corollary|"
    r"is proved|are proved|proved,? not|was proved|"
    r"we prove|proves that|proves the|proof of|the proof|"
    r"formaliz\w*|qed|"
    r"closes? the (?:obligation|gap|load-bearing gap)"
    r")\b"
    # A universal quantifier is a proof claim too: "for every n" asserted over a claim
    # that was checked on n = 1..7 says more than the table did. Restricted to the
    # single-letter variables mathematical prose actually uses, so that "for all
    # practical purposes" is not matched.
    r"|\bfor (?:every|all) [nkmdijxyz]\b|∀",
    re.I)


def proof_claims_misdeclared(run) -> list:
    """Claims whose own text asserts a proof while their kind says otherwise.

    Returns ``[(id, kind, matched_word)]``. Only `formal` is exempt: it is the one
    kind whose contract already requires a Lean statement, and `ar verify` refuses a
    `formal` claim without one. Everything else -- `numeric`, `identity`,
    `conjecture` -- is verified on channels that cannot distinguish a theorem from a
    numerical instance of it, which is exactly the gap this closes.

    This is the registration-time half of the check; `ch_prose_vs_scope` is the
    measurement-time half. This one keys on the *declared* `kind` because at
    registration nothing has been measured yet; that one keys on the strength the
    channels actually produced, so it also catches a claim that declares `formal` to
    get past this check and then fails to reach `symbolic`. `gaps` is scanned as well
    as `statement` and `comment`: in practice the gaps are where the universal
    quantifier sits ("this covers n >= 3"), and it is free text like the rest.
    """
    out = []
    for c in run.claims():
        kind = c.get("kind")
        if kind in ("formal", "context"):
            continue
        text = " ".join(str(c.get(k) or "")
                        for k in ("statement", "comment", "gaps", "latex"))
        m = PROOF_WORDS.search(text)
        if m:
            out.append((c.get("id"), kind, m.group(0).strip().lower()))
    return out


def ch_prose_vs_scope(claim, channels) -> dict:
    """Does the claim's own prose assert more than its channels established?

    The mirror of `lean_statement_fidelity`, one level up. That channel exists because
    a green compile is not a proof of the intended statement; this one exists because a
    finite table is not a proof of the theorem the *same claim's comment* asserts. Both
    are fidelity checks between a claim and its evidence.

    Measured on a real ledger, claim C13 of `ar-run-masa-uniqueness`: the frozen `latex`
    is a true statement about one instance (`diag(3,2,1)`, `spec = {-24,...}`), the
    unfrozen `comment` presents that instance as "THE SINGLE COMPUTATIONAL INGREDIENT OF
    THE GENERIC-UNIQUENESS THEOREM" and sketches an inference that does not hold, the
    three Lean channels `SKIP`, and the claim came back `verified`. The comment is the
    field a reader is most likely to read, and rewriting it moved no hashed byte.

    It only fires below `symbolic`: an identity decided over its declared domain is a
    proof there, and a kernel-checked statement is a proof outright, so both are
    entitled to proof wording. A `lean` block also waives it, because then the kernel
    channels are the ones judging the prose and this channel would be second-guessing
    them.
    """
    scope = scope_of({"channels": channels})
    if not scope_below(scope, "symbolic"):
        return {"status": "PASS",
                "why": f"the prose and the evidence agree at {scope} strength"}
    if claim.get("lean"):
        return {"status": "WAIVED",
                "why": "declares a lean block: the kernel channels judge the statement"}
    text = " ".join(str(claim.get(k) or "")
                    for k in ("statement", "comment", "gaps", "latex"))
    m = PROOF_WORDS.search(text)
    if not m:
        return {"status": "PASS",
                "why": f"no proof claim in the prose, and the evidence is {scope}"}
    return {"status": "FAIL",
            "why": f"the claim's own text asserts a proof ({m.group(0).strip()!r}) while "
                   f"its channels only establish {scope}. Either add the proof -- a "
                   f"`lean` block, or a symbolic decision over the declared domain -- or "
                   f"reword the claim so it stops claiming one. A finite table is not a "
                   f"theorem, and this is the field a reader reads first"}


#: The three channels a Lean declaration is judged by. All three must pass before a
#: claim counts as kernel-checked: `lean_kernel` alone says the file compiled, not that
#: it states the claim (`lean_statement_fidelity`) or that the proof left nothing behind
#: (`lean_obligations`).
KERNEL_CHANNELS = ("lean_kernel", "lean_statement_fidelity", "lean_obligations")

#: Evidence strength, weakest first. Measured from channel verdicts -- never declared.
SCOPE_ORDER = ("none", "finite", "symbolic", "kernel")


def scope_of(claim) -> str:
    """The strongest kind of evidence this claim's channels actually produced.

    This exists because the engine used to count claims and never weigh them, and an
    unsupervised loop optimises what you measure. In one real run that produced 36
    claims, 27 were `numeric`, 32 had all three Lean channels `SKIP`, and 31 of those
    were still `verified` -- while 23 of them used the wording of a general theorem.
    The run spent 88% of its compute on the cheap channels and 12% on Lean, because a
    finite table passes in about ten minutes while a proof costs 141 seconds per
    compile and a `FAIL` drags the whole run down to `PARTIAL`.

    So strength is *measured* -- from what the channels did to executed artifacts and
    to a proof assistant -- never taken from `kind` (which the author writes) or from
    the prose (which can be reworded):

      kernel    all three Lean channels passed: a proof assistant checked the statement
      symbolic  a symbolic identity or limit was decided over the declared domain
      finite    only the numeric channels passed: a finite grid was computed
      none      nothing passed

    `symbolic` is strictly above `finite` because an identity decided for every value
    of the declared variables subsumes every table of instances of it, and `kernel` is
    above `symbolic` because the statement was checked by the kernel rather than by
    sympy.
    """
    ch = {k: (v or {}).get("status") for k, v in (claim.get("channels") or {}).items()}
    if ch and all(ch.get(k) == "PASS" for k in KERNEL_CHANNELS):
        return "kernel"
    if ch.get("symbolic_identity") == "PASS" or ch.get("limits_special_cases") == "PASS":
        return "symbolic"
    if any(v == "PASS" for v in ch.values()):
        return "finite"
    return "none"


def scope_below(got: str, want: str) -> bool:
    """Is the measured scope `got` strictly weaker than the required `want`?"""
    try:
        return SCOPE_ORDER.index(got) < SCOPE_ORDER.index(want)
    except ValueError:
        return True


def run_battery(run, require_freeze: bool = False) -> dict:
    # The criteria freeze. A sub-agent -- or the orchestrator -- could relax a
    # criterion to turn a FAIL into a PASS, and no report would say so. When a
    # freeze exists, the criteria are hashed and compared before any verdict is
    # produced; a change refuses the battery outright rather than recording
    # verdicts that were computed against a moved target.
    #
    # `require_freeze` makes the guard non-optional. Agent-mode runs pass True:
    # a run with no freeze has nothing protecting its criteria, so its verdicts
    # are not trustworthy and the battery refuses. Fixtures pass False, because
    # a smoke test exercises the *unfrozen* path on purpose.
    from . import dispatch as dp
    t = dp.tamper_check(run)
    if require_freeze and not t.get("frozen"):
        run.heartbeat("battery", result="refused", reason="no criteria freeze was taken")
        return {"refused": "no criteria freeze was taken; run `ar dispatch --freeze` "
                           "before verifying", "tamper": t, "claims": len(run.claims())}
    if t.get("frozen") and not t["ok"]:
        run.heartbeat("battery", result="refused", reason=t["reason"])
        return {"refused": t["reason"], "tamper": t, "claims": len(run.claims())}

    claims = run.claims()

    # A theorem (kind: formal) must be formalized. A formal claim that declares no
    # `lean` statement is not a verified theorem -- it is a void claim whose three
    # Lean channels all SKIP, which used to leave it silently `open` and let the
    # run drift toward PARTIAL/EXHAUSTED while the proof was never written. Refuse
    # the battery instead, naming the offending claim, so the loop cannot finish
    # without the formalizer having run. This is environment-independent: the agent
    # must at least *declare* the formalization, whether or not Mathlib is present
    # to compile it. A formal claim that declares `lean` but fails to compile is a
    # FAIL (handled below), not a refusal.
    formal_no_lean = [c.get("id") for c in claims
                      if c.get("kind") == "formal" and not c.get("lean")]
    if formal_no_lean:
        run.heartbeat("battery", result="refused",
                      reason="formal claim without a lean declaration")
        return {"refused": "formal claim(s) without a `lean` declaration: "
                           + ", ".join(formal_no_lean)
                           + "; a theorem (kind: formal) must declare its Lean statement -- "
                           "dispatch arl-formalizer, write the .lean file, then verify",
                "formal_no_lean": formal_no_lean, "claims": len(claims)}

    # The mirror image, and the reason the check above was not enough: it only fires
    # when the claim *says* it is formal. The declared kind is chosen by whoever
    # registers the claim, so a proof obligation routed to `numeric` walks past it.
    # Observed in a real run: of 36 claims, 15 had text reading "THEOREM ... E has
    # empty interior. The proof is soft ..." or "THE DIAGONAL ANSATZ IS PROVED, NOT
    # ASSUMED" while declared `kind: numeric`, with all three Lean channels SKIP and
    # `verified` awarded on the strength of a numerical instance. The engine counted
    # the note's headline theorem as established and never asked for a proof.
    #
    # So the check reads the claim's own words. It is a heuristic and it is meant to
    # be: every false positive here pushes toward writing the proof or dropping the
    # claim from the statement, which are the only two honest resolutions. The remedy
    # is never "reword it to get past the check" -- that is available, and it is a
    # decision the author has to make in the open.
    misdeclared = proof_claims_misdeclared(run)
    if misdeclared:
        ids = ", ".join(f"{cid} (kind {kind}, says {word!r})"
                        for cid, kind, word in misdeclared)
        run.heartbeat("battery", result="refused",
                      reason="claim asserting a proof but not declared formal",
                      claims=len(misdeclared))
        return {"refused": "claim(s) asserting a proof while declared something other "
                           "than `formal`: " + ids
                           + ". Either register it as `kind: formal` with a `lean` "
                             "block, or reword the claim so it does not claim a proof. "
                             "A numerical instance of a theorem is not the theorem, and "
                             "the numeric channels cannot tell the difference.",
                "proof_misdeclared": [c[0] for c in misdeclared],
                "claims": len(claims)}

    run.heartbeat("battery", result="start", claims=len(claims))
    out = []
    for i, c in enumerate(claims, 1):
        # ONE CLAIM MUST NOT BE ABLE TO KILL THE BATTERY. An exception used to propagate
        # out of this loop, so `rewrite_claims`, the counts and the `G4` line below never
        # ran: one malformed claim destroyed the run's evidence chain and the line that
        # reads `verified=N failed=M open=K` was never printed at all. A claim the battery
        # could not complete is recorded `open` with the exception's own words, so it can
        # never be counted verified, and it blocks `G4` -- deliberately, because a claim
        # whose verification apparatus crashed is not a claim that holds.
        try:
            run.heartbeat("battery.claim", result="start", id=c.get("id"),
                          index=f"{i}/{len(claims)}", kind=c.get("kind"))
            v = verify_claim(run, c)
            # Record the measured strength next to the verdicts it is derived from, on
            # every battery run: it cannot drift from them and the author cannot set it.
            v["scope"] = scope_of(v)
        except Exception as e:  # noqa: BLE001
            v = {"status": "open", "scope": "unknown",
                 "why": f"the battery could not complete this claim: "
                        f"{type(e).__name__}: {e}"}
        out.append(v)
        run.heartbeat("battery.claim", result=v["status"], id=c.get("id"),
                      scope=v["scope"])
    run.rewrite_claims(out)
    n = {s: sum(1 for c in out if c["status"] == s)
         for s in ("verified", "failed", "open", "context")}
    # G4 carries its evidence: the battery is the engine's own verdict, and the
    # counts are what "the battery ran and this is what it found" means. It has no
    # phase prerequisites (GATE_PHASE omits it) -- it is a program, not a research
    # phase -- but it still goes through `set_gate`, so there is one place where a
    # gate can be closed and one place where the prerequisites live.
    run.set_gate("G4", n["open"] == 0 and n["verified"] > 0,
                 note=f"verified={n['verified']} failed={n['failed']} open={n['open']}",
                 evidence=f"ar verify: verified={n['verified']} failed={n['failed']} "
                          f"open={n['open']}")
    run.heartbeat("battery", result="done", **n)
    return n


def claims_report(run) -> str:
    lines = []
    for c in run.claims():
        lines.append(f"[{c['status']:8s}] {c['id']}  {c.get('latex', '')}")
        for k, v in (c.get("channels") or {}).items():
            lines.append(f"            - {k:26s} {v['status']:6s} {v['why']}")
    return "\n".join(lines) if lines else "(no claims)"
