# Run 2026-09-26-masa-window-instruments

| | |
|---|---|
| opened | 2026-09-26T02:39:57+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/masa-selection-2026-09-20/lwp/window-instruments` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-09-26T02:39:58+08:00 |

## The question, verbatim

> Do the window's two invariant-checking instruments, tooling/tick.sh and tooling/night15h.py, agree on the note-row/DONE offset, and if they do not, which reading is true?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **PARTIAL**
- terminal reason: F-1 is established and quantified from the disk; F-2 is established; the repair of tick.sh is deliberately not applied because it is another session's file
- the criterion discharged by: night-window ticking session
- gates and the evidence cited for each: none (instrument review, no engine gates)

## What the run established

Two non-mathematical instrument findings from the 15-hour window, each with the false verdict it would produce.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
