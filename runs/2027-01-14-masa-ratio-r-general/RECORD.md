# Run 2027-01-14-masa-ratio-r-general

| | |
|---|---|
| opened | 2026-09-24T18:09:40+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-ratio-R-general` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T18:14:03+08:00 |

## The question, verbatim

> Row (CR) (run `ar-run-masa-kappa-half-sharpness`) proves that against row (BX)'s shape `kappa(d_a+d_b)` the optimal constant at a datum is `kappa* = (|c_T|/2) R` with `R = 2|D_a D_b|/(D_a^2 + D_b^2)`, that the half is the optimal UNIFORM constant, and that `R = 2k/(1+k^2)` on `D_b = k D_a`. Give the exact `R` for a GENERAL rank-one two-site term (not merely the diagonal displacement cone) and, if possible, for a general two-site term: i.e. the exact optimal constant at a maximiser as a function of the term and of the maximiser's admissible displacement cone. Then decide whether the infimum of `R` over admissible cones is attained and give its exact value.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: four kernel claims verified and the channel decides the infimum exactly; the run generalises R to rank-one and general two-site terms and answers the attainment question (infimum 0, not attained)
- the criterion discharged by: S1, S2, S3, S4 (kernel scope); the infimum decision is exact arithmetic
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 S1..S4 frozen; G3 artifacts/out/RRR.json; G4 ar verify; G5 review/REVIEW.md; G6 S1..S4; G7 ar anchor --met

## What the run established

R = 2|D_a D_b|/(D_a^2+D_b^2) is term-independent for a rank-one two-site term (only the pairings change meaning) and operator-norm-bounded for a general one; R <= 1 with equality exactly at |D_a| = |D_b|, and the infimum over the admissible cones is 0 and is NOT attained (R(k) = 2k/(1+k^2) > 0 everywhere, with the extreme declared cones at 1/1000 and 1/10000)
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
