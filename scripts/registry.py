#!/usr/bin/env python3
"""ARL artifact registry.

Scans the canonical roots and emits one row per file:

    path, sha256, bytes, mtime, producer, status, supersedes, duplicate_of

`status` is decided by mechanical rules (see RULES below), never by human memory.
The scan is read-only; the only writes are the output files, written atomically.
Re-running is cheap: hashes are cached by (path, size, mtime_ns) in
`registry.cache.json`, and only new/changed files are re-read.

Usage
-----
    python registry.py                 # incremental scan -> registry.csv + registry.md
    python registry.py --verify        # ignore cache, re-hash everything
    python registry.py --check         # re-scan and diff against registry.csv; exit 1 on drift
    python registry.py --root PATH --out FILE   # ad-hoc single root (testing)
    python registry.py --max-size BYTES         # skip files larger than this (default: none)

RULES (status)
--------------
generated   extension in GENERATED_EXT, or a path component in GENERATED_DIRS
            (.lake/.git/__pycache__).  Rebuildable; never cite as a result.
superseded  a path component in ARCHIVE_DIRS (archive/superseded/old/attic), or a
            backup naming pattern (.bak/.old/.orig/PRE-...), or an older member of
            a supersession group: same (producer, logical stem, extension), newer
            content exists.  `.lean-delivery/<run-id>/` trees are one group; the
            newest run is authoritative, older runs superseded.
intermediate a path component in SCRATCH_DIRS (scratch/tmp/_intake/probes/work).
            Working copy or intake copy; may become authoritative only by promotion.
authoritative everything else.

`supersedes` lists the sha256 of older distinct contents this row replaces.
`duplicate_of` is the sha256-equal canonical copy (canonical root order:
campaign > engine > intake > backup; then newest mtime, then lexical path).

Safety
------
- never follows Windows junctions / reparse points (avoids 121 duplicate subtrees);
- never modifies scanned files;
- output is deterministic (sorted), so `--check` is a real drift test;
- cache is best-effort: deleting it only costs time, not correctness.
"""

from __future__ import annotations

import argparse
import csv
import fnmatch
import hashlib
import json
import os
import re
import sys
import tempfile
from collections import defaultdict

# ---------------------------------------------------------------- configuration
ROOTS = [
    ("campaign", r"D:\ARL\masa-selection-2026-09-20"),
    ("engine", r"D:\ARL\engine"),
    ("backup", r"D:\ARL\masa-private-backup"),
]
# Intake is part of campaign; listed separately only for producer inference.
INTAKE = r"D:\ARL\masa-selection-2026-09-20\records\_intake"

GENERATED_EXT = {
    ".olean", ".ilean", ".private", ".ir", ".c", ".barrel", ".o", ".a", ".so",
    ".dll", ".dylib", ".pyc", ".pack", ".idx", ".rev", ".obj", ".lib", ".exe",
}
GENERATED_DIRS = {".lake", ".git", "__pycache__", ".pytest_cache", "node_modules"}
ARCHIVE_DIRS = {"archive", "superseded", "old", "attic", "_archive"}
SCRATCH_DIRS = {"scratch", "tmp", "_intake", "probes", "work"}
EVIDENCE_NAMES = {"RECEIPT.jsonl", "SHA256SUMS.txt", "manifest.json", "witness.json"}

CANONICAL_RANK = {"campaign": 0, "engine": 1, "intake": 2, "backup": 3}

# producer inference: first matching component wins
LANE_RE = re.compile(r"^(trae-lane|wave|w\d+-|cb-|m\d+-|q\d+-|a\d+-)", re.I)
RUN_DIR_RE = re.compile(r"^\.lean-delivery$")
DATE_RE = re.compile(r"(20\d{2}-\d{2}-\d{2})")

DEFAULT_CONFIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "registry.config.json")


def load_config(path: str) -> dict:
    with open(path, encoding="utf-8") as f:
        cfg = json.load(f)
    cfg.setdefault("exclude", {})
    cfg["exclude"].setdefault("path_components", [])
    cfg["exclude"].setdefault("extensions", [])
    cfg.setdefault("advisory", {}).setdefault("globs", [])
    cfg.setdefault("compare", {})
    return cfg


