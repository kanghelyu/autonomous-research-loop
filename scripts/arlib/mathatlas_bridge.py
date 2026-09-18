"""MathAtlas bridge: offline access to the vendored MathAtlas research core.

MathAtlas (``mathatlas/``) is a separate, independently governed project, kept
byte-identical to the reviewed fork. This module exposes four read-only surfaces
so the loop can use it without absorbing its governance:

  profile    validate the declarative institution profiles               (SCOPE)
  retrieve   deterministic lexical retrieval over a pluggable corpus     (LITERATURE)
  boundary   share-boundary audit of the vendored tree or of a run tree  (after PAPER)
  selftest   the vendor's own manifest check and synthetic test suite    (any time)

Three properties are deliberate and must not be relaxed:

* **Offline.** No surface here opens a socket. MathAtlas's retrieval, generation
  and judging pipelines *can* call models; the bridge deliberately reaches only
  the parts that cannot, so the loop's "never asks, never hangs" guarantees are
  untouched. Every surface runs to completion with the network down.
* **Not evidence.** None of these surfaces is a verification channel and none
  contributes to a claim verdict. `retrieve` returns a ranking, which is a
  reading list, not a proof. Keeping it off the battery is what stops a
  retrieval score from being mistaken for mathematics -- MathAtlas says the same
  thing about its own metrics ("检索指标不替代数学答案质量").
* **Read-only.** Nothing here writes into a run directory.

Exit codes, which differ from the rest of `ar` on purpose:

  0  the surface ran and passed
  1  the surface ran and failed
  2  REFUSED: a precondition for a trustworthy verdict is unmet. This is not a
     pass and not a failure. A verdict that cannot be trusted is not reported.
  4  SKIP: the question is empty or undecidable here (a query that the ASCII
     tokenizer reduces to no terms, an unreadable corpus). An empty result is
     evidence of nothing, so it is never returned as a successful search.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import pathlib
import re
import stat
import subprocess
import sys
import tempfile

#: The vendored snapshot. `__file__` is <skill>/scripts/arlib/mathatlas_bridge.py.
VENDOR = pathlib.Path(__file__).resolve().parents[2] / "mathatlas"

EXIT_OK = 0
EXIT_FAIL = 1
EXIT_REFUSED = 2
EXIT_SKIP = 4

#: Vendor module key -> path relative to VENDOR. Loaded lazily by file path: the
#: vendored tree has no packages and no install step, and adding an `__init__.py`
#: would change the reviewed source set, which the vendor's manifest forbids.
VENDOR_MODULES = {
    "manifest": "tools/check_share_manifest.py",
    "retrieval": "pipelines/experiment_local_v1_0/retrieval_engine_v1_0.py",
    "validator": "pipelines/mathatlas_institution_profile_candidate_v0_1/validator.py",
}

#: Extensions the ARL run tree actually produces. This is ARL's own policy for
#: its own artifacts, NOT MathAtlas's whitelist: the vendor allowlists only
#: .py/.json/.md/.txt because its tree contains only source. A run tree is
#: evidence, so it legitimately carries .jsonl (claims, provenance, failures),
#: .lean (formal sources), .log (the heartbeat), .html and .tex (deliverables).
#: Widening the vendor's list would be a governance change; keeping a separate,
#: explicitly named policy is not.
RUN_EXTENSIONS = frozenset(
    {".json", ".jsonl", ".md", ".html", ".tex", ".py", ".lean", ".log"}
)
RUN_MAX_BYTES = 2_000_000

_CACHE: dict[str, object] = {}


# ------------------------------------------------------------------ vendor load
def _load(key: str):
    """Import one vendored module by path, or raise RuntimeError."""
    if key in _CACHE:
        return _CACHE[key]
    rel = VENDOR_MODULES.get(key)
    if rel is None:
        raise RuntimeError(f"unknown vendor module: {key}")
    path = VENDOR / rel
    if not path.is_file():
        raise RuntimeError(
            f"vendored MathAtlas module is missing: {path}. "
            f"The snapshot at {VENDOR} is incomplete."
        )
    spec = importlib.util.spec_from_file_location(f"_mathatlas_{key}", path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load vendored module: {path}")
    module = importlib.util.module_from_spec(spec)
    # Registered before exec: the vendored modules raise during import and a
    # half-initialised module left in sys.modules would be reused by the next
    # call, caching the failure as if it were a result.
    sys.modules[spec.name] = module
    # The snapshot's whole claim is that it is byte-identical to the reviewed
    # fork, so importing it must not leave bytecode caches inside it. Leaving that
    # to the ambient PYTHONDONTWRITEBYTECODE would make the invariant depend on
    # where the process was started -- it is set in the agent this was written in,
    # and absent on a stock machine, where the first `ar mathatlas retrieve` would
    # quietly write __pycache__ directories into the vendored tree.
    previous_flag = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        spec.loader.exec_module(module)
    except BaseException:
        sys.modules.pop(spec.name, None)
        raise
    finally:
        sys.dont_write_bytecode = previous_flag
    _CACHE[key] = module
    return module


def _need(module, *names):
    """Fetch attributes off a vendored module, refusing loudly if any is gone.

    The bridge calls vendor helpers whose leading underscore marks them private
    by convention, not by contract. A silent fallback to a reimplementation
    would let the bridge drift from the engine it claims to report on, so a
    missing name is REFUSED rather than worked around.
    """
    missing = [n for n in names if not hasattr(module, n)]
    if missing:
        raise RuntimeError(
            "vendored MathAtlas no longer exposes "
            + ", ".join(missing)
            + " -- the bridge must be updated rather than guessing"
        )
    return [getattr(module, n) for n in names]


def vendor_root() -> pathlib.Path:
    return VENDOR


# ---------------------------------------------------------------------- profile
def _profile_files() -> list[pathlib.Path]:
    directory = VENDOR / "institutions"
    if not directory.is_dir():
        return []
    return sorted(p for p in directory.glob("*/*.json") if p.is_file())


def run_profile(names: list[str] | None = None) -> tuple[int, dict]:
    validator = _load("validator")
    (validate_bytes,) = _need(validator, "validate_bytes")
    # The vendor guards its own validation procedure with an exact-runtime
    # requirement, so that a "valid" verdict is reproducible. Ask the vendor for
    # that verdict instead of restating the rule here and letting the two drift.
    guard = getattr(validator, "_runtime_error", None)
    guard_reason = guard() if callable(guard) else "vendor guard unavailable"

    files = _profile_files()
    if names:
        wanted = set(names)
        files = [p for p in files if p.parent.name in wanted]
        absent = sorted(wanted - {p.parent.name for p in files})
        if absent:
            return EXIT_REFUSED, {
                "status": "REFUSED",
                "why": f"no such institution profile: {', '.join(absent)}",
                "available": sorted(p.parent.name for p in _profile_files()),
            }
    if not files:
        return EXIT_REFUSED, {
            "status": "REFUSED",
            "why": f"no institution profiles found under {VENDOR / 'institutions'}",
        }

    rows = []
    for path in files:
        raw = path.read_bytes()
        row = {
            "institution": path.parent.name,
            "file": path.name,
            "bytes": len(raw),
            "sha256": hashlib.sha256(raw).hexdigest(),
        }
        try:
            validate_bytes(raw)
            row["verdict"] = "PASS"
        except Exception as exc:  # noqa: BLE001 -- the vendor's own verdict text
            row["verdict"] = "FAIL"
            row["why"] = str(exc)
        rows.append(row)

    failed = [r for r in rows if r["verdict"] != "PASS"]
    authoritative = guard_reason is None
    report = {
        "status": "FAIL" if failed else ("PASS" if authoritative else "REFUSED"),
        "authoritative": authoritative,
        "vendor_runtime_guard": "satisfied" if authoritative else guard_reason,
        "note": (
            "profile validation is a declarative structure check, never an "
            "authorization: every profile carries authority_effects false"
        ),
        "profiles": rows,
    }
    if failed:
        return EXIT_FAIL, report
    if not authoritative:
        report["why"] = (
            "profiles parsed, but the vendor requires a specific runtime before "
            "a profile verdict may be relied on; this run does not satisfy it"
        )
        return EXIT_REFUSED, report
    return EXIT_OK, report


# --------------------------------------------------------------------- retrieve
def _read_jsonl(path: pathlib.Path, strict_json):
    rows = []
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            rows.append(strict_json(line))
        except Exception as exc:  # noqa: BLE001
            raise ValueError(f"{path.name}:{number}: not valid JSON: {exc}") from None
    return rows


def run_retrieve(
    corpus: pathlib.Path,
    query: str,
    id_field: str,
    text_field: str,
    top: int,
    excerpt: int,
    include_zero: bool,
) -> tuple[int, dict]:
    engine = _load("retrieval")
    # Reused verbatim from the vendored engine: the same strict JSON (duplicate
    # keys and non-finite numbers rejected), the same field rules and the same
    # BM25 used for the engine's sparse arm. Reimplementing any of these would
    # make the bridge's numbers not the engine's numbers.
    strict_json, field, bm25_cls, tokenize, rank_scores = _need(
        engine, "_json", "_text", "BM25", "tokenize", "rank_scores"
    )

    if not corpus.is_file():
        return EXIT_REFUSED, {"status": "REFUSED", "why": f"no such corpus: {corpus}"}
    raw = corpus.read_bytes()
    try:
        rows = _read_jsonl(corpus, strict_json)
        ids = [field(row, id_field) for row in rows]
        texts = [field(row, text_field) for row in rows]
    except ValueError as exc:
        return EXIT_REFUSED, {"status": "REFUSED", "why": str(exc)}
    if len(ids) != len(set(ids)):
        return EXIT_REFUSED, {
            "status": "REFUSED",
            "why": f"duplicate {id_field} in corpus",
        }
    if not rows:
        return EXIT_SKIP, {
            "status": "SKIP",
            "why": "corpus contains no rows; an empty corpus retrieves nothing",
            "corpus": str(corpus),
            "corpus_sha256": hashlib.sha256(raw).hexdigest(),
            "n_docs": 0,
        }

    terms = tokenize(query)
    warnings: list[str] = []
    untokenizable = sum(1 for text in texts if not tokenize(text))
    if untokenizable:
        warnings.append(
            f"{untokenizable}/{len(texts)} documents yield no tokens under the "
            f"ASCII tokenizer; a non-Latin corpus will not retrieve"
        )
    if not terms:
        return EXIT_SKIP, {
            "status": "SKIP",
            "why": (
                "the vendored tokenizer is ASCII [a-z0-9]+ and this query "
                "reduces to no terms, so an empty ranking would be an artefact "
                "of the tokenizer rather than a statement about the corpus"
            ),
            "corpus": str(corpus),
            "corpus_sha256": hashlib.sha256(raw).hexdigest(),
            "n_docs": len(rows),
            "query": query,
            "query_terms": [],
            "warnings": warnings,
        }
    if untokenizable == len(texts):
        return EXIT_SKIP, {
            "status": "SKIP",
            "why": "no document yields any token under the ASCII tokenizer",
            "corpus": str(corpus),
            "corpus_sha256": hashlib.sha256(raw).hexdigest(),
            "n_docs": len(rows),
            "query_terms": terms,
            "warnings": warnings,
        }

    scores = bm25_cls(texts).scores(query)
    order = rank_scores(ids, scores)
    positive = [index for index in order if float(scores[index]) > 0.0]
    if not positive:
        return EXIT_SKIP, {
            "status": "SKIP",
            "why": (
                "no document contains a query term; a zero-score ranking is not "
                "a search result and must not be read as one"
            ),
            "corpus": str(corpus),
            "corpus_sha256": hashlib.sha256(raw).hexdigest(),
            "n_docs": len(rows),
            "query": query,
            "query_terms": terms,
            "warnings": warnings,
        }

    selected = order[:top] if include_zero else positive[:top]
    hits = []
    for rank, index in enumerate(selected, 1):
        text = texts[index]
        hits.append(
            {
                "rank": rank,
                "id": ids[index],
                "score": round(float(scores[index]), 12),
                "excerpt": text[:excerpt],
            }
        )

    return EXIT_OK, {
        "status": "PASS",
        "corpus": str(corpus),
        "corpus_bytes": len(raw),
        "corpus_sha256": hashlib.sha256(raw).hexdigest(),
        "n_docs": len(rows),
        "n_positive": len(positive),
        "query": query,
        "query_terms": terms,
        "tokenizer": "vendored ascii [a-z0-9]+",
        "id_field": id_field,
        "text_field": text_field,
        "hits": hits,
        "warnings": warnings,
        "note": (
            "a ranking is a reading list, not evidence; this surface is not a "
            "verification channel and contributes to no claim verdict"
        ),
    }


# --------------------------------------------------------------------- boundary
def _symlink_in_chain(path: pathlib.Path, stop: pathlib.Path) -> pathlib.Path | None:
    """Return the first symlinked member of path's chain up to (and including) stop."""
    for part in (path, *path.parents):
        info = part.lstat()
        if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & 0x400:
            return part
        if part == stop:
            break
    return None


