# Retrospective: run 2027-07-19-masa-cubic-field

- run closed: 2026-09-25 (forced, by the orchestrator)
- terminal state: ABANDONED-SCAFFOLD — never entered its first phase
- written by: the orchestrator (the run's own writer died in the runtime reset)

## 1. What the run established

Nothing. The directory is a launcher-created scaffold: `phases_visited 0`, `phase_attempts` all zero, and every
record file 0 bytes. There is no claim, no artifact and no finding.

## 2. Where the workflow cost time

The cost was not in the run but around it: the marker sat in `CLAIMED` for many ticks, invisible to the lanes'
OPEN scans, and was passed over three times while the orchestrator asked for it in messages that arrived after
the lanes had already claimed. Two orchestrator ticks were spent on that, not on mathematics.

## 3. What the run got wrong

The question itself was fine. What went wrong is a **record** failure: a marker that claims a run nobody is
running is a falsehood, and it stayed one for hours because the orchestrator's first two escalations were
messages rather than state changes.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| a scaffold whose marker sits in CLAIMED is invisible to the lane loop | process | yes — renamed then retired, with the reason recorded here and in CASCADE-QUEUE.md |
| a retired question leaves an open ledger entry under its old name | record | yes — this file plus the `close --force --reason` event |

## 5. The one thing a later reader should take from it

A run that never entered `SCOPE` has nothing to protect, so it can be closed decisively; the only real cost is
the ledger entry, and that is discharged by stating the absence here rather than by leaving the checker to guess.
