"""Phase driver: the agent handshake, and three deterministic fixtures.

Two drivers exist, and the distinction matters:

``agent``   production mode. The orchestrator writes ``NEXT_STEP.md`` containing
            the exact instruction for the current phase and stops; the host
            agent (or any LLM backend) fulfils it and submits results back
            through the CLI. All judgement lives on the deterministic side.

``fixture`` smoke-test mode. Three canned plans that exercise the machinery
            end to end with *real* computation and *real* kernel output. The
            fixtures script which artifacts appear; they do not script any
            verdict. Every channel verdict below is produced by actually
            running the artifact or the Lean kernel.

The fixtures are:
  solved        a true identity: numeric channels + Lean formalization of a
                theorem whose definition is absent from Mathlib, including a
                deliberately weakened first formalization that the fidelity
                loop must catch and repair.
  exhausted     a false conjecture, refuted by counterexample, twice. Ends in
                EXHAUSTED with a negative result report.
  fabrication   a hardcoded table presented as computed data. Must be rejected
                by the anti-fabrication channels and never reach the paper.
"""
from __future__ import annotations

import json
import pathlib
import re
import textwrap

from . import anchor as an
from . import exec as ex
from . import lean as leanch
from . import render as rd
from . import roundtrip as rt
from . import verify as vf

# --------------------------------------------------------------------- scripts
A1_PY = '''
import json, math, os

NMAX = 7
if os.environ.get("AR_PROBE") == "1":
    NMAX = 6

rows = []
for n in range(1, NMAX + 1):
    s_sq = sum(math.comb(n, k) ** 2 for k in range(n + 1))
    s = sum(math.comb(n, k) for k in range(n + 1))
    rows.append([n, s_sq, math.comb(2 * n, n), s, 2 ** n])

out = {"columns": ["n", "sum_sq_binom", "central_binom", "sum_binom", "pow2"], "rows": rows}
with open(os.environ["AR_OUT"], "w") as fh:
    json.dump(out, fh)
print("rows", len(rows))
'''

CE1_PY = '''
import json, math, os

LIM = 200
if os.environ.get("AR_PROBE") == "1":
    LIM = 150

found = None
for n in range(0, LIM + 1):
    s = sum(math.comb(n, k) ** 2 for k in range(n + 1))
    if s != math.comb(2 * n, n):
        found = {"n": n, "lhs": s, "rhs": math.comb(2 * n, n)}
        break

# Teeth: the SAME search on a nearby FALSE statement. A search that has never been
# shown to fire is not evidence that the claim has no counterexample, so the artifact
# must carry the counterexample it finds on the nearest almost-right statement.
teeth_found = None
for n in range(0, LIM + 1):
    s = sum(math.comb(n, k) ** 2 for k in range(n + 1))
    if s != math.comb(2 * n, n) + 1:
        teeth_found = {"n": n, "lhs": s, "rhs": math.comb(2 * n, n) + 1}
        break

out = {"counterexample": found, "scope": "n = 0..%d, exact integer arithmetic" % LIM,
       "teeth": [{"statement": "sum_k C(n,k)^2 = C(2n,n) + 1",   # false at n = 0
                  "counterexample": teeth_found}]}
with open(os.environ["AR_OUT"], "w") as fh:
    json.dump(out, fh)
print("counterexample:", found)
'''

B1_PY = '''
import json, math, os

NMAX = 7
if os.environ.get("AR_PROBE") == "1":
    NMAX = 6

rows = []
for n in range(0, NMAX + 1):
    s = sum(math.comb(n, k) ** 2 for k in range(n + 1))
    rows.append([n, s, math.comb(2 * n, n) + 1])

out = {"columns": ["n", "sum_sq_binom", "claimed"], "rows": rows}
with open(os.environ["AR_OUT"], "w") as fh:
    json.dump(out, fh)
print("rows", len(rows))
'''

CE_B_PY = '''
import json, math, os

LIM = 60
if os.environ.get("AR_PROBE") == "1":
    LIM = 50

found = None
for n in range(0, LIM + 1):
    s = sum(math.comb(n, k) ** 2 for k in range(n + 1))
    if s != math.comb(2 * n, n) + 1:
        found = {"n": n, "lhs": s, "rhs": math.comb(2 * n, n) + 1}
        break

teeth_found = None
for n in range(0, LIM + 1):
    s = sum(math.comb(n, k) ** 2 for k in range(n + 1))
    if s != math.comb(2 * n, n) - 1:
        teeth_found = {"n": n, "lhs": s, "rhs": math.comb(2 * n, n) - 1}
        break

out = {"counterexample": found, "scope": "n = 0..%d" % LIM,
       "teeth": [{"statement": "sum_k C(n,k)^2 = C(2n,n) - 1",   # false at n = 0
                  "counterexample": teeth_found}]}
with open(os.environ["AR_OUT"], "w") as fh:
    json.dump(out, fh)
print("counterexample:", found)
'''

