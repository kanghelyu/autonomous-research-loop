"""Validate the reviewed source set and staged bytes without printing secrets.

This is a source-snapshot guard, not a guarantee of complete secret detection.
The manifest is intentionally explicit; private directory names in source paths
are not permission to include the corresponding data.
"""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess

ROOT = Path(__file__).resolve().parents[1]
SECRET_PATTERNS = (
    re.compile(r"(?:gh[pousr]_[A-Za-z0-9]{25,}|github_pat_[A-Za-z0-9_]{30,})"),
    re.compile(r"\bsk-[A-Za-z0-9_-]{24,}"),
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(r"(?i)(?:api[_-]?key|password|access_token)\s*[:=]\s*[\"'][A-Za-z0-9_/-]{24,}[\"']"),
)
DENIED_PARTS = {"benchmark_private", "card_sources", "scratch", "outputs", "research", "research_planning",
                "governance", "reviews", ".venv_exp", "gencdsr_venv", ".dsh", "__pycache__"}
DENIED_NAMES = {"gen_hidden_tasks_v1_0.py", "test_d1_matcher.py", "score_v1_0.py", "score_d2_api_v2_0.py"}


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])


def check(staged=False):
    manifest = json.loads((ROOT / "share_manifest.json").read_bytes())
    files = manifest["files"]
    if manifest["schema"] != "mathatlas.source_share_manifest.v1" or type(files) is not list or len(files) != len(set(files)):
        raise ValueError("invalid source sharing manifest")
    if staged:
        indexed = set(git("ls-files", "-z").decode().strip("\0").split("\0"))
        if indexed != set(files):
            raise ValueError("staged source set differs from reviewed manifest")
    hashes, total = {}, 0
    for name in files:
        rel = PurePosixPath(name)
        if (rel.is_absolute() or ".." in rel.parts or "\\" in name or set(rel.parts) & DENIED_PARTS
                or rel.name in DENIED_NAMES or (rel.suffix not in {".py", ".json", ".md", ".txt"}
                                              and name not in {".gitignore", ".gitattributes"})):
            raise ValueError("prohibited shared path: " + name)
        path = ROOT / name
        for part in (path, *path.parents):
            info = part.lstat()
            if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & 0x400:
                raise ValueError("shared path contains link/reparse point: " + name)
            if part == ROOT:
                break
        raw = path.read_bytes()
        if staged:
            index_raw = git("show", ":" + name)
            if raw != index_raw:
                raise ValueError("staged bytes differ from reviewed worktree: " + name)
            raw = index_raw
        if len(raw) > 2_000_000:
            raise ValueError("unexpected large source file: " + name)
        text = raw.decode("utf-8")
        if any(pattern.search(text) for pattern in SECRET_PATTERNS):
            raise ValueError("possible credential in shared file (content suppressed): " + name)
        hashes[name] = hashlib.sha256(raw).hexdigest()
        total += len(raw)
    root_digest = hashlib.sha256(json.dumps(hashes, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    return {"status": "PASS", "n_files": len(files), "bytes": total, "content_root_sha256": root_digest,
            "staged_bytes_checked": staged, "denied_paths_included": False,
            "limits": "allowlist plus credential patterns; not a universal secret-detection guarantee"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--staged", action="store_true")
    print(json.dumps(check(parser.parse_args().staged)))
