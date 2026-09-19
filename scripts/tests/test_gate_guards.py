#!/usr/bin/env python3
"""Tests for the two guards that a real run walked around (v1.7.0).

Both were found in the same run tree, and neither was a mathematics error:

1. **Every gate prerequisite lived in `cli.cmd_gate`.** A 23-line wrapper in a project
   directory called `Run.set_gate` directly -- its docstring claiming "in agent mode
   there is no CLI for those", which was false -- and closed G0..G6 with no evidence,
   no literature ledger, no dispatch ledger, no criteria freeze and no anchor. The
   checks are now on the object.

2. **The declared `kind` was taken at face value.** 14 of 36 claims asserted a proof in
   their own text ("THEOREM ... E has empty interior", "IS PROVED, NOT ASSUMED") while
   declared `numeric` or `identity`, so all three Lean channels `SKIP`ped and the
   numerical instance was `verified`. The claim's own words are now read.

Run from anywhere: `python3 scripts/tests/test_gate_guards.py`
"""
import contextlib
import io
import json
import pathlib
import shutil
import subprocess
import sys
import os
import tempfile

SKILL = pathlib.Path(__file__).resolve().parent.parent.parent
SCRIPTS = str(SKILL / "scripts")
sys.path.insert(0, SCRIPTS)

from arlib import state as st   # noqa: E402
from arlib import cli          # noqa: E402
from arlib import verify as vf  # noqa: E402

AR = SKILL / "scripts" / "ar"
fails = []


def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + ("" if cond else "  <- " + detail))
    if not cond:
        fails.append(name)


def call(*argv):
    """Run the CLI in-process and return its exit code.

    `SystemExit` is caught because argparse refuses a bad flag by exiting: without this,
    a single case with a deliberately invalid choice takes the whole test process with
    it and every later assertion silently never runs -- which is how the first version of
    the `--level nonsense` case failed, reporting the suite as broken at a point two
    sections before the real end.
    """
    buf, err = io.StringIO(), io.StringIO()
    try:
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(err):
            rc = cli.main(list(argv))
    except SystemExit as exc:
        rc = exc.code if isinstance(exc.code, int) else 2
    return rc, buf.getvalue(), err.getvalue()


def fresh():
    root = pathlib.Path(tempfile.mkdtemp(prefix="ar_gg_"))
    call("init", "--run", str(root), "--question", "does the guard live on the object?")
    return str(root)


# ---------------------------------------------------------------- 1. the bypass
run = fresh()
r = st.Run(run).load()

# The wrapper's first move: close a gate by calling the library, with no evidence.
try:
    r.set_gate("G1", True)
    check("direct set_gate without evidence is refused", False, "it was accepted")
except st.GateRefused as exc:
    check("direct set_gate without evidence is refused", "evidence" in str(exc), str(exc))

# With evidence, but with no literature pass recorded: still refused.
try:
    r.set_gate("G1", True, evidence="review/x.md")
    check("direct set_gate without a literature pass is refused", False, "accepted")
except st.GateRefused as exc:
    check("direct set_gate without a literature pass is refused",
          "literature pass" in str(exc), str(exc))

# G0 and the anchor, through the library.
try:
    r.set_gate("G0", True, evidence="workstreams/x")
    check("direct set_gate on G0 without an anchor is refused", False, "accepted")
except st.GateRefused as exc:
    check("direct set_gate on G0 without an anchor is refused",
          "none is written" in str(exc), str(exc))

# G7 through the library.
try:
    r.set_gate("G7", True, evidence="x")
    check("direct set_gate on the derived gate is refused", False, "accepted")
except st.GateRefused as exc:
    check("direct set_gate on the derived gate is refused",
          "derived" in str(exc), str(exc))

# No gate was actually changed by any of the refused attempts.
check("no refused attempt changed a gate flag",
      not any(st.Run(run).load().meta["gates"].values()), "a flag moved")

# The CLI and the library give the same refusal: one implementation, two callers.
rc, _, cli_err = call("gate", "--run", run, "--gate", "G1", "--ok", "true",
                      "--evidence", "review/x.md")
try:
    st.Run(run).load().set_gate("G1", True, evidence="review/x.md")
    lib_err = "(accepted)"
except st.GateRefused as exc:
    lib_err = str(exc)
check("CLI refusal and library refusal are the same text",
      cli_err.strip() == lib_err.strip(),
      f"cli={cli_err.strip()[:70]!r} lib={lib_err[:70]!r}")

