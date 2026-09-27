# Run 2027-06-07-masa-rank-monotone

| | |
|---|---|
| opened | 2026-09-25T07:13:00+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-rank-stratum-monotonicity` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T07:19:23+08:00 |

## The question, verbatim

> FROZEN QUESTION — rank-stratum-monotonicity
id: 2027-06-07-masa-rank-monotone
Lane: symbolic.

WHY: Three rows now give per-stratum maxima on D = {-1,0,1}^{3x3}: rank 1 the rational t/2 in [1/2, 9/2],
rank 2 the surd sqrt(u)/2 with u <= 48 (at most 2 sqrt3), rank 3 exactly 1 + sqrt2 (row (ID)). These are
NOT monotone in rank -- rank 2 exceeds rank 3 -- and row (ID) explicitly warns that its 1 + sqrt2 is not the
box-wide maximum. Nobody has explained or decided that ordering.

DELIVERABLES:
(1) Decide the exact ordering of the per-stratum maxima, with each stratum's exact value, its minimising and
    maximising data, and the data counts -- and prove the ordering rather than comparing three numbers.
(2) Decide whether the ordering is a property of the box D (the integer entries) or of the stratum
    definitions; if a different box reverses it, give the exact datum and the box.
(3) MANDATORY CONTROLS: (ID)'s 1 + sqrt2 on (7,7,1); the rank-2 bound 2 sqrt3 with u <= 48; the rank-1
    range [1/2, 9/2]; the strata counts 1/338/7536/11808 and c* = 0 at 1921 = 1 + 0 + 480 + 1440.
HONEST BOUNDARY: a box statement is a box statement; min_i rho_i <= 0 is never reported as a drop failure;
do not infer a general law from three extremal values.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the per-stratum extrema of c* on D are decided exactly, the ordering rank 1 > rank 2 > rank 3 is decided by exact inequalities, the ordering is shown to be a box property (it reverses on the declared sub-box D0), the mandatory controls reproduce, and the campaign's vanishing count is corrected from 1921 to 1441 with the 480 over-counted data named class by class
- the criterion discharged by: R1, R2, R3, R4, R5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 R1..R5 frozen; G3 artifacts/out/RANK_MONOTONE.json; G4 ar verify verified=5 failed=0; G5 review/REVIEW.md; G6 R1..R5; G7 ar anchor --met (derived)

## What the run established

On D={-1,0,1}^{3x3} the per-stratum maxima of c* are 9/2 (rank 1) > 2 sqrt3 (rank 2) > 1+sqrt2 (rank 3), proved by exact inequalities; the ordering is a property of the box (on the sub-box 'at least one zero entry' the rank-1 maximum drops to 3 and the order reverses); and the vanishing count is 1441 = 1+0+480+960, not 1921.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
