#!/usr/bin/env python3
"""audit_corpus.py -- a read-only audit of an autonomous-research-loop run corpus.

It measures six things that no ARL gate can see about itself, because every ARL gate is
local to a claim or to a run:

  1. terminal-state census (by RECORD.md and by the ledger's close events)
  2. the silent-degrade signature: a run whose own reason cites SKIP while it claims SOLVED,
     and a claim whose scope is `kernel` while its lean_kernel channel is not PASS
  3. close events whose `reason` is empty -- the ledger records *that* a run closed, not why
  4. retrospective completeness (retro/*.md still carrying the template)
  5. runs that record no deliverable at all
  6. prose whose strength exceeds its measured scope: a claim measured `finite` that uses
     theorem-level wording in the two free-text fields that are OUTSIDE the criteria freeze
     (`comment`, `gaps`) while declaring no `lean` block. The freeze projection is
     kind/script/artifact/statement/latex/columns/params/sympy/limits/counterexample_search/lean;
     rewriting `comment` does not move a single hashed byte.

Nothing here writes to disk. Every number is printed with the path or command that produced it.

Usage:
    python3 audit_corpus.py --ws "$ARL_WORKSPACE"                     # workspace-level checks
    python3 audit_corpus.py --ws "$WS" --engine-root <dir>            # + per-claim checks
    python3 audit_corpus.py --ws "$WS" --engine-root <d1> -e <d2> --strict

Exit code: 0 normally, 1 with --strict when a P0 finding exists.
"""

from __future__ import annotations

import argparse
import collections
import glob
import json
import os
import re
import sys

TEMPLATE_MARKERS = (
    "One or two sentences. Then the question that matters",
    "[TODO",
    "<One or two sentences.",
)

THEOREM_WORDS = re.compile(
    r"\b(THEOREM|proved|proves|is proved|for every n|for all n|for every \$n\$)\b",
    re.IGNORECASE,
)


def eprint(*a):
    print(*a, file=sys.stderr)


class Report:
    def __init__(self) -> None:
        self.p0: list[str] = []
        self.p1: list[str] = []
        self.p2: list[str] = []

    def p0f(self, msg: str) -> None:
        self.p0.append(msg)

    def p1f(self, msg: str) -> None:
        self.p1.append(msg)

    def p2f(self, msg: str) -> None:
        self.p2.append(msg)


def read_jsonl(path: str):
    rows = []
    if not os.path.exists(path):
        return rows
    with open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    return rows


def read_text(path: str) -> str:
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            return fh.read()
    except OSError:
        return ""


# ---------------------------------------------------------------- 1. registry


def audit_registry(ws: str, rep: Report) -> dict:
    reg = os.path.join(ws, "runs", "registry.jsonl")
    rows = read_jsonl(reg)
    out: dict = {"path": reg, "events": len(rows)}

    by_event = collections.Counter(r.get("event") for r in rows)
    out["by_event"] = dict(by_event)

    closes = [r for r in rows if r.get("event") == "close"]
    ids = {r.get("id") for r in closes}
    out["closed_runs"] = len(ids)

    # terminal state per unique run id: the last close event for that id wins
    terminal_of: dict[str, str] = {}
    for r in closes:
        terminal_of[r.get("id")] = (r.get("terminal") or "").strip()
    census = collections.Counter(terminal_of.values())
    out["terminal_census"] = dict(census)

    empty = [r.get("id") for r in closes if not (r.get("reason") or "").strip()]
    dash = [r.get("id") for r in closes if (r.get("terminal") or "").strip() in ("-", "", None)]
    out["close_without_reason"] = len(empty)
    out["close_without_terminal"] = len(dash)
    if empty:
        rep.p1f(
            f"{len(empty)} of {len(closes)} close events carry no `reason` "
            f"(e.g. {', '.join(empty[:3])}) -- the ledger records that a run closed, not why"
        )
    if dash:
        rep.p2f(f"{len(dash)} close events carry no terminal state (e.g. {', '.join(map(str, dash[:3]))})")

    outputs = collections.Counter(r.get("id") for r in rows if r.get("event") == "output")
    no_output = sorted(i for i in ids if not outputs.get(i))
    out["closed_runs_with_no_output"] = len(no_output)
    if no_output:
        rep.p2f(
            f"{len(no_output)} closed runs record no output event at all "
            f"(e.g. {', '.join(no_output[:3])})"
        )
    return out