# The one deliberate way past: a scripted plan must say why, and it is recorded.
r = st.Run(run).load()
r.set_gate("G2", True, scripted_reason="test: a scripted plan, no ledgers by design")
meta = st.Run(run).load().meta
check("a stated scripted bypass is allowed", meta["gates"]["G2"] is True)
check("the scripted bypass is recorded in the failure archive",
      any("scripted plan" in str(f.get("why")) for f in st.Run(run).load().failures()),
      "no archive entry")
check("the scripted bypass beats the heartbeat",
      "gate.scripted" in (pathlib.Path(run) / "progress.log").read_text(encoding="utf-8"))
# ... and one archive entry, not one per gate
r.set_gate("G6", True, scripted_reason="test: same reason")
n_scripted = len([f for f in st.Run(run).load().failures()
                  if "scripted plan" in str(f.get("why"))])
check("the scripted bypass logs one archive entry per run", n_scripted == 1,
      f"{n_scripted} entries")

# An empty scripted_reason is not a bypass.
try:
    st.Run(run).load().set_gate("G3", True, scripted_reason="")
    check("empty scripted_reason is not a bypass", False, "accepted")
except st.GateRefused:
    check("empty scripted_reason is not a bypass", True)

# ------------------------------------------------- 2. declared kind vs claim text
run2 = fresh()
proof_claim = {
    "id": "C1", "kind": "numeric",
    "comment": "THE SINGLE COMPUTATIONAL INGREDIENT OF THE GENERIC-UNIQUENESS "
               "THEOREM. THEOREM: E has empty interior. The proof is soft.",
    "latex": "V_0=\\text{pure two-body},\\ \\#\\mathcal{M}(V_0)=1",
    "script": "artifacts/scripts/a.py", "artifact": "A1",
    "params": {}, "columns": {}, "gaps": [],
}
p = pathlib.Path(run2) / "workstreams" / "C1.json"
p.write_text(json.dumps(proof_claim), encoding="utf-8")
rc, _, err = call("add-claim", "--run", run2, "--json", str(p))
check("add-claim refuses a proof assertion declared numeric",
      rc == 2 and "kind: formal" in err, f"rc={rc} err={err.strip()[:90]}")
check("nothing was registered by the refused add-claim",
      len(st.Run(run2).load().claims()) == 0, "it was registered")

# The same claim declared formal is accepted (it carries no lean block here, so it is
# `ar verify` that will refuse it -- the point is that add-claim lets the kind be honest).
proof_claim["kind"] = "formal"
p.write_text(json.dumps(proof_claim), encoding="utf-8")
rc, _, err = call("add-claim", "--run", run2, "--json", str(p))
check("the same claim declared formal is registered", rc == 0, err.strip()[:90])

# And a genuinely numeric claim is untouched.
run3 = fresh()
plain = {"id": "C1", "kind": "numeric",
         "comment": "Main identity. Checked symbolically, recomputed row-wise and "
                    "falsified over n <= 200.",
         "script": "artifacts/scripts/a.py", "artifact": "A1",
         "params": {}, "columns": {}, "gaps": []}
p3 = pathlib.Path(run3) / "workstreams" / "C1.json"
p3.write_text(json.dumps(plain), encoding="utf-8")
rc, _, err = call("add-claim", "--run", run3, "--json", str(p3))
check("a plain numeric claim is still accepted", rc == 0, err.strip()[:90])

# verify refuses the battery over a claim registered before the guard existed, i.e.
# a hand-written claims.jsonl cannot dodge it.
with (pathlib.Path(run3) / "claims.jsonl").open("a", encoding="utf-8") as fh:
    fh.write(json.dumps({**plain, "id": "C2", "status": "open",
                         "comment": "THE DIAGONAL ANSATZ IS PROVED, NOT ASSUMED"}) + "\n")
res = vf.run_battery(st.Run(run3).load(), require_freeze=False)
check("verify refuses over a hand-written proof claim",
      "refused" in res and "C2" in str(res.get("refused")),
      str(res)[:140])
check("the refusal names the two remedies",
      "kind: formal" in str(res.get("refused", ""))
      and "reword" in str(res.get("refused", "")), str(res)[:200])

# The detector's precision: a teeth-test sentence that says "proves nothing" is not a
# proof assertion, and flagging it would make the guard unusable.
check("'proves nothing about the complement' is not flagged",
      not vf.PROOF_WORDS.search("a search that cannot see the failure band proves "
                                "nothing about the complement"))
