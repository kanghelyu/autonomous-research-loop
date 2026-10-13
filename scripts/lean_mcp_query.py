#!/usr/bin/env python3
"""Ask the Lean LSP server a question from a shell.

Why this exists: a batch `lake env lean file.lean` costs the whole Mathlib import
(the first measurement on this machine: **5.7 s wall, 6.6 GB peak**), so a proof
loop that compiles after every edit spends its life re-importing the library. The
Lean LSP server pays that cost **once** and then answers per-position questions
(goal state, diagnostics, tactic suggestions) in milliseconds.

This is the headless twin of the `lean-lsp` MCP server the agents use in the IDE:
it speaks the same JSON-RPC over stdio to the same executable, so a run that has no
MCP client still gets the fast feedback tier.

    lean_mcp_query.py goal        FILE LINE [COLUMN]      # ⊢ goal at that position
    lean_mcp_query.py diagnostics FILE [--start N --end M]
    lean_mcp_query.py attempt     FILE LINE SNIPPET [SNIPPET ...]
    lean_mcp_query.py run         CODE                    # or: run @file.lean

The server is `~/.local/bin/lean-lsp-mcp` (installed with
`uv tool install --python 3.12 lean-lsp-mcp`); override with `LEAN_MCP_BIN`.
The project defaults to `$LEAN_PROJECT_PATH`, else `$AR_MATHLIB`, else `$HOME/lean-mathlib4`.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import threading
import time
import hashlib
from pathlib import Path

from lean_retrieval import CandidateCache, cacheable, source_pin, source_search

BIN = os.environ.get("LEAN_MCP_BIN", os.path.expanduser("~/.local/bin/lean-lsp-mcp"))
PROJECT = (os.environ.get("LEAN_PROJECT_PATH") or os.environ.get("AR_MATHLIB")
           or os.path.expanduser("~/lean-mathlib4"))


class Server:
    """A lean-lsp-mcp process, spoken to directly."""

    def __init__(self, timeout: float = 600.0):
        self.timeout = timeout
        self.p = subprocess.Popen(
            [BIN, "--lean-project-path", PROJECT],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
            text=True, bufsize=1)
        self.lock = threading.Lock()
        self._id = 0
        self._reply: dict[int, dict] = {}
        self._reader = threading.Thread(target=self._read, daemon=True)
        self._reader.start()
        try:
            reply = self._call("initialize", {
                "protocolVersion": "2024-11-05",
                "capabilities": {},
                "clientInfo": {"name": "arl-lean-query", "version": "1"},
            })
            if 'error' in reply:
                raise RuntimeError(str(reply['error']))
            self._notify("notifications/initialized", {})
        except Exception:
            self.close()
            raise

    def _read(self) -> None:
        for line in self.p.stdout:                      # type: ignore[union-attr]
            try:
                msg = json.loads(line)
            except ValueError:
                continue
            if isinstance(msg.get("id"), int):
                self._reply[msg["id"]] = msg

    def _send(self, payload: dict) -> None:
        assert self.p.stdin is not None
        self.p.stdin.write(json.dumps(payload) + "\n")
        self.p.stdin.flush()

    def _notify(self, method: str, params: dict) -> None:
        self._send({"jsonrpc": "2.0", "method": method, "params": params})

    def _call(self, method: str, params: dict) -> dict:
        with self.lock:
            self._id += 1
            rid = self._id
        self._send({"jsonrpc": "2.0", "id": rid, "method": method, "params": params})
        deadline = time.time() + self.timeout
        while time.time() < deadline:
            if rid in self._reply:
                return self._reply.pop(rid)
            time.sleep(0.02)
        raise TimeoutError(f"{method} did not answer within {self.timeout:g}s")

    def tool(self, name: str, args: dict) -> str:
        rep = self.tool_result(name, args)
        if rep.get("isError") or "error" in rep:
            raise RuntimeError(json.dumps(rep, ensure_ascii=False))
        out = []
        for item in rep.get("content", []):
            if item.get("type") == "text":
                out.append(item["text"])
        return "\n".join(out) or "(no content)"

    def tool_result(self, name: str, args: dict) -> dict:
        rep = self._call("tools/call", {"name": name, "arguments": args})
        if "error" in rep:
            return {"isError": True, "error": rep["error"]}
        return rep.get("result", {})

    def tools(self) -> list[dict]:
        rep = self._call("tools/list", {})
        if "error" in rep:
            raise RuntimeError(str(rep["error"]))
        return rep.get("result", {}).get("tools", [])

    def close(self) -> None:
        try:
            self.p.terminate()
            self.p.wait(timeout=10)
        except Exception:                                # noqa: BLE001
            self.p.kill()


def _session(srv: Server, default_file: str | None, t0: float) -> int:
    """Read `goal LINE [COL] [FILE]`, `attempt LINE SNIPPET...`, `diagnostics [FILE]`
    from stdin, one per line, and answer each. The server stays warm between queries,
    which is the whole point: the first query pays the Mathlib load, the rest are cheap.
    """
    for raw in sys.stdin:
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split()
        cmd, rest = parts[0], parts[1:]
        if cmd == "quit":
            break
        started = time.time()
        try:
            if cmd == "retrieve":
                request = json.loads(line[len("retrieve"):].strip())
                # JSON preserves type patterns and multiword queries exactly.
                out = json.dumps(retrieve(request['kind'], request['query'],
                                         request.get('limit', 10),
                                         request.get('source_roots', []),
                                         os.environ.get('AR_LEAN_CACHE_DIR'),
                                         srv=srv), ensure_ascii=False)
            elif cmd == "goal":
                ln = int(rest[0])
                col = int(rest[1]) if len(rest) > 1 and rest[1].isdigit() else 1
                f = rest[2] if len(rest) > 2 else default_file
                out = srv.tool("lean_goal", {"file_path": os.path.abspath(f),
                                             "line": ln, "column": col})
            elif cmd == "attempt":
                ln = int(rest[0])
                snippets = [p for p in rest[1:] if not p.startswith("@")]
                for p in rest[1:]:
                    if p.startswith("@"):
                        snippets += [s.strip() for s in
                                     open(p[1:], encoding="utf-8").read().splitlines() if s.strip()]
                f = default_file
                out = srv.tool("lean_multi_attempt",
                               {"file_path": os.path.abspath(f), "line": ln,
                                "snippets": snippets})
            elif cmd == "diagnostics":
                f = rest[0] if rest else default_file
                out = srv.tool("lean_diagnostic_messages",
                               {"file_path": os.path.abspath(f)})
            else:
                out = f"[error] unknown query {cmd!r}"
        except Exception as e:                           # noqa: BLE001
            out = f"[error] {type(e).__name__}: {e}"
        print(f"=== {line}   ({time.time() - started:.1f}s)")
        print(out)
        sys.stdout.flush()
    print(f"[lean-lsp] session over, {time.time() - t0:.1f}s total", file=sys.stderr)
    return 0


SEARCH_TOOLS = {'local': 'lean_local_search', 'loogle': 'lean_loogle',
                'semantic': 'lean_leansearch'}


def retrieve(kind: str, query: str, limit: int = 10, source_roots: list[str] | None = None,
             cache_dir: str | None = None, ttl: float = 3600,
             srv: Server | None = None, timeout: float = 60) -> dict:
    if kind not in {*SEARCH_TOOLS, 'source'} or not query.strip() or limit < 1:
        raise ValueError('valid retrieval kind, nonempty query and positive limit required')
    if kind != 'source' and source_roots:
        raise ValueError('--source-root applies to source lookup only')
    roots = source_roots or [PROJECT]
    tool = SEARCH_TOOLS.get(kind, 'source_search')
    args = {'query': query, 'limit' if kind in {'local', 'source'} else 'num_results': limit}
    if kind == 'source':
        args['source_roots'] = roots
    if kind == 'local':
        args['project_root'] = str(Path(PROJECT).expanduser().resolve())
    executable = Path(BIN).expanduser().resolve()
    backend = {'binary': str(executable),
               'binary_sha256': hashlib.sha256(executable.read_bytes()).hexdigest()
               if executable.exists() else None,
               'settings': {k: os.environ.get(k) for k in
                            ('LEAN_LOOGLE_LOCAL', 'LOOGLE_URL', 'LEAN_STATE_SEARCH_URL')}}
    # uv's executable wrapper can stay identical across package upgrades.
    package_root = executable.parent.parent / 'lib'
    backend['implementation'] = {
        str(p.relative_to(package_root)): hashlib.sha256(p.read_bytes()).hexdigest()
        for pattern in ('python*/site-packages/lean_lsp_mcp/tools/search.py',
                        'python*/site-packages/lean_lsp_mcp/search_utils.py',
                        'python*/site-packages/lean_lsp_mcp-*.dist-info/METADATA')
        for p in package_root.glob(pattern)
    }
    # Source candidates may depend on Mathlib imports; pin that tree as well.
    pin_roots = list(dict.fromkeys([PROJECT, *roots]))
    pin = source_pin(pin_roots, backend)
    started = time.monotonic()
    cache = CandidateCache(cache_dir, ttl) if cache_dir else None
    own_server = False
    try:
        key = CandidateCache.key(tool, args, pin)
        result = cache.get(key) if cache else None
        hit = result is not None
        if result is None:
            if kind == 'source':
                result = source_search(query, roots, limit)
            else:
                if srv is None:
                    srv = Server(timeout=timeout)
                    own_server = True
                available = {t['name'] for t in srv.tools()}
                if tool not in available:
                    raise RuntimeError(f'{tool} is not exposed by this server; use source fallback')
                result = srv.tool_result(tool, args)
            if result.get('isError') or 'error' in result:
                if cache:
                    cache.event(tool, False, time.monotonic() - started, True)
                raise RuntimeError(json.dumps(result, ensure_ascii=False))
            stable = source_pin(pin_roots, backend) == pin
            if cache and stable and cacheable(result):
                cache.put(key, result)
        if cache:
            cache.event(tool, hit, time.monotonic() - started, False)
        return {'tool': tool, 'arguments': args, 'pin': pin, 'cache_hit': hit,
                'elapsed_seconds': round(time.monotonic() - started, 4),
                'evidence': 'candidate-only; confirm signature and applicability in current Lean',
                'result': result}
    finally:
        if own_server and srv:
            srv.close()
        if cache:
            cache.close()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--timeout", type=float, default=60.0)
    ap.add_argument('--cache-dir', default=os.environ.get('AR_LEAN_CACHE_DIR'),
                    help='explicit shared candidate-cache directory; no cache by default')
    ap.add_argument('--cache-ttl', type=float, default=3600)
    sub = ap.add_subparsers(dest="cmd", required=True)

    g = sub.add_parser("goal", help="goal state at a position")
    g.add_argument("file")
    g.add_argument("line", type=int)
    g.add_argument("column", type=int, nargs="?", default=1)

    d = sub.add_parser("diagnostics", help="errors and warnings of a file")
    d.add_argument("file")
    d.add_argument("--start", type=int)
    d.add_argument("--end", type=int)

    a = sub.add_parser("attempt", help="try several tactics at a position")
    a.add_argument("file")
    a.add_argument("line", type=int)
    a.add_argument("snippets", nargs="+")

    r = sub.add_parser("run", help="run a self-contained Lean snippet")
    r.add_argument("code")

    s = sub.add_parser("session", help="keep one warm server and read queries from stdin")
    s.add_argument("file", nargs="?",
                   help="default file for the session (overridable per query)")

    sub.add_parser('tools', help='discover actual tool names and input schemas (no Lean compile)')
    for name in ['local', 'loogle', 'semantic', 'source']:
        p = sub.add_parser(name, help='retrieve candidates; never certifies a proof')
        p.add_argument('query')
        p.add_argument('--limit', type=int, default=10)
        p.add_argument('--source-root', action='append', default=[])
    h = sub.add_parser('hover', help='confirm signature at an owned Lean file position')
    h.add_argument('file')
    h.add_argument('line', type=int)
    h.add_argument('column', type=int, nargs='?', default=1)
    dec = sub.add_parser('declaration', help='locate a symbol referenced in an owned Lean file')
    dec.add_argument('file')
    dec.add_argument('symbol')

    ns = ap.parse_args()
    if not 0 < ns.timeout <= 300:
        ap.error('--timeout must be in (0, 300] seconds')
    if ns.cache_ttl <= 0:
        ap.error('--cache-ttl must be positive')
    t0 = time.time()
    if ns.cmd in {*SEARCH_TOOLS, 'source'}:
        print(json.dumps(retrieve(ns.cmd, ns.query, ns.limit, ns.source_root,
                                 ns.cache_dir, ns.cache_ttl, timeout=ns.timeout),
                         ensure_ascii=False, indent=2))
        return 0
    srv = Server(timeout=ns.timeout)
    try:
        if ns.cmd == 'tools':
            print(json.dumps(srv.tools(), ensure_ascii=False, indent=2))
            return 0
        if ns.cmd == 'hover':
            print(srv.tool('lean_hover_info', {'file_path': os.path.abspath(ns.file),
                                             'line': ns.line, 'column': ns.column}))
            return 0
        if ns.cmd == 'declaration':
            print(srv.tool('lean_declaration_file', {'file_path': os.path.abspath(ns.file),
                                                   'symbol': ns.symbol}))
            return 0
        if ns.cmd == "session":
            if ns.cache_dir:
                os.environ['AR_LEAN_CACHE_DIR'] = ns.cache_dir
            return _session(srv, ns.file, t0)
        if ns.cmd == "goal":
            print(srv.tool("lean_goal", {"file_path": os.path.abspath(ns.file),
                                         "line": ns.line, "column": ns.column}))
        elif ns.cmd == "diagnostics":
            args = {"file_path": os.path.abspath(ns.file)}
            if ns.start:
                args["start_line"] = ns.start
            if ns.end:
                args["end_line"] = ns.end
            print(srv.tool("lean_diagnostic_messages", args))
        elif ns.cmd == "attempt":
            print(srv.tool("lean_multi_attempt", {"file_path": os.path.abspath(ns.file),
                                                  "line": ns.line,
                                                  "snippets": ns.snippets}))
        else:
            code = ns.code
            if code.startswith("@"):
                code = open(code[1:], encoding="utf-8").read()
            print(srv.tool("lean_run_code", {"code": code}))
    finally:
        srv.close()
    print(f"\n[lean-lsp] {ns.cmd} in {time.time() - t0:.1f}s (project {PROJECT})",
          file=sys.stderr)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (RuntimeError, TimeoutError, ValueError, OSError) as exc:
        print(f'[lean-lsp] ERROR: {exc}', file=sys.stderr)
        sys.exit(1)
