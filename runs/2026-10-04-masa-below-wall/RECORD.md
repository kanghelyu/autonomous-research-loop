# Run 2026-10-04-masa-below-wall

| | |
|---|---|
| opened | 2026-10-04T00:54:43+08:00 |
| agent | trae |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/andy-lyu/TRAE/masa-selection-2026-09-20/records/q3-chain-q4/trae-below-wall` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-10-04T01:20:20+08:00 |

## The question, verbatim

> Use Skill: autonomous-research-loop continue researching according to plan

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **PARTIAL**
- terminal reason: (not yet fixed)
- the criterion discharged by: Below-wall reduction: E convex in k and E(0)<=A_n, so the k<=w_n branch is equivalent to the single slice E(.,w_n)<=A_n; plus an exact n=7 wall-contact witness
- gates and the evidence cited for each: exact symbolic identities + exact rational samples (SymPy/Fraction); sharpness by rational radical bounds; independent disjoint-session audit A/C/D proved as written, B proved with a 3D notation defect (corrected); finite n>=14 search is calibration only

## What the run established

Proved the below-wall reduction (convexity in k; E(0)<=P^2(3-2/n)<=A_n) and exhibited an exact n=7 configuration with E(w_7)>A_7; audit extended wall contact to odd n=9,11,13 and found no n>=14 contact. General wall slice for n>=14 remains OPEN; Q3/M3 unchanged.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