check("'THEOREM' in a comment is flagged",
      bool(vf.PROOF_WORDS.search("(note Theorem 8.4). THEOREM: E has empty interior")))

# -------------------------------------------------- 3. the guard is in the engine
check("GATE_PHASE lives in state, not the CLI",
      hasattr(st, "GATE_PHASE") and not hasattr(cli, "GATE_PHASE"))
check("GateRefused is exported by state", issubclass(st.GateRefused, Exception))

# ------------------------------------------- 4. the literature verification level (F5)
run3 = fresh()
pathlib.Path(run3, "review").mkdir(parents=True, exist_ok=True)
pathlib.Path(run3, "review", "lit.md").write_text("survey", encoding="utf-8")


def lit(finding, level=None, phase="LITERATURE"):
    argv = ["lit", "--run", run3, "--phase", phase, "--scope", "alias check",
            "--question", "closest precedent?", "--file", "review/lit.md",
            "--finding", finding]
    if level:
        argv += ["--level", level]
    return call(*argv)


rc, _, err = lit("negative", "abstract")
check("a negative finding verified only at the abstract is refused",
      rc == 2 and "body|section|verbatim" in err, f"rc={rc} {err.strip()[:90]}")
rc, _, err = lit("negative")
check("a negative finding with no level at all is refused",
      rc == 2 and "requires --level" in err, f"rc={rc} {err.strip()[:90]}")
rc, _, err = lit("negative", "body")
check("a negative finding verified at the body is accepted", rc == 0, err.strip()[:90])
rc, _, err = lit("negative", "verbatim")
check("a negative finding verified verbatim is accepted", rc == 0, err.strip()[:90])
rc, _, err = lit("positive", "abstract")
check("a POSITIVE finding may stay at the abstract (no false positive)",
      rc == 0, err.strip()[:90])
rc, _, err = lit("positive", None)
check("a positive finding needs no level", rc == 0, err.strip()[:90])
rc, _, err = lit("positive", "nonsense")
check("an unknown level is rejected", rc == 2, f"rc={rc}")

