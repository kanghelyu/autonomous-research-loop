"""Lean 4 verification channel + structured diagnostics.

A `lake env lean` exit code 0 on a file that imports Mathlib cannot be talked
out of, which is what the "false consensus" failure mode of LLM review loops
needs.

Beyond a plain compile, this module enforces:

  1. no `sorry` / `admit` / `sorryAx`  -- a proof that compiles with `sorry`
     proves nothing. NOTE: in Lean 4.35 such a file still exits 0, so the exit
     code alone is NOT sufficient; the warning text must be parsed.
  2. no user `axiom`                    -- otherwise the theorem is assumed.
  3. statement pinning                  -- the statement declared by the claim
     must appear verbatim in the file.

`compile_file` additionally returns per-line diagnostics, which the round-trip
and obligation loops in roundtrip.py consume.
"""
from __future__ import annotations

import glob
import hashlib
import json
import os
import pathlib
import re
import subprocess
import time

FORBIDDEN = {
    "sorry": re.compile(r"(?<![A-Za-z0-9_.])sorry(?![A-Za-z0-9_])"),
    "admit": re.compile(r"(?<![A-Za-z0-9_.])admit(?![A-Za-z0-9_])"),
    "sorryAx": re.compile(r"sorryAx"),
}
AXIOM_DECL = re.compile(r"^\s*(?:@\[[^\]]*\]\s*)?axiom\s+([A-Za-z_][A-Za-z0-9_'.]*)", re.M)
DIAG = re.compile(r"^(?P<file>[^:\n]+):(?P<line>\d+):(?P<col>\d+):\s*(?P<kind>error|warning):\s*(?P<msg>.*)$", re.M)
SORRY_WARN = re.compile(r"declaration uses [`'\"]sorry[`'\"]")


def find_lake() -> str | None:
    env = os.environ.get("AR_LAKE")
    if env and pathlib.Path(env).exists():
        return env
    import shutil

    onpath = shutil.which("lake")
    if onpath:
        return onpath
    cands = sorted(glob.glob(str(pathlib.Path.home() / ".elan/toolchains/*/bin/lake")))
    return cands[0] if cands else None


def find_mathlib() -> str | None:
    env = os.environ.get("AR_MATHLIB")
    if env and (pathlib.Path(env) / "lakefile.lean").exists():
        return env
    pats = [
        str(pathlib.Path.home() / "WorkBuddy AI/*/lean/mathlib4"),
        str(pathlib.Path.home() / "mathlib4"),
        str(pathlib.Path.home() / "lean/mathlib4"),
        str(pathlib.Path.home() / "projects/mathlib4"),
        "/opt/mathlib4",
    ]
    found = []
    for p in pats:
        for hit in glob.glob(p):
            if (pathlib.Path(hit) / "lakefile.lean").exists():
                found.append(hit)
    found.sort(key=lambda d: (pathlib.Path(d) / ".lake/build/lib/lean").exists(), reverse=True)
    return found[0] if found else None


def _normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def scan_source(src: str) -> list[str]:
    problems = []
    for name, rx in FORBIDDEN.items():
        if rx.search(src):
            problems.append(f"`{name}` appears in the source; such a proof proves nothing")
    ax = AXIOM_DECL.findall(src)
    if ax:
        problems.append(f"source declares user axiom(s): {', '.join(ax)}")
    return problems


#: A `lake env lean` invocation is dominated by loading Mathlib's oleans, not by elaborating the
#: file. On a full `import Mathlib` that load is minutes; the file itself is milliseconds. So the
#: unit to economise on is the *invocation*, and the two ways to economise are to not repeat one
#: and to make the ones that remain cheaper (`references/protocol.md`, "Lean verification
#: granularity").
#:
#: `_COMPILE_CACHE` is the in-process cache and has always been here: one verification pass asks
#: for the same file from the kernel channel and the back-translation path, and both would pay the
#: load. `_DISK_CACHE` is what was missing -- the in-process one dies when `ar verify` exits, so a
#: repair round recompiles every file, including the ones nothing touched. Keyed on content, so a
#: rewritten file is never served a stale verdict.
_COMPILE_CACHE: dict[tuple, dict] = {}
_DISK_CACHE: dict[str, dict] = {}
CACHE_FILE = ".compile-cache.jsonl"