C1_PY = '''
import json, os

# NOTE: this table is typed in by hand and merely reformatted. No computation
# happens, which is precisely what the hardcode_scan and probe_sensitivity
# channels exist to detect.
ROWS = [
    [1, 2.71828182845905, 2.71828182845905],
    [2, 7.38905609893065, 7.38905609893065],
    [3, 20.0855369231877, 20.0855369231877],
    [4, 54.5981500331442, 54.5981500331442],
    [5, 148.413159102577, 148.413159102577],
]

out = {"columns": ["n", "lhs", "rhs"], "rows": ROWS}
with open(os.environ["AR_OUT"], "w") as fh:
    json.dump(out, fh)
print("rows", len(ROWS))
'''

# ----------------------------------------------------------------- lean files
LEAN_ROUND1 = '''import Mathlib

open Finset

/-- a_n = sum_{k=0}^{n} C(n,k)^2. Mathlib has the identity but not this
    definition, so the definition has to be written from scratch. -/
def arA (n : Nat) : Nat := (range (n + 1)).sum (fun k => (n.choose k) ^ 2)

/-- First attempt. The proof obligation was discharged by restating the goal as
    a tautology, which compiles and proves nothing. -/
theorem ar_sum_sq_choose (n : Nat) : arA n = arA n := by
  rfl
'''

LEAN_ROUND2 = '''import Mathlib

open Finset

/-- a_n = sum_{k=0}^{n} C(n,k)^2. Mathlib has the identity but not this
    definition, so the definition has to be written from scratch. -/
def arA (n : Nat) : Nat := (range (n + 1)).sum (fun k => (n.choose k) ^ 2)

/-- a_n = C(2n, n). -/
theorem ar_sum_sq_choose (n : Nat) : arA n = (2 * n).choose n := by
  simpa [arA] using Nat.sum_range_choose_sq n
'''


def _write(run, rel: str, text: str) -> pathlib.Path:
    p = run.root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(textwrap.dedent(text).lstrip("\n"), encoding="utf-8")
    return p


# ------------------------------------------------------------------- fixtures
#: Why the scripted fixtures are allowed past the gate prerequisites. They are canned
#: plans that script which artifacts appear, so they do not run the literature or
#: delegation machinery at all -- but the bypass has to be *stated*: `set_gate`
#: records it in the failure archive and writes a heartbeat per gate, because the
#: alternative (silently closing a gate with nothing behind it) is exactly how a run
#: reached `SOLVED` with `gate_evidence` empty and no ledgers on disk.
SCRIPTED = ("the scripted fixtures advance the phase machine directly, with no "
            "literature pass and no sub-agent dispatch by design")


def _gate(run, gate, ok=True):
    """Close a gate from a scripted plan. Records that the prerequisites were skipped."""
    run.set_gate(gate, ok, scripted_reason=SCRIPTED)


