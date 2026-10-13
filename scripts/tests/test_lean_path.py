#!/usr/bin/env python3
"""The Lean path, tested without a Lean toolchain.

Two things are under test, and both are properties of the *engine* rather than of Lean:

1. **the compile cache** (`arlib/lean.py`) -- because the dominant cost of a `lake env lean`
   invocation is loading Mathlib's oleans, so the number of invocations is the quantity that
   decides how slow a run is. Measured over three verification passes of six files: 18 invocations
   without the persisted cache, 9 with it.
2. **the kernel channel's outcome classification** -- PASS, `sorry`, ordinary errors, a heartbeat
   budget exhausted, a recursion bound reached, a wall-clock timeout, a tampered statement. They
   have different repairs, and before this suite one of them (the timeout) had no code path at all:
   the exception left the battery and killed the run.

No toolchain is needed because `AR_LAKE` and `AR_MATHLIB` are pointed at a **stub**: a script that
records every invocation and answers deterministically. That is not a mock of Lean's semantics --
it is a mock of Lean's *interface*, which is exactly the part the engine owns. It also means this
suite runs on a machine where Lean is deliberately not installed, which is the machine it was
written on.

Run from anywhere: `python3 scripts/tests/test_lean_path.py`.
"""
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import time

SKILL = pathlib.Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(SKILL / "scripts"))
from arlib import lean as leanch  # noqa: E402

fails = []


def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + ("" if cond else "  <- " + detail))
    if not cond:
        fails.append(name)


class StubRun:
    """Just enough of `Run`: a root to persist into, and a heartbeat to record."""

    def __init__(self, root):
        self.root = pathlib.Path(root)
        self.beats = []

    def heartbeat(self, step, **kw):
        self.beats.append((step, kw))


STUB = '''#!{py}
"""A stand-in for `lake env lean`: deterministic, records every invocation, needs no Mathlib."""
import os, pathlib, sys, time

counter = pathlib.Path(os.environ["STUB_COUNTER"])
with counter.open("a", encoding="utf-8") as fh:
    fh.write(" ".join(sys.argv[1:]) + "\\n")

target = pathlib.Path(sys.argv[-1])
text = target.read_text(encoding="utf-8")
if "SLEEP" in text:
    time.sleep(float(os.environ.get("STUB_SLEEP", "3")))
if "FAILHERE" in text:
    sys.stderr.write("%s:3:1: error: stub rejection\\n" % target)
    sys.exit(1)
if "HEARTBEAT" in text:
    sys.stderr.write("%s:4:1: error: maximum heartbeats exceeded\\n" % target)
    sys.exit(1)
if "RECURSION" in text:
    sys.stderr.write("%s:5:1: error: maximum recursion depth has been reached\\n" % target)
    sys.exit(1)
if "SORRY" in text:
    sys.stderr.write("%s:7:1: warning: declaration uses 'sorry'\\n" % target)
sys.exit(0)
'''

GOOD = "import Mathlib\n\ntheorem t : True := trivial\n"


def make_env(tmp):
    """A fake mathlib project, a stub lake, and an invocation counter."""
    ml = pathlib.Path(tmp) / "mathlib4"
    (ml / ".lake/build/lib/lean").mkdir(parents=True, exist_ok=True)
    (ml / "lean-toolchain").write_text("leanprover/lean4:v4.35.0-rc2\n", encoding="utf-8")
    (ml / "lakefile.lean").write_text("-- a lakefile, so find_mathlib accepts the directory\n",
                                      encoding="utf-8")
    lake = pathlib.Path(tmp) / "lake"
    lake.write_text(STUB.format(py=sys.executable), encoding="utf-8")
    lake.chmod(0o755)
    if os.name == "nt":
        stub = lake
        lake = pathlib.Path(tmp) / "lake.cmd"
        lake.write_text('@echo off\n"%s" "%s" %%*\n' % (sys.executable, stub),
                        encoding="utf-8")
    counter = pathlib.Path(tmp) / "invocations.log"
    counter.write_text("", encoding="utf-8")
    os.environ["STUB_COUNTER"] = str(counter)
    os.environ["AR_LAKE"] = str(lake)
    os.environ["AR_MATHLIB"] = str(ml)
    return str(lake), str(ml), counter


