# Releasing `autonomous-research-loop`

The maintainer's procedure for cutting a version. It is here, in the repository, rather than
in a personal skill on one machine, because the ordering and the traps are properties of this
engine and not of my laptop.

## 1. Decide whether the change is generic or project-specific

This is the first step because it determines everything after it.

- **Generic** — the change makes sense for any research question: a new refusal, a corrected
  verdict rule, a clarification of the contract, a fix to the engine. Land it, version it, push
  it. Do not hold a general-purpose engine's improvements for per-change approval; that turns
  infrastructure into a queue.
- **Project-specific** — the change encodes one question's structure, one run's field names,
  one collaboration's convention. It does not belong in this repository at all. Write it in
  the project's workspace, or as a skill for that project, and leave the engine alone.

The failure in both directions is real and both have happened here: a run once rewrote this
skill's rules from inside a run (pitfall 51), and later the maintainer's own rule forbade
touching it without approval — which would have held generic fixes hostage. The line is not
"who is editing" but "does this apply to the next question".

## 2. Land the change with its demonstration

A new guard is not accepted until it has been shown to fire on **real history** — an actual run
tree with actual claims, not a fixture written for it. Two guards shipped in v1.6.x could not
be demonstrated this way and were therefore unverifiable in practice; every guard since has a
recorded demonstration:

    python3 scripts/tests/test_gate_guards.py     # includes the real-ledger regressions
    python3 scripts/tests/test_lean_path.py      # the Lean compile cache, via a stub `lake`
    sh install/install-check.sh                   # the acceptance test, both layouts

If it cannot be demonstrated, it is a proposal, not a release: write it to the project's
`SKILL-FEEDBACK.md` and leave the engine at the old version.

The demonstration is a program -- `scripts/check_guards.py` injects each fault, asserts the
refusal and rolls the whole tree back from a snapshot. Adding a guard means adding a case, and a
case that does **not** fire is a finding rather than a failure of the case: that is how two
v3.0.0 checks were found to pass while checking nothing, and how a third defect was found in the
index regenerator itself. It rolls the tree back rather than restoring the file it touched,
because a fault that renames or deletes something leaves a trace that restoring content does not
remove -- v3.0.0 shipped one such leftover.

## 3. Run the whole gate

    python3 scripts/check_docs.py          # channels, gates, CLI, layout, budgets, agents,
                                           # the pointer, the ledger contract, portability
    python3 scripts/write_agents.py --check
    python3 scripts/ledger.py check         # the ledger is complete and its index is current
    python3 scripts/check_shared.py         # every agent points at this one workspace
    python3 scripts/check_guards.py         # every guard still refuses what it was written to
    python3 scripts/tests/test_anchor.py
    python3 scripts/tests/test_delegation_gate.py
    python3 scripts/tests/test_gate_guards.py
    python3 scripts/tests/test_lean_path.py   # needs no toolchain: the stub records invocations
    python3 scripts/tests/test_replay.py      # the replay teeth: each fires on a weakened input and is quiet on the true one
    sh scripts/ar run --run /tmp/x --fixture exhausted      # seconds
    sh scripts/ar run --run /tmp/x --fixture fabrication    # seconds
    sh scripts/ar run --run /tmp/x --fixture solved         # needs Mathlib, ~3-8 minutes, run it in the background

And compile with an old interpreter, because a file that parses on the machine that wrote it
may not parse anywhere else:

    find scripts -name '*.py' -exec /usr/bin/python3 -m py_compile {} +

`ast.parse(src, feature_version=(3, 9))` does **not** catch PEP 701 syntax (backslashes in
f-string expressions); only a real old interpreter does. v1.8.1 exists because of that gap.

## 4. Bump the version and describe the *why*

`SKILL.md`'s frontmatter carries the version. The commit message is the record: what the defect
was, how it was measured, what the fix is, and what was verified. Write it to a file and pass
it with `git commit -F`, because a backtick inside a double-quoted `-m` argument is silently
command-substituted and the sentence loses a word.

## 5. Push, then re-point every agent at the pushed commit

There used to be several full copies of this skill on one machine, and they drifted
silently. v3.0.0 removed the copies: the workflow is one directory (`$ARL_WORKSPACE`), and
each agent's skills directory holds a symlink to it. So the step is no longer "bring every
copy to the same commit" but "check that there is only one copy":

    git push origin main
    sh install/attach.sh --check        # exits 1 if any agent has forked

`check_shared.py` classifies every entry it finds -- a symlink to the canonical workspace,
a copy of the pointer, a stale pointer, or a fork -- and `attach.sh` replaces a fork with a
symlink, moving the diverging copy aside rather than deleting it, so the divergence can be
read before it is discarded.

Verify by **blob sha**, not by reading a rendered page:

    git rev-parse HEAD:<path>     # local
    gh api repos/<owner>/<repo>/contents/<path>?ref=main --jq .sha    # remote

Two copies of the same instrument is a way of editing it by accident: v1.3.0–v1.7.0 were
invisible to every research run for hours because the copy those runs load sat seven commits
behind and nothing noticed.

## 6. Regenerate the release bundle

    sh scripts/make-bundle.sh [--zip]

It writes `~/Desktop/arl-handoff/` from this repository. The bundle is a **build artifact**; do
not edit it in place, because then it is a second hand-maintained copy of the same files with
the same drift problem.

## Traps worth not rediscovering

- `check_docs.py` compares the documented channel count, the gate list, the CLI surface and the
  run layout against the implementation **in both directions**. Adding a channel without
  documenting it fails; so does removing one and leaving the doc. Fix the doc, do not relax the
  check.
- A new mandatory prerequisite breaks the scripted fixtures and the test suites. Expect it, and
  give the fixtures an explicit escaped hatch (`scripted_reason=`) rather than weakening the
  prerequisite.
- The fixture `solved` needs the Lean toolchain and a built Mathlib; it takes minutes. Run it in
  the background and keep working.
- `SKILL.md` has a line budget in `check_docs.py` and so does `WORKFLOW.md`. When one is
  exceeded, move rationale into `references/` or `workflow/` — and if a budget starts causing
  surgery rather than discipline, raise it deliberately and record why in the check itself.
- **The docs must stay portable.** `check_docs.py` fails on a hardcoded home directory, in a
  document or in a script. Machine-specific values go to the gitignored `LOCAL.md`. This is
  not a style rule: the anchor suite ran one machine's interpreter path five times, so on any
  other checkout it errored out instead of testing the guard it exists for.
- **Do not move a run's record into the tree.** `runs/` holds the ledger — `RECORD.md`,
  `ISSUES.md`, `OUTPUTS.md`, the registries — and the heavy engine artifacts (Lean sources,
  `artifacts/`, `paper/`) stay where `--run` pointed. `.gitignore` exempts the ledger for
  exactly that reason, and `ledger.py check` fails if a record is missing, so the exemption
  cannot quietly become "no run has ever been recorded".
- **Read the whole staged list, not the first screen of it.** v3.0.0 shipped with one stray file (`workflow/templates/RETRO.md.hidden`) that the injection harness had left behind: it renamed a template to demonstrate a guard and restored the content without removing the new name. Every check was green, and `git status` was read through `head`.
- **A batch of edits to one file can lose the earlier ones.** Two edits applied to the same
  file in the same step have clobbered each other here: the second was written against the
  pre-edit text and reverted the first, and both reported success. Re-read the file after a
  batch, or apply them one at a time.
- Do not let two background jobs write the same output file: they truncate and then interleave
  at independent offsets, and the result reads as a truncated run rather than a corrupted one.