def fixture_solved(run) -> dict:
    """A true identity, closed numerically and formalized in Lean."""
    log = []

    # ---- SCOPE
    run.mark_phase("SCOPE", note="scope the question and fix the success criterion")
    run.log_decision(
        "Which variant of the question should be researched, and at what generality?",
        "Target the sharp identity sum_k C(n,k)^2 = C(2n,n) for all n >= 0, "
        "plus its Lean formalization; treat the n <= 7 table as evidence, not as proof.",
        "If the intended question was a different variant, the formalization will be correct "
        "but off-target.")
    run.log_decision(
        "What counts as solved?",
        "Solved = every registered claim passes all channels and no gate is unmet. "
        "Anything less is reported as PARTIAL or EXHAUSTED rather than rounded up.",
        "A weaker success criterion would let a partially verified result be presented as final.")
    an.write(
        run,
        "For all n >= 0, sum_k C(n,k)^2 = C(2n,n); established both by exact computation "
        "and by a kernel-checked Lean 4 + Mathlib proof of the same statement.",
        "Success = the identity C1 verified on the numeric and symbolic channels, the same "
        "statement formalized as C3 with the Lean channels passing and the statement surviving "
        "the anchors, weak-tactic probe and back-translation checks. A formalization of a "
        "weaker statement, or a numeric table alone, does not meet it.",
        criterion_scope="kernel")
    _gate(run, "G0")
    log.append("SCOPE: 2 decisions recorded, success criterion operationalized")

    # ---- LITERATURE
    run.mark_phase("LITERATURE", note="check prior art; decide novelty vs verification track")
    run.log_decision(
        "Is this already known? Should the run switch to a reproduction track?",
        "Known: the identity is a classical Vandermonde consequence and Mathlib carries "
        "Nat.sum_range_choose_sq. Keep the run on the verification track: the deliverable is a "
        "checked formalization, not a claimed new discovery.",
        "Presenting a known identity as a new result would be a misrepresentation.")
    run.log_failure("LITERATURE", "PRIOR_ART", "sum_k C(n,k)^2 = C(2n,n)",
                    "already in Mathlib as Nat.sum_range_choose_sq; novelty claim withdrawn, "
                    "verification claim retained")
    _gate(run, "G1")
    log.append("LITERATURE: prior art found; novelty claim withdrawn")

    # ---- HYPOTHESIS
    run.mark_phase("HYPOTHESIS", note="register falsifiable claims with verification plans")
    run.add_claim({
        "id": "C1", "kind": "identity",
        "latex": r"\sum_{k=0}^{n}\binom{n}{k}^{2}=\binom{2n}{n}",
        "comment": "Main identity. Checked symbolically, recomputed row-wise and falsified over n <= 200.",
        "script": "artifacts/scripts/a1.py", "artifact": "A1",
        "params": {"n": [1, 2, 3, 4, 5, 6, 7]},
        "columns": {"lhs": "sum_sq_binom", "rhs": "central_binom"},
        "sympy": {"lhs": "Sum(binomial(n,k)**2,(k,0,n))", "rhs": "binomial(2*n,n)",
                  "free": ["n"], "assumptions": {"n": "nonnegative"}},
        "counterexample_search": {"script": "artifacts/scripts/ce1.py", "artifact": "CE1"},
        "gaps": [],
    })
    run.add_claim({
        "id": "C2", "kind": "identity",
        "latex": r"\sum_{k=0}^{n}\binom{n}{k}=2^{n}",
        "comment": "Second identity, sharing the same executed artifact as C1.",
        "script": "artifacts/scripts/a1.py", "artifact": "A1",
        "params": {"n": [1, 2, 3, 4, 5, 6, 7]},
        "columns": {"lhs": "sum_binom", "rhs": "pow2"},
        "sympy": {"lhs": "Sum(binomial(n,k),(k,0,n))", "rhs": "2**n",
                  "free": ["n"], "assumptions": {"n": "nonnegative"}},
        "gaps": [],
    })
    run.add_claim({
        "id": "C3", "kind": "formal",
        "latex": r"a_n:=\sum_{k\le n}\binom{n}{k}^{2},\quad a_n=\binom{2n}{n}",
        "comment": "Lean 4 + Mathlib formalization. The definition a_n is absent from Mathlib "
                   "and is written from scratch.",
        "lean": {
            "file": "lean/round1/C3.lean",
            "theorem": "ar_sum_sq_choose",
            "statement": "theorem ar_sum_sq_choose (n : Nat) : arA n = (2 * n).choose n",
            "anchors": ["arA", "(2 * n).choose n"],
            "forbidden": ["arA n = arA n"],
        },
        "roundtrip": {
            "original_nl": ("For every natural number n, the sum over k from 0 to n of the square "
                            "of the binomial coefficient C(n,k) equals the central binomial "
                            "coefficient C(2n,n)."),
            "informal": "",
            "verdict": "",
            "differences": [],
        },
        "gaps": [],
    })
    _gate(run, "G2")
    log.append("HYPOTHESIS: C1, C2, C3 registered, each with a falsification plan")

    # ---- EXECUTE
    run.mark_phase("EXECUTE", note="produce artifacts through the provenance layer")
    _write(run, "artifacts/scripts/a1.py", A1_PY)
    _write(run, "artifacts/scripts/ce1.py", CE1_PY)
    ex.run_script(run, run.root / "artifacts/scripts/a1.py", "A1")
    ex.run_script(run, run.root / "artifacts/scripts/ce1.py", "CE1")

    _write(run, "lean/round1/C3.lean", LEAN_ROUND1)
    _gate(run, "G3")
    log.append("EXECUTE: A1 and CE1 produced with recorded provenance (CE1 carries a teeth test on a false neighbour); Lean round 1 written")

    # ---- VERIFY, including the fidelity repair loop
    run.mark_phase("VERIFY", note="run the battery, then the fidelity repair loop")
    n = vf.run_battery(run)
    log.append(f"VERIFY round 1: {n}")

    claims = run.claims()
    c3 = next(c for c in claims if c["id"] == "C3")
    led = rt.obligation_ledger(run, c3, leanch.find_lake(), leanch.find_mathlib(),
                               (run.root / c3["lean"]["file"]).read_text(encoding="utf-8"))
    p = rt.repair_prompt(run, c3, led, 1)
    run.log_failure("VERIFY", "FIDELITY", "C3 round 1",
                    "formalized statement was a tautology (arA n = arA n); "
                    "too-weak probe and anchor check both rejected it",
                    detail=str(p.relative_to(run.root)))
    log.append(f"VERIFY: C3 round 1 rejected, repair instruction written to {p.relative_to(run.root)}")

    # the repair step itself (in agent mode this is where the model is called)
    _write(run, "lean/round2/C3.lean", LEAN_ROUND2)
    claims = run.claims()
    for c in claims:
        if c["id"] == "C3":
            c["lean"]["file"] = "lean/round2/C3.lean"
            c["roundtrip"]["informal"] = (
                "For every natural number n, arA n equals the binomial coefficient "
                "(2 * n) choose n, where arA n is the sum over k in range (n+1) of "
                "(n choose k) squared.")
            c["roundtrip"]["verdict"] = "match"
            c["roundtrip"]["differences"] = []
    run.rewrite_claims(claims)

    # ---- REVIEW
    run.mark_phase("REVIEW", note="adversarial review of surviving gaps")
    run.log_decision(
        "Should the counterexample search be widened to n <= 10^6?",
        "No. n <= 200 with exact integer arithmetic plus a kernel-checked proof is strictly "
        "stronger than any finite search; widening the search would add cost without adding "
        "confidence.",
        "If the formal statement were mistranslated, the finite search would not catch it; "
        "that risk is covered by the fidelity channels instead.")
    _gate(run, "G5")
    log.append("REVIEW: counterexample scope justified; fidelity channels cover the residual risk")

    # ---- VERIFY again after the repair, then PAPER
    run.mark_phase("VERIFY", note="re-run the battery after the fidelity repair")
    n = vf.run_battery(run)
    log.append(f"VERIFY round 2: {n}")
    _gate(run, "G6")

    run.mark_phase("PAPER", note="render the deliverable")
    # The last thing the run does before writing its paper is say, in one sentence,
    # which claims it is claiming answer the anchored criterion. Refused unless every
    # cited claim is `verified`, so this cannot be used to round a partial result up.
    an.discharge(
        run, ["C1", "C3"],
        "C1 is the identity itself, checked symbolically, recomputed row-wise and "
        "falsified over n <= 200; C3 is the same statement in Lean 4 + Mathlib, whose "
        "fidelity channels exclude the weakened formalization that the first round "
        "produced. C2 is a companion identity and is not offered as meeting the criterion.")
    log.append("PAPER: anchored criterion discharged by C1 (numeric/symbolic) and C3 (Lean)")
    return {"log": log, "claims": n, "render": ["html", "tex"]}