def invocations(counter):
    return len([l for l in counter.read_text(encoding="utf-8").splitlines() if l.strip()])


def argv_log(counter):
    return counter.read_text(encoding="utf-8").splitlines()


def write_lean(path, text):
    path = pathlib.Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def claim_for(run, rel, statement=None):
    return {"id": "C1", "kind": "formal", "lean": {"file": rel, "statement": statement}}


# ============================================================== the cache, in invocations

def cache_tests(tmp, lake, ml, counter):
    run = StubRun(pathlib.Path(tmp) / "runs/run-a")
    (run.root / "lean").mkdir(parents=True, exist_ok=True)
    src = write_lean(pathlib.Path(tmp) / "C1.lean", GOOD)

    a = leanch.compile_file(lake, ml, src, run=run)
    check("cache: the first compile invokes the compiler", invocations(counter) == 1,
          str(invocations(counter)))
    check("cache: its verdict is not marked cached", a["cached"] is False and a["ok"] is True)
    check("cache: the heartbeat budget is passed on the command line",
          any("-DmaxHeartbeats=" in l for l in argv_log(counter)), str(argv_log(counter)[:1]))

    b = leanch.compile_file(lake, ml, src, run=run)
    check("cache: same process, same bytes -- no second invocation", invocations(counter) == 1)
    check("cache: and the result says it was a hit",
          b["cached"] is True and b["ok"] is True, str(b))

    # A new process is the real situation: every `ar verify` is one. The in-process cache goes with
    # it, so what saves the load here is the on-disk record.
    leanch._COMPILE_CACHE.clear()
    c = leanch.compile_file(lake, ml, src, run=run)
    check("cache: a new process is served from disk",
          invocations(counter) == 1 and c["cached"] is True, str(c))
    check("cache: and it reports when the compile it reuses happened",
          bool(c.get("compiled_at")) and isinstance(c.get("seconds"), float), str(c))

    probe = subprocess.run(
        [sys.executable, "-c",
         "import sys,pathlib;sys.path.insert(0, %r);from arlib import lean as L;"
         "r=type('R',(),{'root':pathlib.Path(%r),'heartbeat':lambda *a,**k:None})();"
         "d=L.compile_file(%r,%r,pathlib.Path(%r),run=r);print('cached=%%s' %% d['cached'])"
         % (str(SKILL / "scripts"), str(run.root), lake, ml, str(src))],
        capture_output=True, text=True, cwd=str(SKILL), env=dict(os.environ))
    check("cache: a genuinely separate interpreter also gets the hit",
          "cached=True" in probe.stdout and invocations(counter) == 1,
          (probe.stdout + probe.stderr).strip()[:200])

    write_lean(src, "import Mathlib\n\ntheorem t : True := by trivial\n")
    d = leanch.compile_file(lake, ml, src, run=run)
    check("cache: changed bytes compile again",
          invocations(counter) == 2 and d["cached"] is False, str(invocations(counter)))

    (pathlib.Path(ml) / "lean-toolchain").write_text("leanprover/lean4:v4.36.0\n", encoding="utf-8")
    e = leanch.compile_file(lake, ml, src, run=run)
    check("cache: a different toolchain compiles again",
          invocations(counter) == 3 and e["cached"] is False, str(invocations(counter)))

    time.sleep(1.1)
    os.utime(pathlib.Path(ml) / ".lake/build/lib/lean", None)
    f = leanch.compile_file(lake, ml, src, run=run)
    check("cache: a touched olean tree compiles again",
          invocations(counter) == 4 and f["cached"] is False, str(invocations(counter)))

    g = leanch.compile_file(lake, ml, src, timeout=30, run=run)
    check("cache: a different timeout is a different command",
          invocations(counter) == 5 and g["cached"] is False, str(invocations(counter)))

    bad = write_lean(pathlib.Path(tmp) / "C2.lean", "import Mathlib\n\ntheorem u : True := FAILHERE\n")
    h = leanch.compile_file(lake, ml, bad, run=run)
    check("cache: a failing compile is parsed",
          h["ok"] is False and h["errors"] and h["errors"][0]["line"] == 3)
    leanch._COMPILE_CACHE.clear()
    i = leanch.compile_file(lake, ml, bad, run=run)
    check("cache: a cached failure is still a failure",
          i["cached"] is True and i["ok"] is False and i["errors"])

    slow = write_lean(pathlib.Path(tmp) / "C4.lean", "import Mathlib\n\ntheorem w : True := SLEEP\n")
    os.environ["STUB_SLEEP"] = "3"
    try:
        leanch.compile_file(lake, ml, slow, timeout=1, run=run)
        check("cache: a timeout raises rather than returning", False, "no TimeoutExpired")
    except subprocess.TimeoutExpired:
        check("cache: a timeout raises rather than returning", True)
    before = invocations(counter)
    try:
        leanch.compile_file(lake, ml, slow, timeout=1, run=run)
    except subprocess.TimeoutExpired:
        pass
    check("cache: a timed-out compile is never served from the cache",
          invocations(counter) == before + 1, str(invocations(counter)))

    def scenario(persist: bool):
        d = pathlib.Path(tempfile.mkdtemp(dir=tmp, prefix="sc-"))
        r = StubRun(d / "run")
        files = {}
        for n in range(1, 4):
            for pfx in ("c", "p"):
                files["%s%d.lean" % (pfx, n)] = write_lean(
                    d / ("%s%d.lean" % (pfx, n)), GOOD)
        counter.write_text("", encoding="utf-8")
        for rnd in (1, 2, 3):
            leanch._COMPILE_CACHE.clear()
            if not persist:
                leanch._DISK_CACHE.clear()
                for f in (d / "run" / "lean").glob("*.jsonl"):
                    f.unlink()
            if rnd == 2:
                for n in (1, 2):
                    write_lean(files["c%d.lean" % n], "import Mathlib\n\ntheorem t%d : True := by trivial\n" % n)
            if rnd == 3:
                write_lean(files["p1.lean"], "import Mathlib\n\ntheorem t1 : True := by trivial\n")
            for f in files.values():
                leanch.compile_file(lake, ml, f, run=r)
        return invocations(counter)

    old, new = scenario(persist=False), scenario(persist=True)
    print("\n  three verification passes over six files, each pass a fresh process:")
    print("    without the on-disk cache: %d compiles" % old)
    print("    with    the on-disk cache: %d compiles" % new)
    check("cache: the persisted cache removes the redundant compiles",
          old == 18 and new == 9, "old=%d new=%d" % (old, new))