def norm_rel(rel: str) -> str:
    return rel.replace("\\", "/")


def exclusion_rule(rel: str, ext: str, cfg: dict):
    """Return (rule, reason) if the file is filtered out before hashing."""
    parts = [p.lower() for p in norm_rel(rel).split("/")]
    for item in cfg["exclude"]["path_components"]:
        if item["value"].lower() in parts:
            return f"path_component:{item['value']}", item.get("reason", "")
    ext = ext.lower()
    for item in cfg["exclude"]["extensions"]:
        if item["value"].lower() == ext:
            return f"extension:{item['value']}", item.get("reason", "")
    return None


def advisory_rule(rel: str, cfg: dict):
    rel = norm_rel(rel)
    for item in cfg["advisory"]["globs"]:
        if fnmatch.fnmatchcase(rel, item["glob"]):
            return item["glob"], item.get("reason", "")
    return None


def producer_of(root_label: str, rel: str) -> str:
    parts = rel.replace("\\", "/").split("/")
    for p in parts:
        if LANE_RE.match(p):
            return p
    if any(p == ".lean-delivery" for p in parts):
        return "delivery-run"
    if root_label == "engine":
        return "engine"
    if root_label == "backup":
        return "backup"
    if parts and parts[0] in ("delivery", "papers", "note", "records", "tooling"):
        return parts[0]
    m = DATE_RE.search(rel)
    return f"campaign:{m.group(1)}" if m else "campaign"


def logical_key(root_label: str, rel: str):
    """(producer, stem, ext) with version/backup suffixes stripped."""
    producer = producer_of(root_label, rel)
    name = os.path.basename(rel)
    stem, ext = os.path.splitext(name)
    stem = re.sub(r"\.(bak|old|orig)([-._].*)?$", "", stem, flags=re.I)
    stem = re.sub(r"[-_]v\d+$", "", stem, flags=re.I)
    stem = re.sub(r"[-_]PRE[-_].*$", "", stem, flags=re.I)
    stem = re.sub(r"[-_]superseded.*$", "", stem, flags=re.I)
    return (producer, stem.lower(), ext.lower())


def is_reparse(path: str) -> bool:
    try:
        st = os.lstat(path)
    except OSError:
        return False
    return bool(getattr(st, "st_file_attributes", 0) & 0x400)  # FILE_ATTRIBUTE_REPARSE_POINT


def walk(root: str, prune_components=()):
    prune = {p.lower() for p in prune_components}
    for dp, dns, fns in os.walk(root, followlinks=False):
        dns[:] = [d for d in dns
                  if not is_reparse(os.path.join(dp, d))
                  and d.lower() not in prune]
        for fn in fns:
            p = os.path.join(dp, fn)
            if is_reparse(p):
                continue
            yield p


def sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb", buffering=1024 * 1024) as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def classify(root_label: str, rel: str, ext: str) -> str:
    parts = rel.replace("\\", "/").lower().split("/")
    if ext in GENERATED_EXT or any(p in GENERATED_DIRS for p in parts):
        return "generated"
    if any(p in ARCHIVE_DIRS for p in parts) or re.search(
        r"\.(bak|old|orig)([-._].*)?$", os.path.basename(rel), re.I
    ):
        return "superseded"
    if root_label == "intake" or any(p in SCRATCH_DIRS for p in parts):
        return "intermediate"
    return "authoritative"