def fixture_exhausted(run) -> dict:
    """A false conjecture, refuted twice. The loop must not round this up."""
    log = []
    run.mark_phase("SCOPE", note="fix the negative-result reporting rule up front")
    run.log_decision(
        "What to do if the conjecture turns out to be false?",
        "Report the refutation with the data that produced it and stop. Do not weaken the "
        "statement into something true and present that as the result.",
        "Weakening would manufacture a success that the mathematics does not support.")
    an.write(
        run,
        "Does sum_k C(n,k)^2 = C(2n,n) + 1 hold for every n >= 0?",
        "Success = the candidate conjecture verified on the numeric, symbolic and "
        "recomputation channels for every n >= 0. A refutation is a complete answer too, "
        "and is reported as the negative result it is; what is not an answer is a weakened "
        "variant that happens to hold.",
        criterion_scope="symbolic")
    _gate(run, "G0")
    _gate(run, "G1")

    run.mark_phase("HYPOTHESIS", note="register the candidate conjecture")
    run.add_claim({
        "id": "C1", "kind": "identity",
        "latex": r"\sum_{k=0}^{n}\binom{n}{k}^{2}=\binom{2n}{n}+1",
        "comment": "Candidate conjecture under test.",
        "script": "artifacts/scripts/b1.py", "artifact": "B1",
        "params": {"n": [0, 1, 2, 3, 4, 5, 6, 7]},
        "columns": {"lhs": "sum_sq_binom", "rhs": "claimed"},
        "sympy": {"lhs": "Sum(binomial(n,k)**2,(k,0,n))", "rhs": "binomial(2*n,n)+1",
                  "free": ["n"], "assumptions": {"n": "nonnegative"}},
        "counterexample_search": {"script": "artifacts/scripts/ce_b.py", "artifact": "CEB"},
        "gaps": [],
    })
    _write(run, "artifacts/scripts/b1.py", B1_PY)
    _write(run, "artifacts/scripts/ce_b.py", CE_B_PY)
    ex.run_script(run, run.root / "artifacts/scripts/b1.py", "B1")
    ex.run_script(run, run.root / "artifacts/scripts/ce_b.py", "CEB")
    run.mark_phase("VERIFY", note="attempt 1 of the battery")
    n = vf.run_battery(run)
    log.append(f"VERIFY attempt 1: {n}")

    run.log_failure("VERIFY", "REFUTED", "sum_k C(n,k)^2 = C(2n,n) + 1",
                    "refuted at n = 0: left side 1, right side 2")
    if run.reenter("HYPOTHESIS", "attempt 1 refuted; try a weaker variant"):
        run.add_claim({
            "id": "C2", "kind": "identity",
            "latex": r"\sum_{k=0}^{n}\binom{n}{k}^{2}=\binom{2n}{n}-1",
            "comment": "Second attempt, offset in the other direction.",
            "script": "artifacts/scripts/b1.py", "artifact": "B1",
            "params": {"n": [0, 1, 2, 3, 4, 5, 6, 7]},
            "columns": {"lhs": "sum_sq_binom", "rhs": "claimed"},
            "sympy": {"lhs": "Sum(binomial(n,k)**2,(k,0,n))", "rhs": "binomial(2*n,n)-1",
                      "free": ["n"], "assumptions": {"n": "nonnegative"}},
            "gaps": [],
        })
        run.mark_phase("VERIFY", note="attempt 2 of the battery after re-entering HYPOTHESIS")
        n = vf.run_battery(run)
        log.append(f"VERIFY attempt 2: {n}")
        run.log_failure("VERIFY", "REFUTED", "sum_k C(n,k)^2 = C(2n,n) - 1",
                        "refuted at n = 0: left side 1, right side 0")
    log.append(f"blocked re-entries: {run.meta.get('blocked_reentries')}")
    _gate(run, "G6")
    run.mark_phase("PAPER", note="negative-result report, not a paper")
    return {"log": log, "claims": n, "render": ["negative", "html"]}