# =================================================== the kernel channel's outcome classes

def channel_tests(tmp, lake, ml, counter):
    run = StubRun(pathlib.Path(tmp) / "runs/run-b")
    (run.root / "lean").mkdir(parents=True, exist_ok=True)
    counter.write_text("", encoding="utf-8")

    def lean_file(name, body, statement=None):
        write_lean(run.root / name, body)
        return claim_for(run, name, statement)

    v = leanch.check(run, lean_file("ok.lean", GOOD, "theorem t : True := trivial"))
    check("channel: a good file passes", v["status"] == "PASS", v["why"][:120])
    check("channel: and the outcome says so, with the budget it was given",
          v["evidence"]["outcome"] == "ok" and v["evidence"]["max_heartbeats"] > 0,
          str(v["evidence"].get("outcome")))

    v = leanch.check(run, lean_file("s.lean", "import Mathlib\n\ntheorem s : True := SORRY\n"))
    check("channel: `sorry` is a FAIL with its own outcome",
          v["status"] == "FAIL" and v["evidence"]["outcome"] == "sorry", v["why"][:120])

    v = leanch.check(run, lean_file("hb.lean", "import Mathlib\n\ntheorem h : True := HEARTBEAT\n"))
    check("channel: an exhausted heartbeat budget is not reported as a false statement",
          v["status"] == "FAIL" and v["evidence"]["outcome"] == "heartbeats", v["why"][:160])
    check("channel: and the refusal routes it to the threshold cause",
          "--cause threshold" in v["why"], v["why"][:200])

    v = leanch.check(run, lean_file("rec.lean", "import Mathlib\n\ntheorem r : True := RECURSION\n"))
    check("channel: a recursion bound is its own outcome",
          v["status"] == "FAIL" and v["evidence"]["outcome"] == "recursion", v["why"][:160])

    v = leanch.check(run, lean_file("ub.lean",
                                    "import Mathlib\nset_option maxHeartbeats 0\n"
                                    "theorem q : True := trivial\n"))
    check("channel: an unbounded heartbeat budget is refused before compiling",
          v["status"] == "FAIL" and "maxHeartbeats 0" in v["why"], v["why"][:160])

    v = leanch.check(run, lean_file("bad.lean", "import Mathlib\n\ntheorem b : True := FAILHERE\n"))
    check("channel: an ordinary error is its own outcome",
          v["status"] == "FAIL" and v["evidence"]["outcome"] == "errors", v["why"][:120])

    v = leanch.check(run, lean_file("mismatch.lean", GOOD, "theorem zzz : False := trivial"))
    check("channel: a statement that is not in the file is refused",
          v["status"] == "FAIL" and "statement tampered" in v["why"], v["why"][:120])

    write_lean(run.root / "gone.lean", GOOD)
    v = leanch.check(run, {"id": "C1", "lean": {"file": "gone.lean"}})
    (run.root / "gone.lean").unlink()
    v = leanch.check(run, {"id": "C1", "lean": {"file": "gone.lean"}})
    check("channel: a missing source file is a FAIL, not a crash",
          v["status"] == "FAIL" and "missing" in v["why"], v["why"][:120])

    # The regression this suite exists for: a compile that never finishes must produce a recorded
    # verdict rather than an exception leaving the battery.
    write_lean(run.root / "slow.lean", "import Mathlib\n\ntheorem w : True := SLEEP\n")
    os.environ["STUB_SLEEP"] = "3"
    v = leanch.check(run, claim_for(run, "slow.lean"), timeout=1)
    check("channel: a wall-clock timeout is a SKIP with a reason, not an exception",
          v["status"] == "SKIP" and "did not finish" in v["why"], str(v)[:200])
    check("channel: and it says why a machine-dependent bound is not a refutation",
          "machine" in v["why"], v["why"][:200])
    os.environ.pop("STUB_SLEEP", None)

    # The import tax, measured instead of guessed.
    counter.write_text("", encoding="utf-8")
    os.environ["AR_LEAN_BASELINE"] = "1"
    leanch._COMPILE_CACHE.clear()
    leanch._DISK_CACHE.clear()
    leanch._BASELINES.clear()
    v = leanch.check(run, lean_file("base.lean", GOOD, "theorem t : True := trivial"))
    check("baseline: the import tax is measured once the switch is on",
          isinstance(v["evidence"]["import_baseline_s"], float), str(v["evidence"])[:200])
    check("baseline: and the evidence separates it from the elaboration",
          v["evidence"]["elaboration_s"] is not None, str(v["evidence"])[:200])
    n_before = invocations(counter)
    leanch._COMPILE_CACHE.clear()
    leanch._DISK_CACHE.clear()
    v = leanch.check(run, lean_file("base2.lean", GOOD, "theorem t : True := trivial"))
    check("baseline: and it is not re-measured for a second file with the same imports",
          invocations(counter) - n_before == 1, "%d new invocations" % (invocations(counter) - n_before))
    os.environ.pop("AR_LEAN_BASELINE", None)
    check("baseline: off by default, so a run does not pay for a diagnostic nobody asked for",
          leanch.baseline_seconds(lake, ml, run.root / "base.lean", run=run) is None)


def main():
    tmp = tempfile.mkdtemp(prefix="arl-leanpath-")
    saved = {k: os.environ.get(k) for k in ("AR_LAKE", "AR_MATHLIB", "AR_LEAN_BASELINE")}
    try:
        lake, ml, counter = make_env(tmp)
        cache_tests(tmp, lake, ml, counter)
        channel_tests(tmp, lake, ml, counter)
        if fails:
            print("\n%d test(s) failed: %s" % (len(fails), ", ".join(fails)))
            return 1
        print("\nall lean-path tests passed")
        return 0
    finally:
        for k, v in saved.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main())
