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
        self._call("initialize", {
            "protocolVersion": "2024-11-05",
            "capabilities": {},
            "clientInfo": {"name": "arl-lean-query", "version": "1"},
        })
        self._notify("notifications/initialized", {})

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
        rep = self._call("tools/call", {"name": name, "arguments": args})
        if "error" in rep:
            return f"[error] {rep['error']}"
        out = []
        for item in rep.get("result", {}).get("content", []):
            if item.get("type") == "text":
                out.append(item["text"])
        return "\n".join(out) or "(no content)"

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
            if cmd == "goal":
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


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--timeout", type=float, default=600.0)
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

    ns = ap.parse_args()
    t0 = time.time()
    srv = Server(timeout=ns.timeout)
    try:
        if ns.cmd == "session":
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
    sys.exit(main())