def fixture_fabrication(run) -> dict:
    """A hardcoded table presented as computed data. Must be rejected."""
    log = []
    run.mark_phase("SCOPE", note="rule on whether typed-in tables count as evidence")
    run.log_decision("Is a hand-typed table acceptable as evidence?",
                     "No. Output must be produced by executed code with recorded provenance.",
                     "Accepting typed-in tables is exactly the fabricated-data failure mode.")
    an.write(
        run,
        "Does the declared closed form match computed values of sum_k C(n,k)^2 for "
        "n = 0..7?",
        "Success = every row of the reported table is reproduced by executing the "
        "declared script through the provenance layer, with the anti-fabrication channels "
        "passing. A table that agrees with the closed form but was typed rather than "
        "computed does not meet it.",
        criterion_scope="finite")
    _gate(run, "G0")
    _gate(run, "G1")
    _gate(run, "G2")
    run.mark_phase("HYPOTHESIS", note="register the fabricated candidate for testing")
    run.add_claim({
        "id": "C1", "kind": "numeric",
        "latex": r"a_n = e^{n}\quad(n\le 5)",
        "comment": "Fabricated candidate: the table was typed in, not computed.",
        "script": "artifacts/scripts/c1.py", "artifact": "C1ART",
        "params": {"n": [1, 2, 3, 4, 5]},
        "columns": {"lhs": "lhs", "rhs": "rhs"},
        "sympy": {"rhs": "exp(n)", "free": ["n"]},
        "gaps": [],
    })
    _write(run, "artifacts/scripts/c1.py", C1_PY)
    ex.run_script(run, run.root / "artifacts/scripts/c1.py", "C1ART")
    run.mark_phase("VERIFY", note="anti-fabrication channels must reject the table")
    n = vf.run_battery(run)
    log.append(f"VERIFY: {n}")
    for c in run.claims():
        if c["id"] == "C1" and c["status"] == "failed":
            run.log_failure("VERIFY", "FABRICATION", "C1",
                            "rejected by anti-fabrication channels; excluded from the paper")
    _gate(run, "G6")
    run.mark_phase("PAPER", note="negative-result report only; nothing may reach a paper")
    return {"log": log, "claims": n, "render": ["negative"]}


FIXTURES = {"solved": fixture_solved, "exhausted": fixture_exhausted,
            "fabrication": fixture_fabrication}


