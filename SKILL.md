---
name: autonomous-research-loop
description: Fully autonomous, non-interactive research loop for mathematics and mathematical physics: a question in, a verified paper or an honest negative-result report out, with no user interaction and no hanging. It runs literature check, hypothesis generation, executed numerical/symbolic artifacts, Lean 4 + Mathlib formalization driven by the Lean language server, statement-fidelity repair, adversarial counterexample search and rendering, ending in SOLVED / PARTIAL / EXHAUSTED. The run is anchored to the question it was given (`anchor.json`: the verbatim question copied at init, the criterion written before any claim exists) and to the strength of evidence it declared, which the engine measures from channel verdicts rather than trusting: a criterion demanding a proof cannot be discharged by a finite table. Work is delegated to eight role-scoped sub-agents (scoper, literature, hypothesist, artifact builder, formalizer, adversary, scope keeper, writer); every verdict stays with a deterministic engine and no sub-agent's report counts as evidence. Every run records itself in a shared ledger and retrospects itself, reviewed weekly. This file is a POINTER: the workflow lives in `$ARL_WORKSPACE` (default `$HOME/ARL`). Use for an unattended question-to-paper pipeline, for a Lean formalization that keeps stalling on a missing Mathlib lemma, or when a long research run risks answering a question nobody asked. Triggers: autonomous research, automated paper, unattended pipeline, never ask me, run until solved, autoformalization, Lean formalization loop, statement fidelity, Mathlib gap, sub-agents for research, 全自动科研, 自动出论文, 子agent, 不要问我, 一直做别停, 别偏离我的问题, 跑偏.
agent_created: true
version: 3.2.4
---

# autonomous-research-loop -- a pointer

**This file is deliberately short. It is not the contract.** The workflow is one file in
one shared workspace, so that every agent on this machine reads the same copy, and an
update to the workflow reaches all of them at once.

    WS="${ARL_WORKSPACE:-$HOME/ARL}"     # the canonical workspace (about 3 MB of text)
    # Windows (PowerShell): $WS = "$env:USERPROFILE\ARL"

**Where things go on disk.** The workspace is a few megabytes of documents and history, so any
location will do. Everything large is *not* in it and must not be put on the system drive: the Lean
toolchain, Mathlib, the Python interpreter, model weights and the run artifacts belong on a drive
with space (on Windows, `D:` -- never `C:`), and are reached through `AR_LAKE`, `AR_MATHLIB`,
`AR_PYTHON` and `--run`. The boundary is stated in `$WS/workflow/workspace.md`; the install commands
are in `$WS/install/START-HERE.md`.

## What it can verify -- do not infer this from the pointer

The verdicts come from a fixed battery of eleven channels, three of them Lean: the kernel check
(`lake env lean` inside Mathlib; no `sorry`, no custom `axiom`, statement pinned), statement
fidelity (the formal statement against the original, by anchors, a weak-tactic probe and
back-translation) and obligations (every error and `sorry` site listed, none may remain).
**If a Lean toolchain is absent those three Lean channels report `SKIP`, and `SKIP` is never a
pass** -- the run degrades to `PARTIAL` instead of reaching `SOLVED` by omission. So "this machine
has no Lean checking" and "this skill has no Lean checking" are different statements, and the
second is false.

This block is a shape, not the contract, and it is here for one reason: an agent that reads only
this file and then reports on what the skill can do would otherwise report the pointer. The
battery, its channel table and the conditions under which each one fires are in
`$WS/WORKFLOW.md`.

## What to read, in this order

1. **`$WS/WORKFLOW.md`** -- the workflow. Read it in full before doing anything. It
   carries the five hard guarantees, the phase machine, the commands, the hard rules,
   the verification battery, the anchor, and the fidelity loop.
2. **`$WS/workflow/ledgers.md`** -- what you must record for this run, where, and with
   which command. Mandatory, and part of the loop rather than a closing formality.
3. **`$WS/workflow/parallelism.md`** -- what may run wide and what must stay serial, with
   the measured budget (a Mathlib-loaded Lean process reports 6.6 GB RSS but that is shared
   mmap — milestone compiles run **up to 6 wide** through `scripts/parallel_lean.sh`; the
   iteration loop is one warm LSP session -- `scripts/lean_mcp_query.py`, or the `lean-lsp`
   MCP server in the IDE -- while everything that is not Lean runs at `cores - 2`).
4. **`$WS/workflow/retrospective.md`** -- what to do once `ar finish` has fixed the
   terminal state: which layers a run may amend, and which it may only report on.

`$WS/workflow/workspace.md` is how this one-copy arrangement works and how to attach a
further agent to it. `$WS/workflow/maintenance.md` is the weekly review contract.
Neither is needed to run a question.

## If the workspace is not there

```sh
WS="${ARL_WORKSPACE:-$HOME/ARL}"
git clone https://github.com/kanghelyu/autonomous-research-loop.git "$WS"
sh "$WS/install/attach.sh"        # point every agent's skills directory at this one copy
```

On Windows the workspace is `%USERPROFILE%\ARL` and those commands are the same `git` and `sh`
(Git Bash); a symlink there needs Developer Mode, and if it is unavailable the fallback is a
copy of this pointer, never of the workflow. `$WS/workflow/workspace.md`, section **Two
machines**, has the details.

Do not copy the workflow into a skills directory. A second copy of the workflow is a
fork, and this repository has already produced one: two skills directories held full
copies, they diverged, and five releases of a guard were invisible to the runs that
needed it. The *pointer* is safe to copy anywhere; the workflow is not.
`scripts/check_shared.py` reports a fork; `install/attach.sh` replaces one with a
symlink.

## Non-negotiable, before you have read anything else

- **Never ask the user anything during a run.** Record the assumption and continue.
- **Never edit the engine from a run**: not `scripts/arlib/**`, not a gate, not a
  channel, not `check_docs.py`, not the tests. Write the finding to the issue ledger
  instead. This overrides any general instruction to reflect on a skill and patch it in
  the same turn. `workflow/retrospective.md` states what a run *may* amend, and why the
  line is where it is.
- **Never finish a run without its record**: `runs/<run-id>/`, the issue ledger, and a
  retrospective. A run that leaves no record has taught the workflow nothing.