# ------------------------------------------------------------- 2. run records


def audit_records(ws: str, rep: Report) -> dict:
    recs = sorted(glob.glob(os.path.join(ws, "runs", "*", "RECORD.md")))
    out: dict = {"count": len(recs)}
    stated = collections.Counter()
    skip_on_solved: list[str] = []
    kernel_on_record: list[str] = []
    for path in recs:
        t = read_text(path)
        rid = os.path.basename(os.path.dirname(path))
        m = re.search(r"terminal state[^\w]{0,12}([A-Z]{4,9})", t, re.IGNORECASE)
        state = m.group(1).upper() if m else "UNKNOWN"
        stated[state] += 1
        mr = re.search(r"terminal reason:\s*(.{0,600})", t, re.DOTALL)
        reason = (mr.group(1) if mr else "").replace("\n", " ")
        if state == "SOLVED" and re.search(r"\bSKIP\b", reason):
            skip_on_solved.append(rid)
        if re.search(r"lean_kernel|lean_statement_fidelity|lean_obligations", reason + t[:4000]):
            kernel_on_record.append(rid)
    out["stated_terminal"] = dict(stated)
    out["solved_with_skip_in_reason"] = skip_on_solved
    out["records_naming_a_lean_channel"] = len(kernel_on_record)
    if skip_on_solved:
        rep.p0f(
            f"{len(skip_on_solved)} run(s) state SOLVED while their own terminal reason cites SKIP "
            f"(e.g. {', '.join(skip_on_solved[:3])}) -- SKIP is never a pass"
        )
    if out["count"] and len(kernel_on_record) < out["count"]:
        rep.p1f(
            f"only {len(kernel_on_record)} of {out['count']} RECORD.md files name any Lean channel "
            f"anywhere in the record -- the kernel evidence is not where a reader looks for it, so a "
            f"'machine-checked' result cannot be told from a symbolic one by reading the record"
        )
    return out


# ----------------------------------------------------------- 3. retrospection


def audit_retro(ws: str, rep: Report) -> dict:
    files = sorted(glob.glob(os.path.join(ws, "retro", "*.md")))
    files = [f for f in files if os.path.basename(f) != "README.md"]
    unfilled = []
    for path in files:
        t = read_text(path)
        if any(m in t for m in TEMPLATE_MARKERS):
            unfilled.append(path)
        elif len(t.strip()) < 400:
            unfilled.append(path)
    out = {
        "count": len(files),
        "unfilled": len(unfilled),
        "examples": [os.path.basename(p) for p in unfilled[:5]],
    }
    if files:
        frac = 100.0 * len(unfilled) / len(files)
        out["unfilled_pct"] = round(frac, 1)
        if frac >= 20:
            rep.p1f(
                f"{len(unfilled)} of {len(files)} retrospectives ({frac:.0f}%) are still unfilled "
                f"templates -- the workflow's learning claim rests on this layer "
                f"(e.g. {', '.join(out['examples'][:3])})"
            )
    return out


# ------------------------------------------------- 4. per-claim prose vs scope


LEAN_BLOCK_KEYS = ("lean", "lean_file", "file", "theorem")


