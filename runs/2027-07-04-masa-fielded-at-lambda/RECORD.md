# Run 2027-07-04-masa-fielded-at-lambda

| | |
|---|---|
| opened | 2026-09-25T10:16:24+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-fielded-census-counts-at-lambda` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-09-25T10:22:39+08:00 |

## The question, verbatim

> FROZEN QUESTION — fielded-census-counts-at-lambda
id: 2027-07-04-masa-fielded-at-lambda
Lane: symbolic.

WHY: run 2027-06-20-masa-fielded-census (note row (JK)) delivered the exact DECISION TEST for the fielded
census, the field-free controls, and -- as its headline -- the exact datum that moves the counts (M = I, which
vanishes field-free and does not at lambda^2 = 1/2). It was declared PARTIAL for one reason only: clause (a),
the exact per-datum fielded COUNTS at lambda^2 in {1/4, 1/2, 1}, was NOT delivered. So the test exists and the
counts it was written for do not: this question applies the test that is already on record.

DELIVERABLES:
(1) Using row (JK)'s exact decision test (c* > 0 iff the maximiser is unique in the declared sense), produce
    the exact per-datum fielded COUNTS on B = {-1,0,1}^{3x3} x {lambda^2 in {1/4, 1/2, 1}}: how many data have
    c* = 0 and how many c* > 0 at EACH declared lambda, with the per-rank and per-spectrum-class splits.
(2) Name the exact data that move the counts between consecutive lambdas, with the class invariants, so a
    reader can see the mechanism rather than only the totals.
(3) MANDATORY CONTROLS: row (JK)'s field-free slice reproduced EXACTLY -- 19683 = 1 + 338 + 7536 + 11808,
    c* = 0 at 1441 = 1 + 0 + 480 + 960, positive at 18242, 40 classes, maxima 9/2, 2 sqrt3, 1 + sqrt2 (the
    superseded 1921 is the predicate with the rank-1 data removed and STILL over-counts by 480);
    row (JK)'s splitting datum at lambda^2 = 1/2 (M_a = e1 e2^T vs M_b = e1 e3^T, maxima 1 vs 3/2, moduli 0
    vs 1/2); and M = I as the datum that moves the counts.

HONEST BOUNDARY: a count on a declared box and a declared lambda grid ONLY -- say whether the counts are
grid-stable; if the counts are only decidable on a sub-box, name the sub-box rather than widening; do not
promote the numeric route's values anywhere; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **PARTIAL**
- terminal reason: the freeze's clause (a), the exact per-datum fielded counts at lambda^2 in {1/4,1/2,1}, is not delivered and is the named residue (it needs the exact critical-point set of F on P^2 x P^2); the field-free controls and the two moving datums are all reproduced exactly
- the criterion discharged by: G1, G2, G3, G4, G5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 G1,G2,G3,G4,G5 frozen; G3 artifacts/out/FCL.json; G4 ar verify verified=5 failed=0 open=0; G5 review/REVIEW.md; G6 G1,G2,G3,G4,G5; G7 ar anchor --met

## What the run established

fielded census at lambda: the field-free slice is reproduced exactly (19683 = 1+338+7536+11808, c* = 0 at 1441 = 1+0+480+960, positive at 18242, 40 classes, maxima 9/2, 2 sqrt3, 1 + sqrt2); the stale 1921 is explained as the ANY-repeat predicate minus the rank-1 data (2259 = 1441+480+338); the two datums that move the counts are verified by exact bounds; the fielded per-datum counts are the named residue
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
