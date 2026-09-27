# Run 2027-08-09-masa-sigma-locus

| | |
|---|---|
| opened | 2026-09-25T11:52:58+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-sigma-discrepancy-locus` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T11:56:40+08:00 |

## The question, verbatim

> FROZEN QUESTION — sigma-discrepancy-locus
id: 2027-08-09-masa-sigma-locus
Lane: symbolic (frozen 2026-09-25 16:35, 15H WAVE 18).
Source: residue of runs 2027-07-28-masa-indefinite (row (KH)) and 2027-08-05-masa-indefinite-wide (row (KL)).

WHY: rows (KH)/(KL) established that the two candidate scalars -- the block's larger eigenvalue sigma_jr and
its operator norm sigma_op -- differ on the delta = -1/2 slice and that the discrepancy's EXTENT is exactly
where sigma_jr = 0 against sigma_op = 2 sqrt(1+gamma^2), with 784 changed data on one box and 1659 on the
widened one. The LOCUS itself has never been written as a set, nor its relation to the box arithmetic.

DELIVERABLES:
(1) The exact locus (as a set of (gamma, delta) or in closed form) on which sigma_jr differs from sigma_op, and
    the exact count of declared data on it for BOTH boxes.
(2) The relation of that count to the box total as an exact fraction, and whether the locus is a curve, a
    slice, or a union of pieces.
(3) MANDATORY CONTROLS: reproduce 784 of 6125 and 1659 of 7750; the witness gamma=0, delta=-1/2 with corners
    1/4 and 9/4; and sigma_jr = 1/2 against sigma_op = 3/2 at that witness.

HONEST BOUNDARY: a declared box; the locus is a claim about the declared families only; report
min_i rho_i <= 0 never as a failure of the drop.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the freeze is answered at symbolic scope: with s = sqrt(1+gamma^2) the exact closed form sigma_op - sigma_jr = 2 max(0,-delta) holds for every gamma (three symbolic identities plus a datum-by-datum check on all 6875 data of both boxes), so the locus is EXACTLY the half-plane delta < 0 -- a slice, not a curve and not a union of pieces. Its exact counts are 875 of 6125 = 1/7 and 1750 of 7750 = 7/31. The recorded 784 and 1659 are PHASE-CHANGE counts (outer/inner/boundary crossing), strictly inside the locus (784 < 875, 1659 < 1750; 91 unchanged in each box), and the widened box adds exactly 875 locus data (the curve delta = -sqrt(1+gamma^2)) all of which change phase, so 1659 = 784 + 875; the row phrase sigma_jr = 0 against sigma_op = 2 sqrt(1+gamma^2) therefore describes the ADDED CURVE only, not the extent of the discrepancy. All five claims passed the battery (verified=5 failed=0 open=0)
- the criterion discharged by: C1, C2, C3, C4, C5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C5 frozen; G3 artifacts/out/SDL.json; G4 ar verify verified=5 failed=0 open=0; G5 review/REVIEW.md; G6 C1-C5; G7 ar anchor --met

## What the run established

The sigma_jr versus sigma_op discrepancy locus is exactly the half-plane delta < 0 with closed-form gap 2 max(0,-delta): 875 of 6125 (1/7) and 1750 of 7750 (7/31), a slice; the recorded 784 and 1659 are phase-change counts strictly inside the locus
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