def atomic_write(path: str, text: str):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(os.path.abspath(path)))
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(text)
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def load_cache(path: str):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", help="single root to scan (testing)")
    ap.add_argument("--label", default="campaign")
    ap.add_argument("--out", default="registry.csv")
    ap.add_argument("--cache", default="registry.cache.json")
    ap.add_argument("--config", default=DEFAULT_CONFIG)
    ap.add_argument("--verify", action="store_true", help="ignore cache")
    ap.add_argument("--check", action="store_true", help="diff against --out")
    ap.add_argument("--max-size", type=int, default=0)
    args = ap.parse_args(argv)

    cfg = load_config(args.config)
    roots = [(args.label, args.root)] if args.root else ROOTS
    cache = {} if args.verify else load_cache(args.cache)
    rows, new_cache = [], {}
    total = skipped = excluded = 0
    exclusions = defaultdict(lambda: {"files": 0, "bytes": 0, "reason": ""})

    for label, root in roots:
        if not os.path.isdir(root):
            print(f"WARN missing root: {root}", file=sys.stderr)
            continue
        for path in walk(root):
            total += 1
            rel = os.path.relpath(path, root)
            ext = os.path.splitext(path)[1].lower()
            rule = exclusion_rule(rel, ext, cfg)
            if rule:
                rule_name, reason = rule
                try:
                    size = os.stat(path).st_size
                except OSError:
                    skipped += 1
                    continue
                excluded += 1
                exclusions[rule_name]["files"] += 1
                exclusions[rule_name]["bytes"] += size
                exclusions[rule_name]["reason"] = reason
                continue
            try:
                st = os.stat(path)
            except OSError:
                skipped += 1
                continue
            if args.max_size and st.st_size > args.max_size:
                skipped += 1
                continue
            key = path
            c = cache.get(key)
            if c and c.get("size") == st.st_size and c.get("mtime_ns") == st.st_mtime_ns:
                digest = c["sha256"]
            else:
                try:
                    digest = sha256(path)
                except OSError:
                    skipped += 1
                    continue
            new_cache[key] = {"size": st.st_size, "mtime_ns": st.st_mtime_ns, "sha256": digest}
            adv = advisory_rule(rel, cfg)
            rows.append({
                "root": label,
                "relpath": rel,
                "path": path,
                "sha256": digest,
                "bytes": st.st_size,
                "mtime": st.st_mtime,
                "mtime_iso": __import__("datetime").datetime.fromtimestamp(st.st_mtime).isoformat(timespec="seconds"),
                "producer": producer_of(label, rel),
                "status": classify(label, rel, ext),
                "supersedes": "",
                "duplicate_of": "",
                "advisory": "1" if adv else "0",
                "advisory_rule": adv[0] if adv else "",
                "advisory_reason": adv[1] if adv else "",
            })

    # supersession within logical groups (distinct contents only)
    groups = defaultdict(list)
    for r in rows:
        groups[logical_key(r["root"], r["relpath"])].append(r)
    for _, members in groups.items():
        distinct = {}
        for r in members:
            distinct.setdefault(r["sha256"], []).append(r)
        if len(distinct) == 1:
            continue
        ordered = sorted(distinct.values(), key=lambda v: max(x["mtime"] for x in v), reverse=True)
        newest_sha = ordered[0][0]["sha256"]
        for older in ordered[1:]:
            for r in older:
                if r["status"] == "authoritative":
                    r["status"] = "superseded"
                r["supersedes"] = ""  # older rows replace nothing
                r["_superseded_by"] = newest_sha
        ordered[0][0]["supersedes"] = ";".join(o[0]["sha256"] for o in ordered[1:])

    # byte-identical copies: pick canonical, mark the rest
    by_hash = defaultdict(list)
    for r in rows:
        if r["status"] != "generated":
            by_hash[r["sha256"]].append(r)
    for _, copies in by_hash.items():
        if len(copies) < 2:
            continue
        copies.sort(key=lambda r: (CANONICAL_RANK.get(r["root"], 9), -r["mtime"], r["path"]))
        canon = copies[0]
        for r in copies[1:]:
            r["duplicate_of"] = canon["sha256"]
            if r["status"] == "authoritative" and r["root"] != "campaign":
                r["status"] = "superseded"

    rows.sort(key=lambda r: (CANONICAL_RANK.get(r["root"], 9), r["relpath"]))
    cols = ["root", "relpath", "path", "sha256", "bytes", "mtime", "mtime_iso",
            "producer", "status", "supersedes", "duplicate_of",
            "advisory", "advisory_rule", "advisory_reason"]
    import io
    s = io.StringIO()
    w = csv.DictWriter(s, fieldnames=cols, extrasaction="ignore", lineterminator="\n")
    w.writeheader()
    for r in rows:
        w.writerow(r)
    text = s.getvalue()

    def rule_line():
        parts = []
        for name, rec in sorted(exclusions.items()):
            parts.append(f"{name}={rec['files']}f/{rec['bytes']}B")
        return ", ".join(parts) if parts else "none"

    if args.check:
        try:
            with open(args.out, encoding="utf-8") as f:
                old_rows = list(csv.DictReader(f))
        except OSError:
            print("CHECK FAIL: no existing registry", file=sys.stderr)
            return 1

        old = {}
        old_filtered = 0
        for r in old_rows:
            rel = r["relpath"]
            if exclusion_rule(rel, os.path.splitext(rel)[1], cfg):
                old_filtered += 1
                continue
            old[(r["root"], rel)] = r
        cur = {(r["root"], r["relpath"]): r for r in rows}

        def is_adv(r):
            if r.get("advisory") in ("0", "1"):
                return r["advisory"] == "1"
            return advisory_rule(r["relpath"], cfg) is not None

        changed, missing, unreg = [], [], []
        for key, r in cur.items():
            o = old.get(key)
            if o is None:
                unreg.append(r)
            elif o["sha256"] != r["sha256"]:
                changed.append(r)
        for key, o in old.items():
            if key not in cur:
                missing.append(o)

        def split(items):
            adv = [r for r in items if is_adv(r)]
            blk = [r for r in items if not is_adv(r)]
            return blk, adv

        c_b, c_a = split(changed)
        m_b, m_a = split(missing)
        u_b, u_a = split(unreg)
        blocking = len(c_b) + len(m_b) + len(u_b)

        print("CHECK SUMMARY (compare=sha256 only; ignored: mtime, mtime_iso, duplicate_of, status, supersedes)")
        print(f"  rows current={len(cur)} old_after_filter={len(old)} old_filtered_out={old_filtered}")
        print(f"  changed={len(c_b)} missing={len(m_b)} unregistered={len(u_b)}")
        print(f"  advisory_changed={len(c_a)} advisory_missing={len(m_a)} advisory_unregistered={len(u_a)}")
        print(f"  filter: excluded_current={excluded} files/{sum(v['bytes'] for v in exclusions.values())} B ({rule_line()})")
        for label, items in (("changed", c_b), ("missing", m_b), ("unregistered", u_b)):
            for r in items[:5]:
                print(f"    {label}: {r['relpath']}")
        if blocking:
            print(f"CHECK FAIL: blocking drift changed={len(c_b)} missing={len(m_b)} unregistered={len(u_b)}", file=sys.stderr)
            atomic_write(args.cache, json.dumps(new_cache, sort_keys=True))
            return 1
        print("CHECK OK: no blocking drift; advisory hits do not fail")
        atomic_write(args.cache, json.dumps(new_cache, sort_keys=True))
        return 0

    atomic_write(args.out, text)
    atomic_write(args.cache, json.dumps(new_cache, sort_keys=True))
    exc_path = os.path.splitext(args.out)[0] + ".exclusions.json"
    atomic_write(exc_path, json.dumps({
        "config_version": cfg.get("version", 0),
        "rows_before": total,
        "rows_after": len(rows),
        "excluded_files": excluded,
        "excluded_bytes": sum(v["bytes"] for v in exclusions.values()),
        "rules": [{"rule": k, "files": v["files"], "bytes": v["bytes"], "reason": v["reason"]}
                  for k, v in sorted(exclusions.items())],
    }, indent=2, sort_keys=True))
    counts = defaultdict(int)
    for r in rows:
        counts[r["status"]] += 1
    print(f"scanned={total} rows={len(rows)} excluded={excluded} skipped={skipped} " +
          " ".join(f"{k}={v}" for k, v in sorted(counts.items())))
    print(f"filter: excluded={excluded} files/{sum(v['bytes'] for v in exclusions.values())} B; {rule_line()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
