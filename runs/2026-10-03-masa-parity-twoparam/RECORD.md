# Run 2026-10-03-masa-parity-twoparam

| | |
|---|---|
| opened | 2026-10-03T23:36:25+08:00 |
| agent | trae |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/andy-lyu/TRAE/masa-selection-2026-09-20/records/q3-chain-q4/trae-twoparam` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-10-03T23:59:28+08:00 |

## The question, verbatim

> continue

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **PARTIAL**
- terminal reason: Proposition C (even-n mean-domination), Corollary C' (two-parameter parity family excluded for every even n>=6) and the odd-n reduction are proved and independently audited; the odd-n slice inequality at k=w_n remains OPEN, as does the original Q3/M3 question; no manuscript change.
- the criterion discharged by: (not yet discharged)
- gates and the evidence cited for each: (to be filled in)

## What the run established

Extended the block-family route to the two-parameter parity family: proved + exactly certified the even-n mean-domination identity (three explicit components; 20/20 checks), giving exclusion of the whole family for every even n>=6 and all k; corrected the scope (violations at n=2,3,4,5 with exact witnesses, incl. an audit-found n=2 witness); reduced the odd-n case to the single slice k=w_n (C~=3n^2+12n-15 certificate); disjoint-session audit returned 'proved as written' for C, C' and the reduction.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
