# Archiving a run: the ledger, and the Obsidian mirror

The ledger is the engine's own record (`workflow/ledgers.md`). This file describes the **second
reader** an authorized mirror may serve: the human and the next run. The workspace ledger
remains authoritative; a vault is optional.

## The rule

Refresh an Obsidian mirror only when current scope authorizes that export and its destination.
It is not a research acceptance/closeout prerequisite. One integrator owns regeneration; other
workers keep their receipts in the campaign. The following command is an optional example:

```sh
python3 "$WS/scripts/archive_to_obsidian.py"
# vault location (default shown; override with ARL_OBSIDIAN)
#   ~/Documents/Obsidian Vault/ARL-research-run-log/
```

The script reads the ledger (`runs/<id>/RECORD.md`, `retro/<id>.md`, `registry.jsonl`,
`ISSUES.md`) and **regenerates** the vault. It never edits the ledger, never touches a gate, and
never changes a verdict: it is a mirror, not a channel.

## What the vault contains

| file | contents | who reads it |
|---|---|---|
| `ARL-run-log-index.md` | index: run x terminal state x verified count x link | the human |
| `runs/<run-id>.md` | one note per run, carrying its retrospective | the human, and the next scoping agent |
| `lessons-and-library-facts.md` | cross-run lessons: library facts, engine conventions, methodology | relevant Lean work, using current source bindings |
| `engine-issue-ledger.md` | the issue ledger, for the weekly job | the weekly job |

## Where a lesson goes

- **Library or tactic fact** (a Mathlib name, a tactic behaviour, a representation choice) →
  `workflow/lessons.md` in this repository, which the archive script renders into the vault.
  These are facts about the tools; they belong with the workflow, not with one run.
- **Engine or workflow finding** (a false verdict, a gate that can fire on a placeholder) → the
  issue ledger, `python3 "$WS/scripts/ledger.py" issue`; `workflow/retrospective.md` separates
  authorized workflow amendments from isolated engine maintenance.
- **Question-layer finding** (the mathematics itself) → the run's own `review/REVIEW.md` and its
  retrospective.

## Why a second archive at all

The ledger is written for the engine: machine-generated, complete, and unreadable in one sitting.
The vault is written for a person deciding what to do next, and for the next run's SCOPE, which
must not re-learn a library fact that two earlier runs paid for. The index answers "what has this
workspace proved?", the lessons note answers "what do I already know about this toolchain?".

Neither archive nor ledger index certifies a theorem. Preserve the battery's machine verdict
and exact scope alongside independent semantic, source-applicability and physical assessments.
