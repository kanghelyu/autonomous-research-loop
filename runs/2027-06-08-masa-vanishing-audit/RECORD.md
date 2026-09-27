# Run 2027-06-08-masa-vanishing-audit

| | |
|---|---|
| opened | 2026-09-25T07:35:05+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-vanishing-count-vline-audit` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T07:37:56+08:00 |

## The question, verbatim

> FROZEN QUESTION — vanishing-count-vline-audit
id: 2027-06-08-masa-vanishing-audit
Lane: symbolic (trust/V-line).

WHY: this is the direct residue of the session's FIRST erratum. Row (HZ) recorded the census vanishing
count as 1921 = 1 + 0 + 480 + 1440, and run 2027-06-07-masa-rank-monotone (row (II)) showed the exact count
is 1441 = 1 + 0 + 480 + 960: c* = (lambda_1 - lambda_2)/2 vanishes iff the TOP TWO eigenvalues of M M^T
coincide, whereas the earlier census used "the cubic has a repeated root" (discriminant = 0) as the test,
which also fires when the repeated root is the SMALLEST. The corrected count is confirmed twice by that run
(exact classes and an independent numerical eigen-decomposition), but NO INDEPENDENT LINE has recomputed it
from the definitions, and the same discriminant-style predicate may have been used by other recorded counts
in the note. That is exactly what a V-line audit is for.

DELIVERABLES:
(1) Recompute, FROM THE DEFINITIONS and importing NO audited run's script or artifact, every count on
    D = {-1,0,1}^{3x3} that the note records via a discriminant-style or eigenvalue-style test -- at minimum
    the vanishing count, the positive count, the per-rank split 1/338/7536/11808, and the per-class
    histogram -- and state the corrected numerals with the value each is correcting.
(2) For each count, give the exact per-class certificate: the test used, the class representatives, and the
    count of data in each class, so a reader can check the arithmetic without re-running anything.
(3) MANDATORY CONTROLS: reproduce 1441 = 1 + 0 + 480 + 960 and 18242 positive; reproduce the two
    over-counted classes (t,s,d) = (8,20,16) (288 data, eigenvalues 4,2,2, c* = 1) and (6,9,4) (192 data,
    eigenvalues 4,1,1, c* = 3/2); and confirm that size x classes sums to 19683 for the corrected histogram.

HONEST BOUNDARY: the box is D with zero field data; this is an audit of RECORDED NUMERALS, not a new
theorem -- where a numeral cannot be recomputed from the definitions, say so rather than guessing; report
min_i rho_i <= 0 never as a drop failure; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: an independent line recomputes the box counts from the definitions: vanishing 1441 = 1+0+480+960 and positive 18242 are confirmed, and the discriminant test is pinned to 1921 with the rank-one data excluded and 2259 with them included
- the criterion discharged by: V1, V2, V3, V4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 V1,V2,V3,V4 frozen; G3 artifacts/out/VA.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 V1,V2,V3,V4; G7 ar anchor --met

## What the run established

independent recomputation from the definitions confirms the corrected vanishing count 1441 = 1+0+480+960 (correcting row (HZ) 1921) and the positive count 18242 (correcting 17762); the audited discriminant-style test gives 2259 over the whole box because it also fires on all 338 rank-one data whose repeated root is the smallest (pattern (sigma^2,0,0)), and gives exactly 1921 once those are excluded; the rank split 1/338/7536/11808 and the two named over-counted classes (8,20,16) with 288 data and (6,9,4) with 192 data are verified exactly, with the histogram summing to 19683
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