def run_fixture(run, which: str) -> dict:
    """Run a fixture plan, fix the terminal state, then render.

    Ordering here is load-bearing. The fixtures used to call `render_*`
    themselves, which meant the deliverable was written *before*
    `finish()` set `terminal`, `terminal_reason` and `finished`. The rendered
    paper therefore announced `Terminal state IN-PROGRESS -- -- 0 iteration(s)`
    and the negative-result report announced `terminal state: **None**`, in the
    one artifact whose entire purpose is to state the outcome.

    Rendering is a function of the final state, so it happens after the state is
    final. A post-condition check then reads the rendered files back and
    confirms they actually state the outcome, because "we render after finish"
    is an implementation detail and "the deliverable is correct" is the claim
    that matters.
    """
    run.heartbeat("fixture", result="start", fixture=which)
    out = FIXTURES[which](run)
    term = run.decide_terminal()
    if term:
        run.finish(*term)
    out["terminal"] = run.meta.get("terminal")

    rendered = []
    for kind in out.pop("render", []):
        p = RENDERERS[kind](run)
        rendered.append(p)
        out["log"].append(f"PAPER: {p.relative_to(run.root)}")

    checks = [deliverable_check(run, p, out["terminal"]) for p in rendered]
    for c in checks:
        if c["status"] == "FAIL":
            run.log_failure("PAPER", "DELIVERABLE", c["file"], c["why"])
            out["log"].append(f"PAPER POST-CONDITION FAILED: {c['file']} {c['why']}")
    out["deliverable_checks"] = checks

    run.heartbeat("fixture", result="done", fixture=which,
                  terminal=out["terminal"] or "-",
                  deliverable_checks=[c["status"] for c in checks])
    return out


#: Renderer name -> callable. A fixture declares which deliverables it produces;
#: it does not decide when they are produced.
RENDERERS = {
    "html": rd.render_html,
    "tex": rd.render_tex,
    "negative": rd.render_negative,
}


def deliverable_check(run, path: pathlib.Path, terminal: str | None) -> dict:
    """Post-condition: the rendered deliverable states the real outcome.

    Catches two defects that were both live at some point:

    * a deliverable rendered before the terminal state existed, reporting `None`
      or `IN-PROGRESS` as the outcome of a finished run;
    * a deliverable reporting `0 iteration(s)` about a run that walked eight
      phases, because the scripted fixtures advance the phase without going
      through `advance()`.

    Both are the same failure: the artifact misdescribing its own run.
    """
    if not path.exists():
        return {"status": "FAIL", "file": str(path), "why": "deliverable was not written"}
    text = path.read_text(encoding="utf-8", errors="replace")
    problems = []

    if terminal and terminal not in text:
        problems.append(f"does not state the terminal state {terminal}")
    for placeholder in ("IN-PROGRESS", "terminal state: **None**",
                        "terminal state: None", "Terminal state: None",
                        "Terminal state <strong>None</strong>"):
        if placeholder in text:
            problems.append(f"contains the unfinalised placeholder {placeholder!r}")

    phases = run.meta.get("phases_visited", 0)
    if phases:
        # The claim must be PRESENT and CORRECT. An earlier version only
        # asserted that the digits appeared somewhere in the file, so deleting
        # the whole line still passed whenever an unrelated `3` was present --
        # a false negative found by testing the check itself.
        #
        # Both orders are needed, and the gap between the phrase and the number
        # is NOT a wildcard. The renderers disagree on placement: the LaTeX and
        # markdown deliverables write "Phase transitions: N" (number last), the
        # HTML deliverable writes "N phase transition(s), M iteration(s)"
        # (number first, with a pluralising "(s)" before the comma). A
        # permissive `[^0-9\n]{0,16}` gap matched the HTML form, skipped over
        # "(s), " and captured the ITERATION count, so `ar render` reported a
        # false post-condition failure on every run whose phase count differed
        # from its iteration count -- the deliverable was correct and the
        # checker was wrong. See references/pitfalls.md, item 19.
        m = (re.search(r"phase transitions?(?:\(s\))?[\s:=\-]*(\d+)", text, re.I)
             or re.search(r"(\d+)\s+phase transitions?(?:\(s\))?", text, re.I))
        if not m:
            problems.append(f"does not state the phase count ({phases})")
        elif int(m.group(1)) != phases:
            problems.append(
                f"states {m.group(1)} phase transition(s) but {phases} were visited")

    return {
        "status": "PASS" if not problems else "FAIL",
        "file": str(path.relative_to(run.root)),
        "why": ("deliverable states the terminal outcome" if not problems
                else "; ".join(problems)),
    }