entries = [json.loads(l) for l in
           pathlib.Path(run3, "literature.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
check("the level is recorded on every accepted pass",
      len(entries) == 4 and all("finding" in e and "level" in e for e in entries),
      str([(e["finding"], e["level"]) for e in entries]))
check("the refused passes were not recorded",
      not any(e["finding"] == "negative" and e["level"] == "abstract" for e in entries))
check("the levels are what was asked for",
      [(e["finding"], e["level"]) for e in entries][:2] == [("negative", "body"), ("negative", "verbatim")],
      str([(e["finding"], e["level"]) for e in entries]))

# ------------------------------------------- 5. prose vs measured scope (F4)
#: Channel verdicts that produce `finite` strength, and the three that produce `kernel`.
#: Written here rather than imported so the mapping in `verify.scope_of` is what is
#: exercised, not a constant copied from another suite.
FINITE_CH = {"determinism": "PASS", "hardcode_scan": "PASS", "probe_sensitivity": "PASS",
             "independent_recompute": "PASS"}
FIN = {k: {"status": "PASS", "why": "t"} for k in FINITE_CH}
KER = {k: {"status": "PASS", "why": "t"} for k in
       ("lean_kernel", "lean_statement_fidelity", "lean_obligations")}
SYM = {"symbolic_identity": {"status": "PASS", "why": "t"}}


def prose_claim(comment, kind="numeric", lean=False):
    c = {"id": "C1", "kind": kind, "comment": comment, "statement": "", "gaps": [],
         "latex": ""}
    if lean:
        c["lean"] = {"statement": "x"}
    return c


check("finite evidence + theorem wording FAILs",
      vf.ch_prose_vs_scope(prose_claim("THEOREM: E has empty interior. The proof is soft."), FIN)["status"] == "FAIL")
check("finite evidence + no proof wording PASSes",
      vf.ch_prose_vs_scope(prose_claim("a finite table over n = 1..7"), FIN)["status"] == "PASS")
check("kernel evidence with the same wording PASSes (a proof may claim to be one)",
      vf.ch_prose_vs_scope(prose_claim("THEOREM: E has empty interior."), KER)["status"] == "PASS")
check("symbolic evidence with the same wording PASSes",
      vf.ch_prose_vs_scope(prose_claim("THEOREM: the identity holds."), SYM)["status"] == "PASS")
check("a declared lean block waives the check",
      vf.ch_prose_vs_scope(prose_claim("THEOREM: x.", lean=True), FIN)["status"] == "WAIVED")
check("the wording in `gaps` counts too (F4's second half)",
      vf.ch_prose_vs_scope(
          {"id": "C1", "kind": "numeric", "comment": "", "statement": "",
           "gaps": ["we prove it for every n >= 3"], "latex": ""}, FIN)["status"] == "FAIL")
check("a bare universal quantifier is a proof claim as well",
      vf.ch_prose_vs_scope(
          {"id": "C1", "kind": "numeric", "comment": "holds for every n", "statement": "",
           "gaps": [], "latex": ""}, FIN)["status"] == "FAIL")
check("'for all practical purposes' is NOT a proof claim",
      not vf.PROOF_WORDS.search("this holds for all practical purposes here"))
check("a FAIL from this channel actually fails the claim",
      vf._aggregate({**FIN, "prose_vs_scope": {"status": "FAIL", "why": "x"}}, True) == "failed")
check("a PASS from this channel leaves a verified claim verified",
      vf._aggregate({**FIN, "symbolic_identity": {"status": "PASS", "why": "t"},
                     "prose_vs_scope": {"status": "PASS", "why": "x"}}, True) == "verified")
check("`gaps` is scanned by the declared-kind check as well",
      any(c[0] == "C1" for c in vf.proof_claims_misdeclared(type(
          "R", (), {"claims": lambda self: [
              {"id": "C1", "kind": "numeric", "statement": "", "comment": "",
               "gaps": ["we prove it for every n"], "latex": ""}]})())))

# ------------------------------------------- 6. the same check, against the real ledger
def _find_ledger():
    """A real run tree to regress against, if this machine has one.

    Not a hardcoded path: these regressions are about behaviour on a *historical* ledger, and
    any machine that has one should run them. `AR_LEDGER` wins; otherwise the first run tree
    under the usual workspace roots; otherwise the section is skipped and says so, rather than
    silently not running.
    """
    env = os.environ.get("AR_LEDGER")
    if env and (pathlib.Path(env) / "claims.jsonl").is_file():
        return pathlib.Path(env)
    for base in (pathlib.Path.home() / "WorkBuddy AI", pathlib.Path.home() / "WorkBuddy"):
        if base.is_dir():
            for p in sorted(base.glob("*/*/ar-run-*/claims.jsonl")):
                return p.parent
    return None


LEDGER = _find_ledger() or pathlib.Path("/nonexistent")
if LEDGER == pathlib.Path("/nonexistent"):
    print("  [skip] the historical ledger is not on this machine")
else:
    r = st.Run(str(LEDGER)).load()
    kind_hits = {c[0] for c in vf.proof_claims_misdeclared(r)}
    scope_hits = set()
    for c in r.claims():
        ch = {k: {"status": (v or {}).get("status")} for k, v in (c.get("channels") or {}).items()}
        if vf.ch_prose_vs_scope(c, ch)["status"] == "FAIL":
            scope_hits.add(c["id"])
    check("the real ledger: C13 fails the scope check, as pitfall 52 records",
          "C13" in scope_hits, str(sorted(scope_hits)))
    check("the real ledger: the scope check is a strict refinement of the kind check",
          scope_hits <= kind_hits, f"scope-only={sorted(scope_hits - kind_hits)}")
    by = {c["id"]: c for c in r.claims()}
    check("the real ledger: every claim the kind check flags but the scope check passes "
          "has measured strength symbolic",
          all(vf.scope_of(by[cid]) == "symbolic" for cid in kind_hits - scope_hits),
          str({cid: vf.scope_of(by[cid]) for cid in sorted(kind_hits - scope_hits)}))

# ------------------------------- 7. the counterexample search must have teeth (G1)
def ce_channel(payload):
    """Run `ch_counterexample` against a synthetic artifact."""
    root = pathlib.Path(tempfile.mkdtemp(prefix="ar_ce_"))
    call("init", "--run", str(root), "--question", "does the search have teeth?")
    scripts = root / "artifacts" / "scripts"
    scripts.mkdir(parents=True, exist_ok=True)
    (scripts / "ce.py").write_text(
        "import json, os\n"
        "payload = json.loads(" + repr(json.dumps(payload)) + ")\n"
        "with open(os.environ['AR_OUT'], 'w') as fh:\n"
        "    json.dump(payload, fh)\n", encoding="utf-8")
    claim = {"id": "C1", "kind": "numeric",
             "counterexample_search": {"script": "artifacts/scripts/ce.py",
                                       "artifact": "CE"}}
    return vf.ch_counterexample(st.Run(str(root)).load(), claim)


r = ce_channel({"counterexample": None, "scope": "n = 1..200"})
check("a search that reports no teeth is SKIP, not PASS",
      r["status"] == "SKIP" and "UNEVIDENCED" in r["why"], str(r)[:110])

r = ce_channel({"counterexample": None, "scope": "n = 1..200",
                "teeth": [{"statement": "the bound holds below the threshold",
                           "counterexample": None}]})
check("a tooth the search did not refute is FAIL",
      r["status"] == "FAIL" and "no teeth" in r["why"], str(r)[:110])

r = ce_channel({"counterexample": None, "scope": "n = 1..200",
                "teeth": [{"statement": "false neighbour",
                           "counterexample": {"n": 4, "lhs": 1, "rhs": 0}}]})
check("teeth the search did refute give PASS",
      r["status"] == "PASS" and "teeth" in r["why"], str(r)[:110])

r = ce_channel({"counterexample": {"n": 3}, "scope": "n = 1..200",
                "teeth": [{"statement": "x", "counterexample": {"n": 4}}]})
check("a real counterexample on the claim still FAILs first",
      r["status"] == "FAIL" and "found a counterexample" in r["why"], str(r)[:110])

r = ce_channel({"counterexample": None, "teeth": {"statement": "one", "counterexample": {"n": 1}}})
check("a single tooth object is accepted as well as a list",
      r["status"] == "PASS", str(r)[:110])

# ------------------------------------------- 8. failure triage (G2)
run4 = fresh()
try:
    st.Run(run4).load().record_triage("C9", "mathematics")
    check("triaging a claim that does not exist is refused", False, "accepted")
except ValueError:
    check("triaging a claim that does not exist is refused", True)
try:
    st.Run(run4).load().record_triage("C1", "vibes")
    check("an unknown cause is refused", False, "accepted")
except ValueError:
    check("an unknown cause is refused", True)

# a failed claim with no cause blocks render
with (pathlib.Path(run4) / "claims.jsonl").open("a", encoding="utf-8") as fh:
    fh.write(json.dumps({"id": "C1", "kind": "numeric", "statement": "s", "latex": "L",
                         "script": "x.py", "artifact": "X", "columns": {}, "params": {},
                         "gaps": [], "comment": "", "status": "failed",
                         "channels": {}}) + "\n")
check("an untriaged failed claim is listed",
      st.Run(run4).load().untriaged_failures() == ["C1"],
      str(st.Run(run4).load().untriaged_failures()))
rc, _, err = call("render", "--run", run4)
check("render refuses while a FAIL is untriaged",
      rc == 3 and "no recorded cause" in err, f"rc={rc} {err.strip()[:90]}")
rc, _, err = call("triage", "--run", run4, "--claim", "C1", "--cause", "polarity",
                  "--note", "the test asserted the opposite of what it checked")
check("triage records the classification", rc == 0, err.strip()[:90])
check("and no longer lists it as untriaged",
      st.Run(run4).load().untriaged_failures() == [],
      str(st.Run(run4).load().untriaged_failures()))
ent = st.Run(run4).load().triage_entries()
check("the triage ledger carries the cause and the note",
      ent and ent[-1]["cause"] == "polarity" and "polarity" not in ent[-1]["note"],
      str(ent[-1]))
rc, _, err = call("render", "--run", run4)
check("render no longer refuses on triage grounds", rc != 3, f"rc={rc}")

LEDGER2 = LEDGER
if (LEDGER2 / "claims.jsonl").is_file():
    lr = st.Run(str(LEDGER2)).load()
    check("the real ledger: its one refuted claim is untriaged",
          lr.untriaged_failures() == ["C6"], str(lr.untriaged_failures()))
    check("the real ledger: render would refuse",
          call("render", "--run", str(LEDGER2))[0] == 3)
else:
    print("  [skip] the historical ledger is not on this machine")

print()
print("all gate-guard tests passed" if not fails else f"{len(fails)} FAILED: {fails}")
sys.exit(1 if fails else 0)