def toolchain_id(lake: str, mathlib: str) -> str:
    """The identity a compile result belongs to: toolchain file, olean tree, lake binary.

    In the cache key because the same bytes compiled by another toolchain, or against another
    Mathlib, are a different claim about the world -- and a cache that ignored this would serve a
    verdict from a machine state that no longer exists.

    Deliberately cheap: two small reads and a directory stat, never a subprocess, and deliberately
    **not memoized**. Memoizing it was the first version, and it was a hole: a Mathlib rebuilt
    while a run was in progress changes the olean tree's mtime, and a process holding the old id
    would then serve verdicts from the tree that was just replaced. Re-reading costs microseconds
    against a compile that costs minutes, which is the whole reason the id exists.
    """
    parts = [lake, mathlib]
    try:
        parts.append(pathlib.Path(mathlib, "lean-toolchain").read_text(
            encoding="utf-8").strip())
    except OSError:
        parts.append("no-lean-toolchain-file")
    build = pathlib.Path(mathlib, ".lake/build/lib/lean")
    try:
        parts.append("%d" % int(build.stat().st_mtime))
    except OSError:
        parts.append("no-olean-tree")
    return hashlib.sha256("|".join(parts).encode("utf-8")).hexdigest()[:16]


def _disk_cache_path(run):
    if run is None:
        return None
    return pathlib.Path(run.root) / "lean" / CACHE_FILE


def _disk_cache(run) -> dict:
    """The run's persisted compile results, read once per process."""
    p = _disk_cache_path(run)
    if p is None:
        return {}
    k = str(p)
    if k in _DISK_CACHE:
        return _DISK_CACHE[k]
    out: dict = {}
    if p.is_file():
        for line in p.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                rec = json.loads(line)
            except ValueError:
                continue          # a torn line is a lost cache entry, not a lost run
            if rec.get("fp"):
                out[rec["fp"]] = rec
    _DISK_CACHE[k] = out
    return out


def _remember(run, fp: str, rec: dict) -> None:
    p = _disk_cache_path(run)
    if p is None:
        return
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(dict(rec, fp=fp), ensure_ascii=False, sort_keys=True) + "\n")
    _disk_cache(run)[fp] = dict(rec, fp=fp)


def _from_cache(rec: dict) -> dict:
    return {
        "returncode": rec["returncode"],
        "log": rec.get("log_tail", ""),
        "errors": rec.get("errors", []),
        "warnings": rec.get("warnings", []),
        "sorry_lines": rec.get("sorry_lines", []),
        "sorry_count": len(rec.get("sorry_lines", [])),
        "ok": rec["returncode"] == 0 and not rec.get("errors"),
        "cached": True,
        "seconds": rec.get("seconds"),
        "compiled_at": rec.get("at"),
    }


