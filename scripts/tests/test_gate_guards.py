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
    buf, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(err):
        rc = cli.main(list(argv))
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

print()
print("all gate-guard tests passed" if not fails else f"{len(fails)} FAILED: {fails}")
sys.exit(1 if fails else 0)