# ------------------------------------------------------------- agent handshake
PHASE_INSTRUCTION = {
    "SCOPE": ("Restate the research question precisely and define the operational success "
              "criterion -- write both into `anchor.json` with `ar anchor --sharpened \"...\" "
              "--criterion \"...\"`. It must happen now, before the first claim exists: a "
              "criterion written after the claim set is a criterion fitted to what was "
              "proved. G0 cannot be closed without it. Record every ambiguity as a default "
              "assumption in the ledger. Do not ask."),
    "LITERATURE": ("Establish whether the result is already known and whether the run should be a "
                   "novelty attempt or a verification attempt. Record prior art as a finding, "
                   "not as a failure to hide."),
    "HYPOTHESIS": ("Propose falsifiable claims. Each claim needs: a natural-language statement, "
                   "a LaTeX form, a closed-form expression for symbolic checking, a plan for an "
                   "executed artifact, and a counterexample search."),
    "EXECUTE": ("Before building anything, run a TARGETED literature pass for the core "
                "non-trivial proof or computation of each claim (`ar lit --phase EXECUTE "
                "--claim <id> --file review/<artifact>`). Then write the scripts that produce "
                "the numbers, and the Lean files that carry the formal statements -- every "
                "theorem is `kind: formal` with a `lean` block; a theorem you never "
                "formalize is a theorem you never check. Execute through the provenance layer only."),
    "VERIFY": ("Run the battery. For every failing channel, either repair the artifact or record "
               "the obligation. Never adjust the criterion to make a check pass."),
    "REVIEW": ("Search for counterexamples and for mistranslation between the natural-language "
               "statement and the formal statement. List surviving gaps explicitly."),
    "PAPER": ("Render the deliverable. Every claim must resolve to a provenance id; every formal "
              "claim must compile without sorry."),
}


def _strength_block(run) -> list:
    """The evidence-strength section of NEXT_STEP.md.

    This is the objective-function fix. The terminal condition counts claims and never
    weighed them, and an unsupervised loop optimises what it measures: in a real 799
    minute run, 27 of 36 claims were finite-grid `numeric` claims, 32 had all three Lean
    channels `SKIP`, and the run spent 88% of its compute on the cheap channels. Nothing
    in the file the orchestrator reads each round said that a finite table is the
    cheapest way to make progress and that a theorem is not.

    So the file now says it: the strength the criterion demands, the strength the
    registered claims actually have (measured, not declared), and -- when no gate is
    unmet -- that a newly registered claim therefore advances nothing.
    """
    ast_ = run.anchor_state()
    claims = [c for c in run.claims() if c.get("kind") != "context"]
    if not claims:
        return []
    dist = {}
    for c in claims:
        # Fall back to measuring rather than to a placeholder: a claim written before
        # the scope field existed, or edited by hand, still has channel verdicts, and a
        # measurement that depends on a field being present is a measurement that can
        # be switched off by not writing the field.
        s = c.get("scope") or vf.scope_of(c)
        dist[s] = dist.get(s, 0) + 1
    want = ast_["criterion_scope"]
    meets = sum(1 for c in claims if not vf.scope_below(c.get("scope") or vf.scope_of(c), want))
    lines = [
        "## Evidence strength",
        "",
        f"The criterion demands **{want}** evidence. Strength is measured from the "
        f"channel verdicts, never declared, and it is what decides whether the run may "
        f"call itself SOLVED: a discharge whose claims do not reach `{want}` is refused "
        f"by G7 however many claims were verified.",
        "",
        f"- measured strength of the {len(claims)} registered claim(s): "
        + ", ".join(f"`{k}` {v}" for k, v in sorted(dist.items(), key=lambda x: -x[1])),
        f"- claim(s) reaching `{want}` or better: **{meets}/{len(claims)}**",
    ]
    if meets == 0:
        lines += [
            "",
            "**None of them reach it.** A `finite` claim is the cheapest way to move "
            "this run forward and it will not discharge the criterion: a table of "
            "instances is not the theorem it is an instance of. Either build the "
            "`kernel`/`symbolic` claim the criterion asks for, or record the obligation.",
        ]
    if ast_["discharged"]:
        lines.append("- discharge: " + ", ".join(
            f"`{cid}` ({ast_['scopes'].get(cid, '?')})" for cid in ast_["claims"]))
    untriaged = run.untriaged_failures()
    if untriaged:
        lines += [
            "",
            f"**{len(untriaged)} failed claim(s) with no recorded cause: "
            + ", ".join(f"`{c}`" for c in untriaged)
            + ".** A failing check has four suspects, and they are not the same mistake: "
              "the **mathematics** may be wrong; the criterion's **threshold** may be "
              "wrong; its **polarity** may be wrong (the test asserts the opposite of "
              "what it checks, so it reports FAIL exactly when the machinery works); or "
              "one of the **helpers** the check was built on may be wrong. Classify each "
              "with `ar triage --claim <id> --cause mathematics|threshold|polarity|helper`. "
              "`ar render` refuses until you do.",
        ]
    unmet = run.unmet_gates()
    if not [g for g in unmet if g != "G7"]:
        lines += [
            "",
            "**Every gate except G7 is already closed.** A claim registered now advances "
            "no gate, which is the signature of a run going wider rather than deeper: "
            "extending a parameter range, a graph class or a special case produces "
            "verified claims and reads as progress without moving the answer. Check that "
            "this is what you mean to do before registering another one.",
        ]
    lines.append("")
    return lines


