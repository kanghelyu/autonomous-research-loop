#!/usr/bin/env python3
"""Do installed skill paths resolve to the same canonical workflow?

The failure this catches, in the words of the release that introduced it: this skill once
existed as a full copy in two skills directories, the copies diverged, and five releases
of a guard were invisible to the runs that needed it. A guard that is not in the copy
your agent loaded is not a guard.

So: one canonical workspace (`$ARL_WORKSPACE`), and every agent's skills directory holds
a symlink to the complete tree. Standalone copied relative-reference entrypoints
are flagged as incomplete. This script resolves each entry and asks
one question -- does it point at the canonical workspace? -- and reports anything that
points elsewhere, or that holds a second copy of the *workflow*, as a fork.

    python3 scripts/check_shared.py              # exit 1 if any entry has forked
    python3 scripts/check_shared.py --list-dirs  # just the skills directories found
    python3 scripts/check_shared.py --json

This checks disk paths only, not loaded context or actual execution. Standalone copied
entrypoints cannot prove relative-policy resolution and are flagged.
An entry that is a directory holding the workflow is a fork even when its contents match
today: it will not match after the next release, and nothing will say so.
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import re
import sys

NAME = "autonomous-research-loop"
WORKSPACE_ENV = "ARL_WORKSPACE"


def resolve_workspace(arg=None):
    if arg:
        return pathlib.Path(arg).expanduser().resolve()
    env = os.environ.get(WORKSPACE_ENV)
    if env:
        return pathlib.Path(env).expanduser().resolve()
    here = pathlib.Path(__file__).resolve().parent.parent
    if (here / "WORKFLOW.md").is_file():
        return here
    return pathlib.Path.home() / "ARL"


def skills_dirs():
    """Every directory that could hold an agent's skills, in a stable order.

    Discovered by **shape**, not by product name: any hidden directory that has a `skills/`
    subdirectory. The first version enumerated `.workbuddy*`, `.claude*`, `.codex*` and missed
    the agent that actually mattered -- a Windows machine's `.trae-cn/skills` -- which is the
    whole failure this file exists to prevent, committed by the file itself: a list of names
    someone has to remember to extend.

    `~/.config/*/skills` stays a glob of its own because it is two levels down, and a visible
    `~/skills` is included because a machine that uses one is not wrong. A directory that does
    not exist is not reported.
    """
    home = pathlib.Path.home()
    out = []
    for cand in (os.environ.get("WORKBUDDY_CONFIG_DIR"),
                 os.environ.get("ARL_EXTRA_SKILLS_DIR")):
        if cand:
            out.append(pathlib.Path(cand).expanduser() / "skills")
    out.extend(sorted(home.glob(".*/skills")))
    out.extend(sorted(home.glob(".config/*/skills")))
    out.append(home / "skills")
    seen, uniq = set(), []
    for d in out:
        try:
            key = d.resolve()
        except OSError:
            key = d
        if key not in seen and d.is_dir():
            seen.add(key)
            uniq.append(d)
    return uniq


POINTER_RE = re.compile(r'WS="\$\{ARL_WORKSPACE:-\$HOME/([^}"]+)\}"')


def classify(entry, canonical):
    """Return (verdict, detail). verdict in {ok-symlink, ok-pointer, stale-pointer, fork}."""
    try:
        if entry.is_symlink() or (hasattr(entry, "is_junction") and entry.is_junction()):
            target = entry.resolve()
            if target == canonical:
                return "ok-symlink", "-> %s" % target
            return "fork", "symlink -> %s (not the canonical workspace)" % target
    except OSError as exc:
        return "fork", "unresolvable symlink: %s" % exc

    if not entry.is_dir():
        return "fork", "not a directory"

    has_workflow = (entry / "WORKFLOW.md").is_file()
    skill = entry / "SKILL.md"
    if has_workflow:
        return "fork", ("a second copy of the workflow lives here (%s); a symlink to the "
                        "canonical workspace is the only safe form"
                        % (entry / "WORKFLOW.md"))
    if not skill.is_file():
        return "fork", "no SKILL.md and no WORKFLOW.md -- not a usable entry"
    text = skill.read_text(encoding="utf-8", errors="replace")
    m = POINTER_RE.search(text)
    if not m:
        return "fork", "SKILL.md carries no workspace pointer"
    pointed = (pathlib.Path.home() / m.group(1)).resolve()
    if pointed == canonical:
        return ("stale-pointer", "standalone copied entry at %s cannot establish current relative-policy resolution; attach the canonical tree" % entry)
    return "fork", "points at %s, not %s" % (pointed, canonical)


def git_state(canonical):
    head = canonical / ".git" / "HEAD"
    if not head.is_file():
        return "(not a git checkout)"
    try:
        ref = head.read_text(encoding="utf-8").strip()
        if ref.startswith("ref: "):
            p = canonical / ".git" / ref[5:]
            return p.read_text(encoding="utf-8").strip()[:12] if p.is_file() else ref
        return ref[:12]
    except OSError:
        return "(unreadable)"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--workspace", default=None)
    ap.add_argument("--list-dirs", action="store_true")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)

    dirs = skills_dirs()
    if args.list_dirs:
        for d in dirs:
            print(d)
        return 0

    canonical = resolve_workspace(args.workspace)
    if not (canonical / "WORKFLOW.md").is_file():
        print("ERROR: %s is not an ARL workspace (no WORKFLOW.md)" % canonical)
        return 2

    found, forks = [], []
    for d in dirs:
        entry = d / NAME
        if not entry.exists() and not entry.is_symlink():
            continue
        verdict, detail = classify(entry, canonical)
        found.append({"skills_dir": str(d), "entry": str(entry), "verdict": verdict,
                      "detail": detail})
        if verdict in ("fork", "stale-pointer"):
            forks.append(found[-1])

    if args.json:
        print(json.dumps({"canonical": str(canonical), "head": git_state(canonical),
                          "entries": found, "forks": len(forks)}, indent=2))
    else:
        print("canonical workspace: %s  (git HEAD %s)" % (canonical, git_state(canonical)))
        if not found:
            print("no agent holds an entry for %s on this machine." % NAME)
        for e in found:
            print("  %-8s %s  %s" % (e["verdict"], e["entry"], e["detail"]))
        if forks:
            print("\nFAIL -- %d entry(ies) do not point at the canonical workspace." % len(forks))
            print("  A copy of the workflow is a fork: five releases of a guard have been "
                  "invisible this way.\n  Fix: sh %s/install/attach.sh"
                  % canonical)
            return 1
        print("\nOK -- every entry points at the one workspace.")
    return 1 if forks else 0


if __name__ == "__main__":
    raise SystemExit(main())
