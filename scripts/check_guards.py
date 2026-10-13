#!/usr/bin/env python3
"""Demonstrate that every guard in this repository refuses what it is written to refuse.

A guard nobody has seen fire is a guard nobody has. This injects each fault, runs the check
that is supposed to catch it, asserts the refusal, and rolls the whole tree back from a
snapshot -- then asserts the rollback, because a demonstration that leaves the fault in place is
worse than none. (It is also how the leftover that v3.0.0 shipped was almost missed: a fault
that *renames* a file leaves a trace that restoring the content does not remove.)

Why it is a program and not a good intention: the first run of this reasoning found two checks
that passed while checking nothing, and neither had any other way of being found.

    python3 scripts/check_guards.py            # exit 0 = every guard fired, tree restored
    python3 scripts/check_guards.py --list     # just the case names

What it does not do: prove the checks are *sufficient*. It shows that the guards written can
fire. A guard for a fault nobody has thought of is still missing, and the only answer to that is
the weekly review over real runs (`workflow/maintenance.md`).
"""
from __future__ import annotations

import argparse
import hashlib
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
PY = sys.executable
SKIP_DIRS = {".git", "__pycache__"}
GENESIS = {}          # rel -> bytes, taken once at startup


def tree(root):
    """Every file under `root` that this harness may touch, with its hash."""
    out = {}
    for p in root.rglob("*"):
        if not p.is_file() or any(s in p.parts for s in SKIP_DIRS):
            continue
        out[str(p.relative_to(root))] = hashlib.sha256(p.read_bytes()).hexdigest()
    return out


def rollback(root, snap):
    """Restore the tree to `snap` exactly: mutated content, creations and deletions.

    The `FAULT_NAMES` sweep is not redundant. A fault that *renames* a file creates a name
    `snap` never knew about, and if that name is present when the snapshot is *taken* -- which is
    what a previous, incomplete rollback leaves behind -- then it is inside the baseline and every
    later assertion calls it "restored". The harness reproduces the very trap it is supposed to
    catch unless it sweeps its own namespace first.
    """
    for rel, digest in snap.items():
        p = root / rel
        if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest() != digest:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(GENESIS[rel])
    for rel in sorted(FAULT_NAMES):
        p = root / rel
        if p.is_file():
            p.unlink()
    for rel in set(tree(root)) - set(snap):
        p = root / rel
        if p.is_file():
            p.unlink()
        parent = p.parent
        while parent != root and parent.is_dir() and not any(parent.iterdir()):
            parent.rmdir()
            parent = parent.parent


def run(argv, env=None):
    e = dict(os.environ)
    e.update(env or {})
    p = subprocess.run(argv, cwd=str(ROOT), capture_output=True, text=True, env=e)
    return p.returncode, (p.stdout + p.stderr)


def text_case(rel, old, new):
    def f():
        p = ROOT / rel
        t = p.read_text(encoding="utf-8")
        if old not in t:
            raise SystemExit("stale case: %r not found in %s" % (old[:50], rel))
        p.write_text(t.replace(old, new, 1), encoding="utf-8")
    return f


def append_case(rel, text):
    def f():
        p = ROOT / rel
        p.write_text(p.read_text(encoding="utf-8") + text, encoding="utf-8")
    return f


#: Names the faults create. Swept by `rollback`, and refused as a baseline.
FAULT_NAMES = set()


def rename_case(rel, to):
    FAULT_NAMES.add(to)

    def f():
        (ROOT / rel).rename(ROOT / to)
    return f


CHECK = [PY, "scripts/check_docs.py"]
LEDGER = [PY, "scripts/ledger.py"]
RID = "2026-09-20-guardcheck"

#: The home directory used by the portability cases, assembled at run time. Written as a
#: literal it would put a hardcoded home directory *in this file* -- which `check_docs.py`
#: scans, correctly, because the rule is about scripts and not about documents. A harness that
#: has to be exempted from the guard it demonstrates is not demonstrating it.
FAKE_HOME = "/" + "Users/" + "someone/"