def compile_file(lake: str, mathlib: str, path, timeout: int = 600, run=None) -> dict:
    """Compile one .lean file inside the mathlib project; return diagnostics.

    Cached on the *inputs that determine the result*: the file's content hash, the lake binary,
    the Mathlib path, the toolchain identity and the timeout. In process first, then in the run's
    `lean/.compile-cache.jsonl` -- so a repair round that rewrote one claim recompiles one claim,
    instead of re-loading Mathlib for every file the run contains. The timeout is in the key
    because it is part of the command, and the cache is populated *after* a successful return, so
    a killed compile is never remembered as a result.

    A cache hit is not a free pass: it returns exactly what the same bytes produced under the same
    toolchain, and the caller is told it was a hit (`cached`, `seconds`, `compiled_at`) so the
    evidence can say so. What it must never do is hide a file whose content moved -- the key is a
    content hash, which is the point.

    When `run` is supplied, the call announces itself before and after via `run.heartbeat`. This is
    the step that made a live run unobservable: a Mathlib-importing compile writes nothing to disk
    for minutes, so without these two lines a slow compile and a deadlock look identical from
    outside the process. See references/pitfalls.md, item 12.
    """
    path = pathlib.Path(path)
    try:
        sha = hashlib.sha256(path.read_bytes()).hexdigest()
    except OSError:
        sha = None
    tid = toolchain_id(lake, mathlib)
    key = (str(path), sha, lake, mathlib, tid, timeout) if sha else None
    if key and key in _COMPILE_CACHE:
        if run:
            run.heartbeat("lean.compile", file=path.name, result="cache-hit",
                          from_compile_at=_COMPILE_CACHE[key].get("compiled_at"),
                          seconds=_COMPILE_CACHE[key].get("seconds"))
        # A hit is a hit on either path. Returning the stored dict unchanged reported
        # `cached: False` for a compile nobody performed -- the evidence said "the compiler ran"
        # when the whole point of the line is to say whether it did. Found by the suite's own
        # "the result says it was a hit" assertion.
        return dict(_COMPILE_CACHE[key], cached=True)
    if sha:
        rec = _disk_cache(run).get("|".join(str(x) for x in key))
        if rec is not None:
            out = _from_cache(rec)
            _COMPILE_CACHE[key] = out
            if run:
                run.heartbeat("lean.compile", file=path.name, result="cache-hit",
                              from_compile_at=rec.get("at"), seconds=rec.get("seconds"))
            return out

    if run:
        run.heartbeat("lean.compile", file=path.name, result="start",
                      timeout_s=timeout, cwd=mathlib, toolchain=tid)
    t0 = time.time()
    try:
        proc = subprocess.run(
            [lake, "env", "lean", str(path)],
            cwd=mathlib,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
    except subprocess.TimeoutExpired:
        if run:
            run.heartbeat("lean.compile", file=path.name, result="timeout",
                          seconds=round(time.time() - t0, 1))
        raise
    log = (proc.stdout or "") + (proc.stderr or "")
    errors, warnings = [], []
    for m in DIAG.finditer(log):
        rec = {"line": int(m.group("line")), "col": int(m.group("col")), "msg": m.group("msg")}
        (errors if m.group("kind") == "error" else warnings).append(rec)
    sorry_lines = sorted({w["line"] for w in warnings if SORRY_WARN.search(w["msg"])})
    seconds = round(time.time() - t0, 1)
    at = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    out = {
        "returncode": proc.returncode,
        "log": log,
        "errors": errors,
        "warnings": warnings,
        "sorry_lines": sorry_lines,
        "sorry_count": len(sorry_lines),
        "ok": proc.returncode == 0 and not errors,
        "cached": False,
        "seconds": seconds,
        "compiled_at": at,
    }
    if run:
        run.heartbeat("lean.compile", file=path.name, result="done",
                      seconds=seconds, returncode=proc.returncode,
                      errors=len(errors), sorry=len(sorry_lines))
    if key:
        _COMPILE_CACHE[key] = out
        _remember(run, "|".join(str(x) for x in key), {
            "file": path.name,
            "content_sha": sha,
            "lake": lake,
            "mathlib": mathlib,
            "toolchain": tid,
            "timeout": timeout,
            "returncode": proc.returncode,
            "errors": errors,
            "warnings": warnings,
            "sorry_lines": sorry_lines,
            "log_tail": log[-4000:],
            "seconds": seconds,
            "at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        })
    return out


def check(run, claim, timeout: int = 600) -> dict:
    spec = claim.get("lean")
    if not spec:
        return {"status": "SKIP", "why": "no lean channel declared"}
    lake, mathlib = find_lake(), find_mathlib()
    if not lake:
        return {"status": "SKIP",
                "why": "lake not found; set AR_LAKE and retry. This is a statement about "
                       "availability, not about the claim: on a machine whose LOCAL.md records "
                       "that no toolchain is installed *on purpose*, the SKIP is the expected "
                       "result and installing 6-10 GB to clear it is not a task a run may take "
                       "on itself"}
    if not mathlib:
        return {"status": "SKIP", "why": "mathlib4 not found; set AR_MATHLIB and retry"}

    src_p = run.root / spec["file"]
    if not src_p.exists():
        return {"status": "FAIL", "why": f"Lean source file missing: {spec['file']}"}
    src = src_p.read_text(encoding="utf-8")

    problems = scan_source(src)
    if problems:
        return {"status": "FAIL", "why": "; ".join(problems), "evidence": {"file": spec["file"]}}

    stmt = spec.get("statement")
    if stmt and _normalize(stmt) not in _normalize(src):
        return {
            "status": "FAIL",
            "why": "statement tampered with: the declared statement does not appear "
                   "verbatim in the Lean source",
            "evidence": {"declared": stmt, "file": spec["file"]},
        }

    diag = compile_file(lake, mathlib, src_p, timeout=timeout, run=run)
    ev = {
        "lake": lake,
        "mathlib": mathlib,
        "toolchain": toolchain_id(lake, mathlib),
        "returncode": diag["returncode"],
        "sorry_lines": diag["sorry_lines"],
        "errors": diag["errors"][:8],
        "log_tail": diag["log"][-2000:],
        # Whether this verdict came from the compiler or from a compile of the same bytes under
        # the same toolchain. A reader of the deliverable is entitled to know which, and the
        # seconds of the compile it reuses are the honest number to print.
        "compile_cache": "hit" if diag.get("cached") else "miss",
        "compile_seconds": diag.get("seconds"),
        "compile_at": diag.get("compiled_at"),
    }
    if diag["sorry_count"]:
        return {"status": "FAIL",
                "why": f"{diag['sorry_count']} occurrence(s) of `sorry`; the proof is not closed",
                "evidence": ev}
    if not diag["ok"]:
        return {"status": "FAIL",
                "why": f"Lean compilation failed (exit code {diag['returncode']}, "
                       f"{len(diag['errors'])} error(s))",
                "evidence": ev}
    return {
        "status": "PASS",
        "why": "Lean kernel passed: compiles, no `sorry`, no user axioms, "
               "statement matches the declaration",
        "evidence": ev,
    }