def audit_claims(engine_roots, rep: Report, max_examples: int = 5) -> dict:
    claim_files: list[str] = []
    for root in engine_roots:
        claim_files += sorted(glob.glob(os.path.join(root, "*", "claims.jsonl")))
        claim_files += sorted(glob.glob(os.path.join(root, "claims.jsonl")))

    scope_of = collections.Counter()
    status_of = collections.Counter()
    kernel_scope_not_pass: list[str] = []
    prose_over_scope: list[str] = []
    claims_seen = 0

    for path in claim_files:
        rid = os.path.basename(os.path.dirname(path))
        for c in read_jsonl(path):
            claims_seen += 1
            scope = (c.get("scope") or "").strip()
            status = (c.get("status") or "").strip()
            scope_of[scope] += 1
            status_of[status] += 1
            cid = f"{rid}/{c.get('id')}"

            chans = c.get("channels") or {}
            kernel = chans.get("lean_kernel") or {}
            kstatus = (kernel.get("status") if isinstance(kernel, dict) else None) or ""
            if scope == "kernel" and status == "verified" and kstatus.upper() != "PASS":
                kernel_scope_not_pass.append(f"{cid}(lean_kernel={kstatus or 'absent'})")

            if status != "verified":
                continue
            has_lean = any(c.get(k) for k in LEAN_BLOCK_KEYS)
            prose = " ".join(str(c.get(k) or "") for k in ("comment", "statement"))
            if scope == "finite" and not has_lean and THEOREM_WORDS.search(prose):
                m = THEOREM_WORDS.search(prose)
                prose_over_scope.append(f"{cid}(word='{m.group(0).strip()}')")

    out = {
        "claim_files": len(claim_files),
        "claims": claims_seen,
        "scope_distribution": dict(scope_of),
        "status_distribution": dict(status_of),
        "kernel_scope_without_a_passing_kernel_channel": len(kernel_scope_not_pass),
        "verified_finite_claims_using_theorem_wording": len(prose_over_scope),
        "prose_examples": prose_over_scope[:max_examples],
        "kernel_examples": kernel_scope_not_pass[:max_examples],
    }
    if kernel_scope_not_pass:
        rep.p0f(
            f"{len(kernel_scope_not_pass)} claim(s) are registered at scope=kernel and status=verified "
            f"while their lean_kernel channel is not PASS (e.g. {', '.join(kernel_scope_not_pass[:3])}) "
            f"-- this is the silent-degrade signature; the criterion's level is unreachable"
        )
    if prose_over_scope:
        rep.p1f(
            f"{len(prose_over_scope)} verified claim(s) measured `finite` use theorem-level wording in "
            f"`comment`/`statement` with no `lean` block (e.g. {', '.join(prose_over_scope[:3])}) -- "
            f"those fields are outside the criteria freeze, so the prose can be false while the ledger "
            f"stays green"
        )
    return out


# ------------------------------------------------------------------- 5. main


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--ws", default=os.environ.get("ARL_WORKSPACE") or os.path.expanduser("~/ARL"),
                    help="the ARL workspace (default: $ARL_WORKSPACE or ~/ARL)")
    ap.add_argument("--engine-root", "-e", action="append", default=[],
                    help="a directory holding ar-run-*/claims.jsonl (repeatable)")
    ap.add_argument("--strict", action="store_true",
                    help="exit 1 when a P0 finding exists")
    ap.add_argument("--json", action="store_true", help="emit the report as JSON only")
    args = ap.parse_args()

    ws = os.path.abspath(os.path.expanduser(args.ws))
    rep = Report()
    report: dict = {"ws": ws}

    if not os.path.isdir(ws):
        print(f"FAIL -- no ARL workspace at {ws}")
        print('  git clone https://github.com/kanghelyu/autonomous-research-loop.git "$WS"')
        return 1

    report["registry"] = audit_registry(ws, rep)
    report["records"] = audit_records(ws, rep)
    report["retro"] = audit_retro(ws, rep)

    roots = [os.path.abspath(os.path.expanduser(p)) for p in args.engine_root]
    roots = [p for p in roots if os.path.isdir(p)]
    if roots:
        report["claims"] = audit_claims(roots, rep)
    else:
        report["claims"] = {"skipped": "no --engine-root given; claim-level checks not run"}

    report["findings"] = {"P0": rep.p0, "P1": rep.p1, "P2": rep.p2}

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(f"ARL corpus audit -- {ws}")
        print(f"  runs/registry.jsonl      {report['registry']['path']}")
        print(f"  closed runs (unique id)  {report['registry']['closed_runs']}")
        print(f"  terminal census          {report['registry']['terminal_census']}")
        print(f"  RECORD.md stated         {report['records']['stated_terminal']}")
        print(f"  retrospectives           {report['retro']['count']} files, "
              f"{report['retro'].get('unfilled', 0)} unfilled "
              f"({report['retro'].get('unfilled_pct', 0)}%)")
        c = report["claims"]
        if "skipped" in c:
            print(f"  claims                   {c['skipped']}")
        else:
            print(f"  claims                   {c['claims']} in {c['claim_files']} file(s)  "
                  f"scope={c['scope_distribution']}")
            print(f"                           status={c['status_distribution']}")
        for level in ("P0", "P1", "P2"):
            for msg in report["findings"][level]:
                print(f"  {level}  {msg}")
        if not any(report["findings"].values()):
            print("  OK -- no findings at P0/P1/P2")

    if args.strict and rep.p0:
        return 1
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        eprint("interrupted")
        sys.exit(130)