#: (name, fault, the check that must refuse, text the refusal must contain)
CASES = [
    ("the pointer aimed at a workspace that does not exist",
     text_case("SKILL.md", '$HOME/ARL}"', '$HOME/ARL-nope}"'),
     CHECK, "which does not exist"),
    ("a relative path the pointer names that does not exist",
     text_case("SKILL.md", "references/evidence-rules.md", "references/evidence-rule.md"),
     CHECK, "which does not exist"),
    ("a ledger template renamed without the tool following",
     rename_case("workflow/templates/RETRO.md", "workflow/templates/RETRO.md.gone"),
     CHECK, "uses template `RETRO.md`"),
    ("a home directory hardcoded into a document",
     append_case("WORKFLOW.md", "\nSee " + FAKE_HOME + "notes.md.\n"),
     CHECK, "hardcode a home directory"),
    ("a home directory hardcoded into a script",
     append_case("scripts/ledger.py", "\n# " + FAKE_HOME + "scratch\n"),
     CHECK, "hardcodes a home directory"),
    ("the pointer grown past its line budget",
     append_case("SKILL.md", "\n" + "\n".join("filler %d" % i for i in range(80))),
     CHECK, "over the 75-line budget"),
    ("the short runtime contract grown past its budget",
     append_case("workflow/runtime.md", "\n" + "runtime filler\n" * 70),
     CHECK, "65-line routine-read budget"),
    ("the phase router grown past its budget",
     append_case("WORKFLOW.md", "\n" + "router filler\n" * 80),
     CHECK, "over its 80-line budget"),
    ("the run-layout block deleted from the contract",
     text_case("WORKFLOW.md", "<run>/\n", "<gone>/\n"),
     CHECK, "WORKFLOW.md documents no run directory"),
    ("a promise about a run file init does not create",
     text_case("WORKFLOW.md", "  NEXT_STEP.md", "  ghost_artifact.jsonl\n  NEXT_STEP.md"),
     CHECK, "docs promise `ghost_artifact.jsonl`"),
    ("a channel named in the docs that is not implemented",
     text_case("references/unit-workflow.md", "| `prose_vs_scope` |",
               "| `imaginary_channel` | nothing | the docs |\n| `prose_vs_scope` |"),
     CHECK, "no such channel is implemented"),
    ("a subcommand that is not documented",
     text_case("references/unit-workflow.md", "ar finish   --run DIR",
               "ar finish   --run DIR\nar frobnicate --run DIR"),
     CHECK, "but it is not a subcommand"),
    ("the contract corpus grown past its budget",
     append_case("references/mathatlas.md", "\n" + "x\n" * 3000),
     CHECK, "over the 2500-line budget"),
    ("the ledger contract's template list no longer matches the tool",
     rename_case("workflow/templates/MAINTENANCE.md", "workflow/templates/MAINTENANCE.md.gone"),
     CHECK, "uses template `MAINTENANCE.md`"),
]


def ledger_cases(base):
    """The ledger's refusals need a real run directory to refuse over."""
    out = []
    run(LEDGER + ["open", "--id", RID, "--question", "guard check", "--run-dir",
                  "/tmp/ar-guardcheck"])
    out.append(("a run closed with no retrospective",
                run(LEDGER + ["close", "--id", RID])[1], "has no retrospective"))
    # A run that has not finished cannot have produced a deliverable, so "a run records at
    # least one output" is a rule about a *closed* run. Until 2026-09-25 it was applied to
    # every run in the registry, which made an in-flight run a defect and made the skill's own
    # acceptance test (`install-check.sh`, which runs this check) impossible to pass while any
    # run was open. This case therefore closes the run first, which is where the rule lives.
    run(LEDGER + ["record", "--id", RID, "--terminal", "EXHAUSTED",
                  "--terminal-reason", "guard check"])
    run(LEDGER + ["retro", "--id", RID])
    run(LEDGER + ["close", "--id", RID])
    out.append(("a closed run that records no output",
                run(LEDGER + ["check"])[1], "records no outputs"))
    # ...and the escape the refusal message advertises must actually exist, or the message is
    # false in the one place a reader looks. Positive control: this one must NOT be refused.
    outputs_md = ROOT / "runs" / RID / "OUTPUTS.md"
    outputs_md.write_text(
        re.sub(r"(## What was deliberately not produced\n)(.*)\Z",
               r"\1\nNothing: this run exists only to demonstrate the guard.\n",
               outputs_md.read_text(encoding="utf-8"), flags=re.S), encoding="utf-8")
    # `check` also refuses a stale generated index, and creating the run above made it stale --
    # so refresh it first, or this case would fail for a reason that has nothing to do with the
    # escape it is testing (which is exactly how it failed the first time).
    run(LEDGER + ["index", "--write"])
    out.append(("a closed run that states its absence in OUTPUTS.md",
                run(LEDGER + ["check"])[1], "all records complete"))
    run(LEDGER + ["outputs", "--id", RID, "--path", "scripts/ledger.py",
                  "--note", "so the next case has something to be stale about"])
    run(LEDGER + ["index", "--write"])
    idx = ROOT / "runs" / "README.md"
    idx.write_text(idx.read_text(encoding="utf-8").replace(
        "|---|---|---|---|---|---|---|---|",
        "|---|---|---|---|---|---|---|---|\n| `ghost` | 2020-01-01 | nobody | SOLVED | closed | 0 "
        "| yes | invented |", 1), encoding="utf-8")
    out.append(("a row hand-written into the generated index",
                run(LEDGER + ["check"])[1], "is stale"))
    rollback(ROOT, base)
    return out


