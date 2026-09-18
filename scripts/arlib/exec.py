"""Provenance-recorded execution.

The only sanctioned way for a number to enter the deliverable is through this
module. Every run records the script, its argv, exit code, stdout hash, output
hashes, wall time and the AR_PROBE flag. The renderer refuses to print a claim
whose provenance cannot be resolved.

This is the direct answer to the PRBench failure mode "fabricated data": if a
number has no execution record, it does not exist.
"""
from __future__ import annotations

import json
import os
import pathlib
import subprocess
import sys
import time

from .state import _now, sha16, sha16_file

#: Interpreter search order for artifact scripts and the symbolic worker.
#:
#: `AR_PYTHON` wins, then an isolated virtualenv if one exists, then the
#: interpreter running this process. The earlier version hardcoded a single
#: absolute path into one machine's venv, which made the whole engine work on
#: exactly one computer -- invisible while developing on that computer, and
#: fatal the moment anyone installs it from a repository.
PYTHON_CANDIDATES = (
    "~/.workbuddy-ai/binaries/python/envs/default/bin/python",
    "~/.workbuddy-ai/binaries/python/envs/default/bin/python3",
)


def interpreter() -> str:
    env = os.environ.get("AR_PYTHON")
    if env:
        p = pathlib.Path(env).expanduser()
        if p.exists():
            return str(p)
    for cand in PYTHON_CANDIDATES:
        p = pathlib.Path(cand).expanduser()
        if p.exists():
            return str(p)
    return sys.executable


def has_sympy(python: str | None = None) -> bool:
    """Whether the chosen interpreter can import sympy.

    Checked rather than assumed: the symbolic channel is a SKIP without it, and
    a silent SKIP is easy to mistake for a pass.
    """
    try:
        proc = subprocess.run([python or interpreter(), "-c", "import sympy"],
                              capture_output=True, timeout=120)
        return proc.returncode == 0
    except Exception:  # noqa: BLE001
        return False


def provenance_path(run) -> pathlib.Path:
    return run.root / "artifacts" / "provenance.jsonl"


def load_provenance(run) -> list[dict]:
    p = provenance_path(run)
    if not p.exists():
        return []
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]


def get_provenance(run, artifact_id: str) -> dict | None:
    for rec in reversed(load_provenance(run)):
        if rec["artifact"] == artifact_id:
            return rec
    return None


def run_script(
    run,
    script,
    artifact_id: str,
    out=None,
    probe: bool = False,
    timeout: int = 600,
    extra_args: list[str] | None = None,
) -> dict:
    """Execute a script inside the run sandbox and record provenance.

    Convention the script must honour:

      * read env ``AR_OUT``   -- path where the machine-readable result must be
        written as ``{"columns": [...], "rows": [[...], ...]}``
      * read env ``AR_PROBE`` -- when "1", perturb one internal parameter by
        roughly 3 percent and still write a result of the same shape. A script
        that ignores AR_PROBE is flagged as non-sensitive, which is the
        signature of a hardcoded answer.

    Artifact ids ending in ``.rerun_a`` / ``.rerun_b`` / ``.probe`` are
    intentionally NOT appended to the provenance log: they are probe runs whose
    only purpose is comparison against the recorded baseline.
    """
    script = pathlib.Path(script).resolve()
    out = pathlib.Path(out).resolve() if out else (run.root / "artifacts" / "out" / f"{artifact_id}.json")
    out.parent.mkdir(parents=True, exist_ok=True)

    # Freshness is established by modification time, not by deleting the old
    # file first. The earlier version unlinked `out` before running the script,
    # which made the loop depend on delete permission to function at all: in a
    # sandbox that gates bulk deletions, the run aborted mid-battery with
    # SAFE_DELETE_BULK_CONFIRM_REQUIRED and three claims left `open`. An
    # unattended loop must not need to destroy anything in order to run.
    #
    # The mtime check is also strictly stronger than the unlink. It detects a
    # script that exits 0 without writing its output even when a stale file is
    # present, which is a silent-failure mode the unlink version could only
    # catch by the file's absence.
    pre_mtime = out.stat().st_mtime_ns if out.exists() else None
    pre_sha = sha16_file(out) if out.exists() else None

    env = dict(os.environ)
    env["AR_OUT"] = str(out)
    env["AR_RUN"] = str(run.root)
    env["AR_PROBE"] = "1" if probe else "0"
    env["PYTHONHASHSEED"] = "0"
    env.setdefault("PYTHONDONTWRITEBYTECODE", "1")

    argv = [interpreter(), str(script)] + (extra_args or [])
    run.heartbeat("exec", artifact=artifact_id, result="start",
                  script=script.name, probe=bool(probe))
    t0 = time.time()
    try:
        proc = subprocess.run(argv, capture_output=True, text=True, env=env, timeout=timeout)
    except subprocess.TimeoutExpired:
        run.heartbeat("exec", artifact=artifact_id, result="timeout",
                      seconds=round(time.time() - t0, 1))
        raise
    dur = round(time.time() - t0, 3)

    post_mtime = out.stat().st_mtime_ns if out.exists() else None
    post_sha = sha16_file(out) if out.exists() else None
    # Fresh if the file is new, or was rewritten. mtime alone would misjudge on a
    # filesystem with coarse timestamp granularity, so the content hash is
    # checked as well; both files here are small.
    wrote = out.exists() and (pre_mtime is None or post_mtime != pre_mtime
                              or post_sha != pre_sha)
    run.heartbeat("exec", artifact=artifact_id, result="done",
                  seconds=dur, exit=proc.returncode,
                  wrote_output=wrote)

    is_probe = artifact_id.endswith((".rerun_a", ".rerun_b", ".probe"))
    rec = {
        "artifact": artifact_id,
        "script": str(script.relative_to(run.root)) if str(script).startswith(str(run.root)) else str(script),
        "script_sha": sha16_file(script),
        "argv": argv,
        "probe": bool(probe),
        "exit": proc.returncode,
        "stdout_sha": sha16(proc.stdout),
        "stdout_tail": proc.stdout[-1200:],
        "stderr_tail": proc.stderr[-1200:],
        "out": str(out.relative_to(run.root)),
        # A stale file left over from an earlier run must never be reported as
        # this run's output, so the hash is only recorded when the script
        # actually rewrote it.
        "out_sha": sha16_file(out) if wrote else None,
        "out_fresh": wrote,
        "duration_s": dur,
        "ts": _now(),
        "ephemeral": is_probe,
    }
    if not is_probe:
        with provenance_path(run).open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
    return rec


def load_table(run, artifact_id: str) -> dict | None:
    rec = get_provenance(run, artifact_id)
    if not rec or not rec.get("out_sha"):
        return None
    p = run.root / rec["out"]
    if not p.exists():
        return None
    return json.loads(p.read_text(encoding="utf-8"))


def numeric_literals(text: str, min_digits: int = 6) -> list[str]:
    """Extract decimal literals with at least `min_digits` significant digits."""
    import re

    out = []
    for m in re.finditer(r"-?\d+\.\d+(?:[eE][-+]?\d+)?", text):
        s = m.group(0)
        digits = re.sub(r"[^0-9]", "", s.split("e")[0].split("E")[0]).lstrip("0")
        if len(digits) >= min_digits:
            out.append(s)
    return out