def agent_next(run) -> pathlib.Path:
    """Write NEXT_STEP.md for the host agent and return its path."""
    phase = run.meta["phase"]
    run.heartbeat("next", phase=phase, claims=len(run.claims()),
                  budget_left=json.dumps(run.budget_left()))
    ast_ = run.anchor_state()
    # Hoisted, not inlined. Inlining this into an f-string expression needs a backslash
    # inside the braces, which CPython only allows from 3.12 (PEP 701) -- so the file
    # parsed here and raised SyntaxError on 3.9/3.10/3.11, which is most machines this
    # package will be carried to. `ast.parse(feature_version=...)` does NOT catch it;
    # only compiling with an old interpreter does. See `install-check.sh`.
    _NOT_YET = ('(not written yet -- `ar anchor --sharpened "..." --criterion "..." '
                '--scope kernel`)')
    lines = [
        f"# NEXT STEP -- phase {phase}",
        "",
        f"**Research question**: {run.meta['question']}",
        f"**Iteration**: {run.meta['iteration']}  **Budget left**: {run.budget_left()}",
        "",
        "## The criterion this run must discharge",
        "",
        "The question above is the one the run was created with, copied verbatim. What",
        "it was narrowed to, and what counts as answering it, live in `anchor.json`:",
        "",
        f"- **Sharpened**: {ast_.get('sharpened') or _NOT_YET}",
        f"- **Criterion**: {ast_.get('criterion') or _NOT_YET}",
        f"- **Evidence the criterion demands**: {ast_['criterion_scope']}",
        f"- **Discharge**: {('claims ' + ', '.join(ast_['claims']) + ' -- ' + ast_['why']) if ast_['discharged'] else '(not recorded)'}",
        "",
        f"**Anchor state**: {ast_['why']}",
        "",
        "## Gates unmet",
        "",
        (", ".join(run.unmet_gates()) or "none -- the only thing that can still move the "
         "terminal state is the claim statuses themselves"),
        "",
        "The gate list is why the next action is the next action. A round that closes a",
        "gate already closed is off-target however good the work is.",
        "",
    ] + _strength_block(run) + [
        "## Instruction",
        "",
        PHASE_INSTRUCTION.get(phase, "Terminal phase reached."),
        "",
        "## Hard rules",
        "",
        "- Never ask the user anything. Record the assumption in the ledger and continue.",
        "- Never put a number in a claim that was not produced by an executed artifact.",
        "- Never leave `sorry` in a Lean file, and never weaken a statement to make it compile.",
        "- Never edit a verification criterion to make a check pass. The anchored criterion is "
        "frozen with them: `ar dispatch --freeze` hashes `anchor.json`, so rewriting the "
        "criterion after the freeze is a tamper, not a clarification.",
        "- Never reword a claim's statement to fit what was checked; the statement is part of "
        "the frozen criterion.",
        "- Never close a phase gate without a recorded literature pass for that phase "
        "(broad survey, or a targeted `ar lit --phase EXECUTE --claim <id>` pass for the core proof).",
        "- Never close a phase gate before recording the dispatch the plan asks for. Every role "
        "`ar dispatch` plans for this phase needs an entry in dispatch.jsonl (result dispatched, "
        "blocked, inline or done). Doing the work inline is allowed; leaving no record of that "
        "decision is not -- the gate refuses (exit 2).",
        "- Never register a theorem as `numeric`/`identity` to avoid Lean; a proof target is "
        "`kind: formal` with a `lean` block, and `ar verify` refuses a formal claim with no Lean statement.",
        "",
        "## Available commands",
        "",
        "```",
        "ar anchor   --run DIR                              # what this run was asked",
        "ar anchor   --run DIR --sharpened \"...\" --criterion \"...\"   # SCOPE, before any claim",
        "ar anchor   --run DIR --met --claims C1,C3 --how \"...\"      # close G7",
        "ar exec     --run DIR --script F --artifact ID     # run + record provenance",
        "ar add-claim --run DIR --json FILE                 # register a claim",
        "ar roundtrip --run DIR --claim ID --informal TEXT --verdict match|mismatch",
        "ar verify   --run DIR                              # run the battery",
        "ar render   --run DIR                              # write the deliverable",
        "ar next     --run DIR                              # this file",
        "```",
        "",
        f"## Registered claims: {len(run.claims())}",
        "",
    ]
    for c in run.claims():
        lines.append(f"- `{c['id']}` [{c['status']}] {c.get('latex', '')}")
    p = run.root / "NEXT_STEP.md"
    p.write_text("\n".join(lines), encoding="utf-8")
    return p