def fork_cases():
    """Two shapes of the same defect: a fork declared explicitly, and one found by scanning
    a home directory. The second is new, and it is the one that caught the discovery gap."""
    out = []
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="arl-guardcheck-"))
    try:
        fork = tmp / "skills" / "autonomous-research-loop"
        fork.mkdir(parents=True)
        (fork / "WORKFLOW.md").write_text("a second copy of the workflow\n", encoding="utf-8")
        out.append(("a second copy of the workflow, declared by ARL_EXTRA_SKILLS_DIR",
                    run([PY, "scripts/check_shared.py"],
                        env={"ARL_EXTRA_SKILLS_DIR": str(tmp)})[1]))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    # The discovery is by *shape* (`<hidden dir>/skills`), not by a product name, and this case
    # is why. The first version enumerated `.workbuddy*`, `.claude*` and `.codex*` and missed
    # `.trae-cn/skills`, a Windows agent's directory -- a list of names somebody has to remember
    # to extend, which is the defect this whole workspace arrangement exists to remove.
    home = pathlib.Path(tempfile.mkdtemp(prefix="arl-fakehome-"))
    empty = pathlib.Path(tempfile.mkdtemp(prefix="arl-emptycfg-"))
    try:
        fork = home / ".trae-cn" / "skills" / "autonomous-research-loop"
        fork.mkdir(parents=True)
        (fork / "WORKFLOW.md").write_text("a second copy of the workflow\n", encoding="utf-8")
        out.append(("a second copy under a home directory nobody enumerated",
                    run([PY, "scripts/check_shared.py", "--workspace", str(ROOT)],
                        env={"HOME": str(home), "WORKBUDDY_CONFIG_DIR": str(empty)})[1]))
    finally:
        shutil.rmtree(home, ignore_errors=True)
        shutil.rmtree(empty, ignore_errors=True)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--list", action="store_true")
    args = ap.parse_args(argv)

    if args.list:
        for name, _, _, _ in CASES:
            print(name)
        for name in ("a run closed with no retrospective", "a run that records no outputs",
                     "a row hand-written into the generated index",
                     "a second copy of the workflow, declared by ARL_EXTRA_SKILLS_DIR",
                     "a second copy under a home directory nobody enumerated"):
            print(name)
        return 0

    for rel in sorted(FAULT_NAMES):
        if (ROOT / rel).is_file():
            print("REFUSING to run: %s is a leftover from an earlier demonstration. Delete it "
                  "first -- otherwise it is inside the baseline and every later assertion calls "
                  "it restored." % rel)
            return 1

    GENESIS.update({rel: (ROOT / rel).read_bytes() for rel in tree(ROOT)})
    base = tree(ROOT)
    before_status = run(["git", "status", "--porcelain"])[1]
    failures = []

    for name, fault, cmd, expect in CASES:
        fault()
        rc, out = run(cmd)
        caught = expect in out
        detail = next((l.strip() for l in out.splitlines() if l.strip().startswith("-")), "")
        print("%-58s %s  exit=%d" % (name, "REFUSED" if caught else "*** NOT CAUGHT ***", rc))
        if caught and detail:
            print("%60s %s" % ("", detail[:100]))
        rollback(ROOT, base)
        if tree(ROOT) != base:
            failures.append(name + " (the tree was not restored)")
        if not caught:
            failures.append(name)

    for name, out, expect in ledger_cases(base):
        caught = expect in out
        print("%-58s %s" % (name, "REFUSED" if caught else "*** NOT CAUGHT ***"))
        if not caught:
            failures.append(name)

    forks = fork_cases()
    for name, out in forks:
        caught = "second copy of the workflow" in out
        print("%-58s %s" % (name, "REFUSED" if caught else "*** NOT CAUGHT ***"))
        if not caught:
            failures.append(name)

    if tree(ROOT) != base:
        failures.append("the tree differs from the baseline after the last rollback")
    # The hash check covers tracked content; `git status` is what catches a file the faults
    # *created* and the rollback missed -- the leftover v3.0.0 shipped, and the one this harness
    # shipped until this comparison was added.
    after_status = run(["git", "status", "--porcelain"])[1]
    if after_status != before_status:
        failures.append("the repository status changed:\n    before: %r\n    after:  %r"
                        % (before_status.strip(), after_status.strip()))
    if failures:
        print("\nFAIL -- %d case(s) did not fire, or the tree was not restored:" % len(failures))
        for f in failures:
            print("  -", f)
        return 1
    print("\nOK -- %d guards fired, and the tree was restored after each"
          % (len(CASES) + 3 + len(forks)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
