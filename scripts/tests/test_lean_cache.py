#!/usr/bin/env python3
"""Tests for the Lean compile cache (`arlib/lean.py`).

The cache exists because a `lake env lean` invocation is dominated by loading Mathlib's oleans,
not by elaborating the file: minutes per invocation, and the engine spent two per claim per
verification pass -- and a fresh process per pass, so nothing was ever reused.

These tests need **no Lean toolchain**: they point `compile_file` at a stub `lake` that records
its invocations. That is the point of testing it this way -- the property under test is *how many
compiles happen*, which is machine-independent, and it can be checked on a machine where Lean is
deliberately not installed.

Run from anywhere: `python3 scripts/tests/test_lean_cache.py`.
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
if "SORRY" in text:
    sys.stderr.write("%s:7:1: warning: declaration uses 'sorry'\\n" % target)
sys.exit(0)
'''


def make_env(tmp):
    """A fake mathlib project, a stub lake, and a counter."""
    ml = pathlib.Path(tmp) / "mathlib4"
    (ml / ".lake/build/lib/lean").mkdir(parents=True, exist_ok=True)
    (ml / "lean-toolchain").write_text("leanprover/lean4:v4.35.0-rc2\n", encoding="utf-8")
    lake = pathlib.Path(tmp) / "lake"
    lake.write_text(STUB.format(py=sys.executable), encoding="utf-8")
    lake.chmod(0o755)
    counter = pathlib.Path(tmp) / "invocations.log"
    counter.write_text("", encoding="utf-8")
    os.environ["STUB_COUNTER"] = str(counter)
    return str(lake), str(ml), counter


def invocations(counter):
    return len([l for l in counter.read_text(encoding="utf-8").splitlines() if l.strip()])


def write_lean(path, text):
    path = pathlib.Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def main():
    tmp = tempfile.mkdtemp(prefix="arl-leancache-")
    try:
        lake, ml, counter = make_env(tmp)
        run = StubRun(pathlib.Path(tmp) / "run")
        (run.root / "lean").mkdir(parents=True, exist_ok=True)
        src = write_lean(pathlib.Path(tmp) / "C1.lean", "theorem t : True := trivial\n")

        a = leanch.compile_file(lake, ml, src, run=run)
        check("first compile invokes the compiler", invocations(counter) == 1,
              str(invocations(counter)))
        check("its verdict is not marked cached", a["cached"] is False and a["ok"] is True, str(a))

        b = leanch.compile_file(lake, ml, src, run=run)
        check("same process, same bytes: no second invocation", invocations(counter) == 1,
              str(invocations(counter)))
        check("and the result says it was a hit", b["cached"] is True, str(b))
        check("a hit is a verdict, not an absence", b["ok"] is True and b["returncode"] == 0, str(b))

        # A new *process* is the real situation: every `ar verify` is one. The in-process cache
        # goes with it, so what saves the load here is the on-disk record.
        leanch._COMPILE_CACHE.clear()
        c = leanch.compile_file(lake, ml, src, run=run)
        check("new process, same bytes: the on-disk cache serves it",
              invocations(counter) == 1 and c["cached"] is True, str(c))
        check("and it reports when the compile it reuses happened",
              bool(c.get("compiled_at")) and isinstance(c.get("seconds"), float), str(c))

        probe = subprocess.run(
            [sys.executable, "-c",
             "import sys,pathlib;sys.path.insert(0, %r);from arlib import lean as L;"
             "r=type('R',(),{'root':pathlib.Path(%r),'heartbeat':lambda *a,**k:None})();"
             "d=L.compile_file(%r,%r,pathlib.Path(%r),run=r);print('cached=%%s' %% d['cached'])"
             % (str(SKILL / "scripts"), str(run.root), lake, ml, str(src))],
            capture_output=True, text=True, cwd=str(SKILL), env=dict(os.environ))
        check("a genuinely separate interpreter also gets the hit",
              "cached=True" in probe.stdout and invocations(counter) == 1,
              (probe.stdout + probe.stderr).strip()[:200])

        # Changing the bytes must invalidate. This is the property the cache must never trade away.
        write_lean(src, "theorem t : True := by trivial\n")
        d = leanch.compile_file(lake, ml, src, run=run)
        check("changed bytes compile again", invocations(counter) == 2 and d["cached"] is False,
              str(invocations(counter)))

        # The toolchain identity is in the key: a rebuilt Mathlib invalidates every result.
        (pathlib.Path(ml) / "lean-toolchain").write_text("leanprover/lean4:v4.36.0\n",
                                                        encoding="utf-8")
        e = leanch.compile_file(lake, ml, src, run=run)
        check("a different toolchain compiles again",
              invocations(counter) == 3 and e["cached"] is False, str(invocations(counter)))
        time.sleep(1.1)
        os.utime(pathlib.Path(ml) / ".lake/build/lib/lean", None)
        f = leanch.compile_file(lake, ml, src, run=run)
        check("a touched olean tree compiles again",
              invocations(counter) == 4 and f["cached"] is False, str(invocations(counter)))

        g = leanch.compile_file(lake, ml, src, timeout=30, run=run)
        check("a different timeout is a different command",
              invocations(counter) == 5 and g["cached"] is False, str(invocations(counter)))

        # Diagnostics survive the round trip, and a cached failure is still a failure.
        bad = write_lean(pathlib.Path(tmp) / "C2.lean", "theorem u : True := FAILHERE\n")
        h = leanch.compile_file(lake, ml, bad, run=run)
        check("a failing compile is parsed", h["ok"] is False and h["errors"]
              and h["errors"][0]["line"] == 3, str(h["errors"])[:200])
        leanch._COMPILE_CACHE.clear()
        i = leanch.compile_file(lake, ml, bad, run=run)
        check("a cached failure is still a failure",
              i["cached"] is True and i["ok"] is False and i["errors"], str(i)[:200])

        sorry = write_lean(pathlib.Path(tmp) / "C3.lean", "theorem v : True := SORRY\n")
        j = leanch.compile_file(lake, ml, sorry, run=run)
        check("a sorry warning is attributed to its line",
              j["sorry_count"] == 1 and j["sorry_lines"] == [7], str(j["sorry_lines"]))

        # A killed compile is not a result.
        slow = write_lean(pathlib.Path(tmp) / "C4.lean", "theorem w : True := SLEEP\n")
        os.environ["STUB_SLEEP"] = "3"
        try:
            leanch.compile_file(lake, ml, slow, timeout=1, run=run)
            check("a timeout raises rather than returning", False, "no TimeoutExpired")
        except subprocess.TimeoutExpired:
            check("a timeout raises rather than returning", True)
        before = invocations(counter)
        try:
            leanch.compile_file(lake, ml, slow, timeout=1, run=run)
        except subprocess.TimeoutExpired:
            pass
        check("a timed-out compile is never served from the cache",
              invocations(counter) == before + 1, str(invocations(counter)))

        # ---- the measurement, in the unit that matters: invocations.
        # Six files (three claims x claim file + probe), three rounds, two files rewritten in
        # round 2 and one in round 3. Every round is a fresh process, which is what `ar verify` is.
        def scenario(persist: bool):
            d = pathlib.Path(tempfile.mkdtemp(dir=tmp, prefix="sc-"))
            r = StubRun(d / "run")
            files = {}
            for n in range(1, 4):
                files["c%d.lean" % n] = write_lean(d / ("c%d.lean" % n), "theorem t%d : True := trivial\n" % n)
                files["p%d.lean" % n] = write_lean(d / ("p%d.lean" % n), "theorem t%d : True := trivial\n" % n)
            counter.write_text("", encoding="utf-8")
            for rnd in (1, 2, 3):
                leanch._COMPILE_CACHE.clear()          # a fresh process
                if not persist:
                    leanch._DISK_CACHE.clear()         # the old behaviour: nothing persisted
                    for f in (d / "run" / "lean").glob("*.jsonl"):
                        f.unlink()
                if rnd == 2:
                    for n in (1, 2):
                        write_lean(files["c%d.lean" % n], "theorem t%d : True := by trivial\n" % n)
                if rnd == 3:
                    write_lean(files["p1.lean"], "theorem t1 : True := by trivial\n")
                for f in files.values():
                    leanch.compile_file(lake, ml, f, run=r)
            return invocations(counter)

        old = scenario(persist=False)
        new = scenario(persist=True)
        print("\n  three verification passes over six files, each pass a fresh process:")
        print("    without the on-disk cache: %d compiles" % old)
        print("    with    the on-disk cache: %d compiles" % new)
        check("the cache removes the redundant compiles", new < old and new == 9 and old == 18,
              "old=%d new=%d" % (old, new))

        if fails:
            print("\n%d test(s) failed: %s" % (len(fails), ", ".join(fails)))
            return 1
        print("\nall lean-cache tests passed")
        return 0
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main())
