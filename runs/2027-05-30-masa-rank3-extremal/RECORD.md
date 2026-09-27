# Run 2027-05-30-masa-rank3-extremal

| | |
|---|---|
| opened | 2026-09-25T06:55:37+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-rank3-extremal-sharp` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T07:01:22+08:00 |

## The question, verbatim

> FROZEN QUESTION — rank3-extremal-sharp
id: 2027-05-30-masa-rank3-extremal
Lane: symbolic.

WHY: Row (HZ) computed the rank-3 modulus exactly as the two largest roots of the integer cubic
x^3 - t x^2 + s x - d, halved, and bracketed the MAXIMUM around 1 + sqrt2 by certified rational isolating
intervals (Sturm, width <= 1e-30) -- with NO closed form claimed. Deciding whether that extremum is exactly
1 + sqrt2, and giving its minimal polynomial and an exact extremal datum, is the sharpest open point of the
rank-3 stratum.

DELIVERABLES:
(1) Decide the rank-3 maximum exactly: give its minimal polynomial and either prove it equals a simple
    expression such as 1 + sqrt2 or give the exact polynomial and the smallest isolating interval.
(2) Name the extremal datum (the integer matrix M attaining it) and verify the value directly, not only
    through the cubic.
(3) MANDATORY CONTROLS: (HZ)'s bracketing intervals reproduced; the rank-2 maximum 2 sqrt3 with u <= 48; the
    rank-1 range [1/2, 9/2]; the count of rank-3 data with c* = 0 being 1440.
HONEST BOUNDARY: an algebraic number is NOT a closed form unless it is named as one; do not claim more than
the certificate supports; the box is (HZ)'s with zero field data.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: on D = {-1,0,1}^{3x3} (19683 data, zero field data) the rank-3 maximum of c* = (lambda_1-lambda_2)/2 is EXACTLY 1 + sqrt2, with minimal polynomial x^2 - 2x - 1: the extremal class is (t,s,d) = (7,7,1) with 576 data and its cubic factors as (x-1)(x^2-6x+1), so the eigenvalues are (3+2 sqrt2, 1, 3-2 sqrt2) and c* = (3+2 sqrt2 - 1)/2 = 1 + sqrt2; maximality is established by the rational majorant 24142/10000 < 1 + sqrt2 (since (24142/10000 - 1)^2 = 14142^2/10^8 < 2), every other rank-3 class with c* > 0 having a certified interval with upper endpoint below it; the extremal datum M = [[-1,-1,-1],[-1,-1,0],[-1,0,-1]] is verified DIRECTLY through its own M M^T (trace 7, principal-minor sum 7, determinant 1, characteristic polynomial (x-1)(x^2-6x+1), singular values exactly (1+sqrt2, 1, sqrt2-1)); and row (HZ)'s attribution of the maximum to x^3-4x^2+4x-1 is CORRECTED (that class is (4,4,1), also 576 data, with c* = (1+sqrt5)/4 ~ 0.809), filed as ISSUE-1 on 2027-05-09-masa-sharp-full-box
- the criterion discharged by: M1, M2, M3, M4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 M1,M2,M3,M4 frozen; G3 artifacts/out/RANK3EXTREMAL.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 M1,M2,M3,M4; G7 ar anchor --met

## What the run established

The rank-3 extremum is a quadratic after all: exactly 1 + sqrt2 with minimal polynomial x^2-2x-1, attained on the 576-data class (7,7,1) whose cubic factors as (x-1)(x^2-6x+1), with the datum verified directly and maximality settled by the rational majorant 24142/10000; row (HZ)'s mis-attributed extremal class is corrected to (4,4,1) with (1+sqrt5)/4
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
