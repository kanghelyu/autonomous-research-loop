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


_COMPILE_CACHE: dict[tuple[str, str, str], dict] = {}


def compile_file(lake: str, mathlib: str, path, timeout: int = 600, run=None) -> dict:
    """Compile one .lean file inside the mathlib project; return diagnostics.

    Results are cached on (path, content hash, lake). A single verification
    pass asks for the same file from three different channels -- kernel,
    statement fidelity and obligations -- and each compile costs a full Mathlib
    import. The cache is keyed on content, so a rewritten file (for example a
    regenerated probe) is never served a stale verdict.

    When `run` is supplied, the call announces itself before and after via
    `run.heartbeat`. This is the step that made a live run unobservable: a
    Mathlib-importing compile writes nothing to disk for minutes, so without
    these two lines a slow compile and a deadlock look identical from outside
    the process. See references/pitfalls.md, item 12.
    """
    path = pathlib.Path(path)
    try:
        key = (str(path), hashlib.sha256(path.read_bytes()).hexdigest(), lake)
    except OSError:
        key = None
    if key and key in _COMPILE_CACHE:
        if run:
            run.heartbeat("lean.compile", file=path.name, result="cache-hit")
        return _COMPILE_CACHE[key]

    if run:
        run.heartbeat("lean.compile", file=path.name, result="start",
                      timeout_s=timeout, cwd=mathlib)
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
    out = {
        "returncode": proc.returncode,
        "log": log,
        "errors": errors,
        "warnings": warnings,
        "sorry_lines": sorry_lines,
        "sorry_count": len(sorry_lines),
        "ok": proc.returncode == 0 and not errors,
    }
    if run:
        run.heartbeat("lean.compile", file=path.name, result="done",
                      seconds=round(time.time() - t0, 1), returncode=proc.returncode,
                      errors=len(errors), sorry=len(sorry_lines))
    if key:
        _COMPILE_CACHE[key] = out
    return out


def check(run, claim, timeout: int = 600) -> dict:
    spec = claim.get("lean")
    if not spec:
        return {"status": "SKIP", "why": "no lean channel declared"}
    lake, mathlib = find_lake(), find_mathlib()
    if not lake:
        return {"status": "SKIP", "why": "lake not found; set AR_LAKE and retry"}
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
        "returncode": diag["returncode"],
        "sorry_lines": diag["sorry_lines"],
        "errors": diag["errors"][:8],
        "log_tail": diag["log"][-2000:],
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
