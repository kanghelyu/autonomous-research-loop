---
name: autonomous-research-loop
description: Fully autonomous, non-interactive research loop for mathematics and mathematical physics: a question in, a verified paper or an honest negative-result report out, with no interaction and no hanging. It runs literature check, hypotheses, artifacts, Lean 4 + Mathlib formalization with statement-fidelity repair and counterexample search, ending in SOLVED / PARTIAL / EXHAUSTED. Telemetry and the rule corpus are bounded: an unbounded log is not evidence. The run is anchored to the question it was given (`anchor.json`: the question verbatim, the criterion written before any claim) and to the strength of evidence it declared, measured from channel verdicts: a proof-demanding criterion cannot be discharged by a finite table. Every run states a **substance test** at `SCOPE` (non-triviality, depth, completeness, consequence), hashed with the criterion: an apparatus that asks only "is it true?" will verify a trivial question to the end. Work is delegated to eight role-scoped sub-agents (`agents/`); every verdict stays with the engine, never a sub-agent's report. Runs self-record in a shared ledger and retrospect themselves. This file is a POINTER: the workflow lives in `$ARL_WORKSPACE`. Use for unattended question-to-paper pipelines, a Lean formalization stalled on a Mathlib lemma, or a long run that risks answering a question nobody asked. Triggers (English): autonomous research, automated paper, unattended pipeline, never ask me, run until solved, autoformalization, Lean formalization loop, statement fidelity, Mathlib gap, sub-agents for research. Triggers (Chinese, kept deliberately as match aliases, not prose): 全自动科研, 自动出论文, 子agent, 不要问我, 一直做别停, 别偏离我的问题, 跑偏.
agent_created: true
version: 3.5.0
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
   carries the substance test, the five hard guarantees, the phase machine, the commands,
   the hard rules, the verification battery, the anchor, and the fidelity loop.
2. **`$WS/workflow/ledgers.md`** -- what you must record for this run, where, and with
   which command. Mandatory, and part of the loop rather than a closing formality.
3. **`$WS/references/protocol.md`** and **`$WS/references/dispatch.md`** -- the phases and
   gates in full, the claim schema, the strategy ladder, and the delegation contract.

**On demand, at the phase that needs it** -- a rule read before it applies gets skimmed:
`$WS/workflow/parallelism.md` when work runs wide (the measured memory budget, the warm Lean
LSP session, the batch-compile wrapper); `$WS/workflow/retrospective.md` after `ar finish`
fixes the terminal state; `$WS/references/pitfalls.md` when a guard refuses and you want to
know whether the refusal was paid for before. `$WS/workflow/campaigns.md` is the campaign
layer and is read before a wave, not before a question.

`$WS/workflow/workspace.md` is how this one-copy arrangement works and how to attach a
further agent to it. `$WS/workflow/maintenance.md` is the weekly review contract -- the one
job that reads the whole corpus and may land in *every* layer -- and `install/TICK-PROMPT.md`
is what a host schedules to run the tick. None of the three is needed to run a question.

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

- **The substance test comes first.** The battery answers "is it true?"; it never answers "is it worth
  being true?". Every run records four sentences inside `anchor.json` at `SCOPE` -- `S1` non-triviality,
  `S2` depth, `S3` completeness, `S4` consequence -- hashed with the freeze and printed beside the
  result, so a run cannot reach `SOLVED` by verifying a trivial, special-case or repackaged question.
  Measured failure this rule exists for: 341 verified rows, one headline theorem still conditional on an
  unproved hypothesis, and a central claim whose quantifier was never defined. A wave justified by "it
  closes a residue of an earlier table" is not aimed. `$WS/WORKFLOW.md`, **The substance test**.
- **Never ask the user anything during a run.** Record the assumption and continue.
- **Never edit the engine from a run**: not `scripts/arlib/**`, not a gate, not a
  channel, not `check_docs.py`, not the tests. Write the finding to the issue ledger
  instead. This overrides any general instruction to reflect on a skill and patch it in
  the same turn. `workflow/retrospective.md` states what a run *may* amend, and why the
  line is where it is.
- **Never finish a run without its record**: `runs/<run-id>/`, the issue ledger, and a
  retrospective. A run that leaves no record has taught the workflow nothing.

- **Write every skill and workflow document in English.** The workflow, the ledgers' prose, the
  campaign briefs, the handoffs and the assessment notes are all English, and a run that adds or
  edits one of them writes English. This is not a style preference: one workspace is shared by
  every agent on the machine and by several machines, and a document that mixes languages is the
  one document a later agent cannot grep, diff or summarise reliably. Two exceptions, and only
  two: (a) skill *trigger aliases* inside a `description:` frontmatter may carry non-English
  tokens, because they exist to match the user's own phrasing; (b) a quoted artefact -- a file
  name, a theorem's original wording, a user's verbatim sentence -- keeps its own language and is
  marked as a quotation. Non-English documents that already exist are converted as they are
  touched; do not leave a document bilingual, and do not add a second copy in another language.
