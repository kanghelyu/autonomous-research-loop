# Run 2026-09-26-masa-census-kernel

| | |
|---|---|
| opened | 2026-09-26T10:54:07+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/masa-selection-2026-09-20/workspaces/census-family-kernel` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-09-26T10:54:07+08:00 |

## The question, verbatim

> Caveat 1 of the hook's SOLVED (UG-FINAL-DELIVERY section 12.3) says the kernel covers the DECLARED family and not the CENSUS family, whose operators the reading specifies as the two rank-2 spectral projections of V_int = J*(Z tensor Z). Raise the census family's operator type to kernel grade on both product MASAs with exact values on both sides of the per-operator test, and independently reproduce the census count the caveat is quoted beside. A census by computation is NOT a proof and must not be reported as one.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **PARTIAL**
- terminal reason: the operator type the reading specifies is at kernel grade and the count is independently reproduced, but the census as delivered censuses a DIFFERENT operator set, so the qualifier is discharged for the reading and not for the delivered census; the choice between them changes the count and belongs to the deliverable
- the criterion discharged by: lean/CensusFamily.lean at kernel grade (rc=0, 16 declarations, 0 sorry warnings, 0 disqualifying axioms) for the reading's two rank-2 projections; the count by independent recompute only, which is not a proof
- gates and the evidence cited for each: no engine gates (light process): the counters come from Lean's own diagnostics and a per-declaration #print axioms probe, not from a token scan; the census was recomputed by the lead in the run's own directory

## What the run established

Caveat 1 closed for the reading: (I +- Z tensor Z)/2 are projections of trace 2, distinct, pass at the all-z MASA with Phi_z = Tr = 2 and fail at the all-x MASA with Phi_x = 1 against Tr = 2, gap exactly -1. Census count independently reproduced: axis 1458 -> 878/444/136 and Box I 288 -> 100/188/0. Disclosed: the delivered census used four rank-1 projections, so the triple and this file concern different families unless that is resolved; the choice changes the count and is not the kernel file's to make.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
