# Run 2027-06-20-masa-fielded-census

| | |
|---|---|
| opened | 2026-09-25T08:44:29+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-fielded-census-counts` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-09-25T09:06:32+08:00 |

## The question, verbatim

> FROZEN QUESTION — fielded-census-counts
id: 2027-06-20-masa-fielded-census
Lane: symbolic.

WHY: run 2027-05-29-masa-census-field (note row (IW)) was declared PARTIAL for exactly one reason: the
freeze's deliverable (1), the fielded census COUNTS, was not delivered and was named as the residue, while
its four verified claims did deliver the canonical form, the M0 slice and the headline splitting datum. So
this question is not a widening -- it is the undelivered half of a question already on the books, and it is
the last thing standing between the fielded box and a decided census.

DELIVERABLES:
(1) On the declared box B = {-1,0,1}^{3x3} x {lambda^2 in {0,1/4,1/2,1}} with the uniform field
    h = lambda e_z on both sites, give the exact census: how many data have c* = 0, how many c* > 0, and the
    per-rank and per-spectrum-class splits, at EACH declared lambda.
(2) State whether the fielded vanishing set is still decidable by an integer/algebraic test, and give it;
    name any lambda at which the counts change, with the exact datum that changes them.
(3) MANDATORY CONTROLS: row (IW)'s lambda -> 0 slice reproduced EXACTLY -- 19683 = 1 + 338 + 7536 + 11808,
    c* = 0 at 1441 = 1 + 0 + 480 + 960 and positive at 18242, with the vanish test lambda_1 = lambda_2 (top
    two) via gcd(P,P'). NOTE: the superseded numeral 1921 is WRONG; reproducing it is a FAILED control, not
    a pass. Also reproduce row (IW)'s splitting datum (M_a = e1 e2^T vs M_b = e1 e3^T at lambda^2 = 1/2,
    maxima 1 vs 3/2, c*_a = 0 vs c*_b = 1/2) and its M0 slice c* = max(0, lambda^2 - 1/2).

HONEST BOUNDARY: a census on the declared box and the declared lambda grid ONLY -- the grid is finite, so say
whether the counts are grid-stable; if the census is only decidable on a sub-box, name the sub-box rather
than widening the claim; min_i rho_i <= 0 is never reported as a drop failure; thm:generic stays conditional
on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **PARTIAL**
- terminal reason: 5/5 claims verified at symbolic scope (verified=5 failed=0), but the frozen criterion's clause (a) -- the exact per-datum fielded census counts at lambda^2 in {1/4,1/2,1} -- is not delivered: the exact decision test is stated and validated, and the numeric probe's 96/264/288 are fenced off as a declared candidate. The residue is the exact critical-point set of F on P^2 x P^2.
- the criterion discharged by: W1, W2, W3, W4, W5 (symbolic scope): the lambda -> 0 control in integer arithmetic (1441 = 1+0+480+960, and the stale 1921 located at 2259 - 338), the M0 slice max(1,2 lambda^2) with c* = max(0, lambda^2 - 1/2), the splitting datum (maxima 1 vs 3/2, c* 0 vs 1/2), the M = I datum at which the fielded counts move, and the exact decision test c* > 0 iff the maximiser is unique in P^2 x P^2 and the second variation is negative definite, validated exactly on the field-free slice
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 W1--W5 frozen; G3 artifacts/out/FIELDED_CENSUS.json; G4 ar verify 5/5; G5 review/REVIEW.md; G6 W1--W5; G7 NOT discharged (the exact per-datum fielded counts are the named residue)

## What the run established

The fielded c* = 0 set is decided exactly by uniqueness of the maximiser on P^2 x P^2 plus negative definiteness of the second variation; M = I is the exact datum at which the fielded counts move away from the field-free 1441, and the exact counts at lambda^2 > 0 remain the named residue.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