def run_boundary_mathatlas() -> tuple[int, dict]:
    manifest = _load("manifest")
    (check,) = _need(manifest, "check")
    try:
        result = check(staged=False)
    except Exception as exc:  # noqa: BLE001 -- the vendor's own refusal text
        return EXIT_FAIL, {
            "status": "FAIL",
            "scope": "mathatlas",
            "policy": "mathatlas.source_share_manifest.v1",
            "why": str(exc),
            "note": "content is suppressed by the vendor's own checker",
        }
    return EXIT_OK, {
        "status": "PASS",
        "scope": "mathatlas",
        "policy": "mathatlas.source_share_manifest.v1",
        "manifest": str(VENDOR / "share_manifest.json"),
        "vendor_result": result,
    }


def run_boundary_run(root: pathlib.Path) -> tuple[int, dict]:
    """Audit an ARL run tree under ARL's own stated policy.

    The primitives are the vendor's, so that the two boundaries cannot drift:
    the same credential patterns, the same denied path vocabulary, the same
    symlink-chain rule, the same 2 MB cap and the same content-root digest. The
    extension allowlist and the size of the intent differ, and are named here
    rather than presented as the vendor's.
    """
    if not root.is_dir():
        return EXIT_REFUSED, {"status": "REFUSED", "why": f"no such run directory: {root}"}
    # Resolved before walking: `_symlink_in_chain` stops when it reaches the root
    # it was given, so an unresolved root (say /tmp/x against a child that
    # resolves to /private/tmp/x) would never match and the walk would run to /
    # and report the platform's own /tmp symlink as a violation of the run tree.
    root = root.resolve()
    if not (root / "run.json").is_file():
        return EXIT_REFUSED, {
            "status": "REFUSED",
            "why": f"{root} is not a run directory (no run.json)",
        }

    manifest = _load("manifest")
    secret_patterns, denied_parts = _need(manifest, "SECRET_PATTERNS", "DENIED_PARTS")

    files, denied, hashes, total = [], [], {}, 0
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(root)
        reason = None
        if set(rel.parts) & set(denied_parts):
            reason = "path vocabulary is on the denied list"
        elif path.suffix not in RUN_EXTENSIONS:
            reason = f"extension {path.suffix or '(none)'} is outside the run policy"
        else:
            linked = _symlink_in_chain(path, root)
            if linked is not None:
                reason = f"symlink in path chain: {linked}"
        if reason is None:
            raw = path.read_bytes()
            if len(raw) > RUN_MAX_BYTES:
                reason = f"larger than the {RUN_MAX_BYTES} byte cap"
            else:
                text = raw.decode("utf-8", "replace")
                if any(pattern.search(text) for pattern in secret_patterns):
                    reason = "possible credential (content suppressed)"
        if reason is not None:
            denied.append({"path": str(rel), "why": reason})
            continue
        digest = hashlib.sha256(raw).hexdigest()
        hashes[str(rel)] = digest
        total += len(raw)
        files.append({"path": str(rel), "bytes": len(raw), "sha256": digest})

    content_root = hashlib.sha256(
        json.dumps(hashes, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()
    return (EXIT_OK if not denied else EXIT_FAIL), {
        "status": "PASS" if not denied else "FAIL",
        "scope": "run",
        "policy": "arl_run_boundary_v1",
        "run": str(root),
        "permitted": files,
        "denied": denied,
        "n_permitted": len(files),
        "n_denied": len(denied),
        "bytes_permitted": total,
        "content_root_sha256": content_root,
        "reused_from_mathatlas": [
            "credential patterns",
            "denied path vocabulary",
            "symlink/reparse chain rule",
            "2 MB per-file cap",
            "content-root digest construction",
        ],
        "note": (
            "this is ARL's policy for ARL artifacts, not MathAtlas's whitelist; "
            "an empty denied list is not a guarantee of safety, only the absence "
            "of the specific patterns checked"
        ),
    }


# --------------------------------------------------------------------- selftest
def _tmpdir_for_vendor() -> tuple[str | None, str | None]:
    """A TMPDIR the vendored packet guard accepts, plus why one was needed.

    The vendor refuses any output root with a symlinked ancestor. On macOS both
    /tmp and /var are symlinks and tempfile.gettempdir() returns a path under
    /var, so the stock temp dir is rejected and six tests error out. Resolving
    the path first satisfies the guard without weakening it.
    """
    current = tempfile.gettempdir()
    resolved_path = pathlib.Path(os.path.realpath(current))
    if _symlink_in_chain(resolved_path, pathlib.Path(resolved_path.anchor)) is not None:
        return None, f"{resolved_path} still has a symlinked ancestor"
    resolved = str(resolved_path)
    os.makedirs(resolved, exist_ok=True)
    if resolved != current:
        return resolved, f"{current} -> {resolved} (symlinked ancestor on this platform)"
    return None, None


def run_selftest(timeout: int = 600) -> tuple[int, dict]:
    manifest = _load("manifest")
    (check,) = _need(manifest, "check")
    report: dict = {"surface": "selftest", "vendor_root": str(VENDOR)}
    try:
        report["manifest"] = check(staged=False)
    except Exception as exc:  # noqa: BLE001
        report["manifest"] = {"status": "FAIL", "why": str(exc)}

    runner = VENDOR / "tools" / "run_share_tests.py"
    if not runner.is_file():
        return EXIT_REFUSED, {**report, "status": "REFUSED",
                              "why": f"vendored test runner is missing: {runner}"}

    env = dict(os.environ)
    tmpdir, why = _tmpdir_for_vendor()
    if tmpdir:
        env["TMPDIR"] = tmpdir
    report["tmpdir"] = {"used": tmpdir, "why": why}
    if tmpdir is None and why is not None:
        return EXIT_REFUSED, {**report, "status": "REFUSED",
                              "why": f"no usable TMPDIR for the vendor guard: {why}"}

    try:
        proc = subprocess.run(
            [sys.executable, "-I", "-B", str(runner)],
            cwd=str(VENDOR), env=env, capture_output=True, text=True, timeout=timeout,
        )
    except subprocess.TimeoutExpired:
        return EXIT_FAIL, {**report, "status": "FAIL",
                           "why": f"synthetic suite did not finish within {timeout}s"}

    # unittest writes its per-module summary to stderr, so the count has to be
    # read off the combined stream: scanning stdout alone reported `ran=0` for a
    # suite that had in fact executed every module.
    combined = (proc.stdout or "") + (proc.stderr or "")
    tail = combined[-1500:]
    passed = "SHARED_SYNTHETIC_TESTS_PASS" in (proc.stdout or "")
    ran = sum(int(n) for n in re.findall(r"^Ran (\d+) tests?", combined, re.M))
    report["tests"] = {
        "modules": len(json.loads((VENDOR / "share_manifest.json").read_bytes())["test_modules"]),
        "ran": ran,
        "passed": passed,
        "exit": proc.returncode,
        "output_tail": tail,
    }
    ok = passed and proc.returncode == 0 and report["manifest"].get("status") == "PASS"
    report["status"] = "PASS" if ok else "FAIL"
    return (EXIT_OK if ok else EXIT_FAIL), report


# --------------------------------------------------------------------------- CLI
def _emit(a, code: int, report: dict) -> int:
    if getattr(a, "json", False):
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        _pretty(report)
    return code


def _pretty(report: dict) -> None:
    status = report.get("status", "?")
    print(f"mathatlas {report.get('scope') or report.get('surface') or ''} {status}".rstrip())
    for key in ("why", "vendor_runtime_guard", "note"):
        if report.get(key):
            print(f"  {key}: {report[key]}")
    if "profiles" in report:
        for row in report["profiles"]:
            print(f"  {row['verdict']:4s} {row['institution']:<20s} {row['bytes']:>6d}B "
                  f"{row['sha256'][:16]}  {row.get('why', '')}".rstrip())
        print(f"  authoritative: {report['authoritative']}")
    if "vendor_result" in report:
        v = report["vendor_result"]
        print(f"  files={v.get('n_files')} bytes={v.get('bytes')} "
              f"content_root={str(v.get('content_root_sha256'))[:16]}")
    if "n_permitted" in report:
        print(f"  permitted={report['n_permitted']} denied={report['n_denied']} "
              f"bytes={report['bytes_permitted']} "
              f"content_root={report['content_root_sha256'][:16]}")
        for row in report["denied"][:20]:
            print(f"  DENIED {row['path']}: {row['why']}")
        if len(report["denied"]) > 20:
            print(f"  ... {len(report['denied']) - 20} more denied")
    if "hits" in report:
        print(f"  corpus {report['corpus_sha256'][:16]} docs={report['n_docs']} "
              f"matched={report['n_positive']} terms={report['query_terms']}")
        for row in report["hits"]:
            print(f"  {row['rank']:>3d}. {row['id']}  {row['score']:.6f}  "
                  f"{row['excerpt'][:70]!r}")
    for warning in report.get("warnings") or []:
        print(f"  warning: {warning}")
    if "tests" in report:
        t = report["tests"]
        print(f"  modules={t['modules']} ran={t['ran']} passed={t['passed']} exit={t['exit']}")
        if not t["passed"]:
            print(t["output_tail"])
    if "tmpdir" in report and report["tmpdir"].get("why"):
        print(f"  tmpdir: {report['tmpdir']['why']}")


def _cmd_profile(a) -> int:
    return _emit(a, *run_profile(a.name))


def _cmd_retrieve(a) -> int:
    return _emit(a, *run_retrieve(pathlib.Path(a.corpus).expanduser(), a.query,
                                  a.id_field, a.text_field, a.top, a.excerpt,
                                  a.include_zero_scores))


def _cmd_boundary(a) -> int:
    if a.scope == "mathatlas":
        return _emit(a, *run_boundary_mathatlas())
    if not a.run:
        return _emit(a, EXIT_REFUSED,
                     {"status": "REFUSED", "why": "--scope run requires --run DIR"})
    return _emit(a, *run_boundary_run(pathlib.Path(a.run).expanduser()))


def _cmd_selftest(a) -> int:
    return _emit(a, *run_selftest(timeout=a.timeout))


def add_parser(sub) -> argparse.ArgumentParser:
    """Attach the `ar mathatlas` surface to a top-level subparsers action."""
    p = sub.add_parser(
        "mathatlas",
        help="offline MathAtlas bridge (profile / retrieve / boundary / selftest)",
        description=(
            "Read-only, offline access to the vendored MathAtlas core. Nothing "
            "here is a verification channel and nothing here writes to a run."
        ),
    )
    nested = p.add_subparsers(dest="mathatlas_cmd", required=True)

    q = nested.add_parser("profile", help="validate declarative institution profiles")
    q.add_argument("--name", action="append", default=None,
                   help="institution directory name; repeatable (default: all)")
    q.add_argument("--json", action="store_true")
    q.set_defaults(fn=_cmd_profile)

    q = nested.add_parser("retrieve", help="offline lexical retrieval over a JSONL corpus")
    q.add_argument("--corpus", required=True, help="JSONL file, one document per line")
    q.add_argument("--query", required=True)
    q.add_argument("--id-field", default="id")
    q.add_argument("--text-field", default="text")
    q.add_argument("--top", type=int, default=10)
    q.add_argument("--excerpt", type=int, default=200)
    q.add_argument("--include-zero-scores", action="store_true",
                   help="also return documents that matched no query term")
    q.add_argument("--json", action="store_true")
    q.set_defaults(fn=_cmd_retrieve)

    q = nested.add_parser("boundary", help="share-boundary audit")
    q.add_argument("--scope", choices=["mathatlas", "run"], default="mathatlas")
    q.add_argument("--run", default=None, help="run directory (required with --scope run)")
    q.add_argument("--json", action="store_true")
    q.set_defaults(fn=_cmd_boundary)

    q = nested.add_parser("selftest", help="vendored manifest check + synthetic suite")
    q.add_argument("--timeout", type=int, default=600)
    q.add_argument("--json", action="store_true")
    q.set_defaults(fn=_cmd_selftest)
    return p


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="ar mathatlas", description=__doc__.splitlines()[0])
    add_parser(parser.add_subparsers(dest="cmd", required=True))
    args = parser.parse_args(argv)
    if getattr(args, "scope", None) == "run" and not args.run:
        parser.error("--scope run requires --run DIR")
    return args.fn(args)


if __name__ == "__main__":
    raise SystemExit(main())
