"""Unit tests for the delegation-gated phase gate (v1.4.0) and the anchor
prerequisite on G0 (v1.6.0).

Runs the CLI in-process against throwaway runs and asserts the exact exit codes.
"""
import io
import contextlib
import pathlib
import sys
import tempfile

SCRIPTS = str(pathlib.Path(__file__).resolve().parent.parent)
sys.path.insert(0, SCRIPTS)

from arlib import cli  # noqa: E402
from arlib import dispatch as dp  # noqa: E402


def call(*argv):
    """Run the CLI, swallowing its chatter, return the exit code."""
    buf = io.StringIO()
    err = io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(err):
        rc = cli.main(list(argv))
    return rc, buf.getvalue(), err.getvalue()


def fresh(tag):
    root = tempfile.mkdtemp(prefix=f"ar_dg_{tag}_")
    run = f"{root}/run"
    rc, _, e = call("init", "--run", run, "--question", "test question")
    assert rc == 0, e
    return run


def lit(run, phase, claim=None):
    rev = pathlib.Path(run) / "review"
    rev.mkdir(parents=True, exist_ok=True)
    fname = f"review/{phase.lower()}.md"
    (pathlib.Path(run) / fname).write_text("prior art", encoding="utf-8")
    argv = ["lit", "--run", run, "--phase", phase, "--scope", "broad",
            "--question", "q", "--file", fname]
    if claim:
        argv += ["--claim", claim]
    rc, _, e = call(*argv)
    assert rc == 0, e


def rec(run, role, result="dispatched", note=None):
    argv = ["dispatch", "--run", run, "--record", "--role", role, "--result", result]
    if note:
        argv += ["--note", note]
    rc, _, e = call(*argv)
    assert rc == 0, e


def gate(run, g, evidence="artifacts/out/x.json"):
    return call("gate", "--run", run, "--gate", g, "--ok", "true",
                "--evidence", evidence)


fails = []


def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + ("" if cond else f"  -- {detail}"))
    if not cond:
        fails.append(name)


# ---------------------------------------------------------------- G0 / SCOPE
run = fresh("g0")
# G0 carries two prerequisites now: a written anchor (v1.6.0) and the literature
# pass + dispatch record. Write the anchor first so these cases test the delegation
# prerequisite and not the anchor one -- the anchor has its own suite.
call("anchor", "--run", run, "--sharpened", "the sharpened question",
     "--criterion", "the operational criterion", "--scope", "finite")
rc, _, _ = gate(run, "G0")
check("G0 refused before any literature pass", rc == 2, f"rc={rc}")

lit(run, "SCOPE")
rc, _, e = gate(run, "G0")
check("G0 refused after lit but before arl-scoper dispatch",
      rc == 2 and "arl-scoper" in e, f"rc={rc} err={e!r}")

rc, _, e = call("dispatch", "--run", run, "--record", "--role", "arl-scoper",
                "--result", "inline", "--note", "one-liner")
check("recording arl-scoper inline succeeds", rc == 0, e)
rc, _, e = gate(run, "G0")
check("G0 passes once arl-scoper is recorded (inline counts)", rc == 0, f"rc={rc} {e!r}")

# ---------------------------------------------------- phase scoping
run2 = fresh("scope")
lit(run2, "HYPOTHESIS")
# record a dispatch for arl-hypothesist, but in the SCOPE phase (wrong phase)
call("dispatch", "--run", run2, "--record", "--role", "arl-hypothesist")
call("phase", "--run", run2, "--to", "HYPOTHESIS")
rc, _, e = gate(run2, "G2")
check("G2 still refused: dispatch was recorded in the wrong phase",
      rc == 2 and "arl-hypothesist" in e, f"rc={rc} {e!r}")
rec(run2, "arl-hypothesist")
rc, _, e = gate(run2, "G2")
check("G2 passes once arl-hypothesist is recorded in HYPOTHESIS", rc == 0, f"{rc} {e!r}")

# ------------------------------------- EXECUTE: two roles + literature exempt
run3 = fresh("g3")
( pathlib.Path(run3) / "review").mkdir(parents=True, exist_ok=True)
(pathlib.Path(run3) / "review/core.md").write_text("proof prior art", encoding="utf-8")
rc, _, e = call("lit", "--run", run3, "--phase", "EXECUTE", "--scope",
                "core proof of C1", "--question", "q", "--file", "review/core.md",
                "--claim", "C1")
check("targeted EXECUTE lit pass recorded", rc == 0, e)
call("phase", "--run", run3, "--to", "EXECUTE")
rc, _, e = gate(run3, "G3")
check("G3 refused without builder/formalizer dispatches",
      rc == 2 and "arl-artifact-builder" in e and "arl-formalizer" in e, f"rc={rc} {e!r}")
check("G3 does NOT demand a dispatch for arl-literature (exempt)",
      "arl-literature" not in e, e)
rec(run3, "arl-artifact-builder")
rec(run3, "arl-formalizer")
rc, _, e = gate(run3, "G3")
check("G3 passes once builder + formalizer are recorded", rc == 0, f"rc={rc} {e!r}")

# --------------------------------------------- G4 / VERIFY has no prerequisite
run4 = fresh("g4")
rc, _, e = gate(run4, "G4")
check("G4 (VERIFY) closes with only evidence, no lit/dispatch required",
      rc == 0, f"rc={rc} {e!r}")

# --------------------------------------------- REVIEW: adversary + scope-keeper
run5 = fresh("g5")
lit(run5, "REVIEW")
call("phase", "--run", run5, "--to", "REVIEW")
rec(run5, "arl-adversary")
rc, _, e = gate(run5, "G5")
check("G5 refused until arl-scope-keeper also recorded",
      rc == 2 and "arl-scope-keeper" in e, f"rc={rc} {e!r}")
rec(run5, "arl-scope-keeper")
rc, _, e = gate(run5, "G5")
check("G5 passes with both REVIEW roles recorded", rc == 0, f"rc={rc} {e!r}")

# ------------------------------------------------------------ helper sanity
check("roles_for_phase(VERIFY) is empty", dp.roles_for_phase("VERIFY") == [])
check("roles_for_phase(EXECUTE) includes literature",
      "arl-literature" in dp.roles_for_phase("EXECUTE"))
check("GATE_EXEMPT_ROLES exempts literature",
      dp.GATE_EXEMPT_ROLES == ("arl-literature",))

print()
if fails:
    print(f"{len(fails)} FAILURE(S): {fails}")
    sys.exit(1)
print("all delegation-gate tests passed")
