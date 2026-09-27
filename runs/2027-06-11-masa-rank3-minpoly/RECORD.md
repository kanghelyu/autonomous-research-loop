# Run 2027-06-11-masa-rank3-minpoly

| | |
|---|---|
| opened | 2026-09-25T07:38:38+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-rank3-minimal-polynomials` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T07:41:51+08:00 |

## The question, verbatim

> FROZEN QUESTION — rank3-minimal-polynomials
id: 2027-06-11-masa-rank3-minpoly
Lane: symbolic.

WHY: run 2027-05-09-masa-sharp-full-box (row (HZ)) decided every rank-3 c* as an exact algebraic number,
but with CERTIFIED ISOLATING INTERVALS only, and it explicitly did NOT claim a closed form; row (ID) then
replaced one bracket by the exact value 1 + sqrt2 on the class (7,7,1), whose minimal polynomial is
x^2 - 2x - 1. So the shape of the rank-3 answer -- which minimal polynomials occur, and of what degree and
Galois type -- is recorded nowhere. This is the natural completion of the rank stratification and it is
purely exact (the cubic is an INTEGER cubic, so no interval arithmetic is needed at all).

DELIVERABLES:
(1) For every rank-3 class with c* > 0 on D = {-1,0,1}^{3x3} (state how many there are), give the MINIMAL
    POLYNOMIAL of c* itself -- after clearing the 1/2 factor that (HZ) names -- together with its degree and
    Galois type; or, for a declared class, name the exact obstruction to a radical expression.
(2) Present the result as a table keyed by the class invariants (t, s, d) with the data count of each class,
    so the total can be checked against the rank-3 stratum's 11808 data.
(3) MANDATORY CONTROLS: 1 + sqrt2 on the class (7,7,1) with minimal polynomial x^2 - 2x - 1, and the
    census's own isolating intervals reproduced from the integer cubic; the strata counts 1/338/7536/11808.

HONEST BOUNDARY: the box is D with zero field data, and the rank-3 stratum only; a minimal polynomial is a
statement about c* as an algebraic number, NOT a closed form and NOT a claim about the extremal datum's
rationality; name classes by the artifact's own key, never by a class polynomial alone (the erratum on
2027-05-09-masa-sharp-full-box asked for exactly this guard); thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the rank-3 stratum's minimal polynomials are decided exactly: 16 classes and 11808 data with 12 positive-c* classes, the minimal polynomial of 2c* having degrees 1/2/3/6 at 6/5/3/2 classes with Galois types S3 and C3, and the (7,7,1) control reproduced
- the criterion discharged by: W1, W2, W3, W4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 W1,W2,W3,W4 frozen; G3 artifacts/out/R3.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 W1,W2,W3,W4; G7 ar anchor --met

## What the run established

the rank-3 stratum of D = {-1,0,1}^{3x3} is 11808 data in exactly 16 classes (t,s,d) with 12 having c* > 0; the minimal polynomial of 2c* = lambda_1 - lambda_2 has degree 1 for 6 classes (four with delta = 0), 2 for 5, 3 for 3 (type C3) and 6 for 2 (type S3); the class (7,7,1) gives delta = 2 + 2 sqrt2 with minimal polynomial x^2 - 4x - 4, i.e. c* = 1 + sqrt2 with x^2 - 2x - 1, reproducing row (ID); the strata counts 1/338/7536/11808 are recomputed from the matrices; everything is exact integer algebra with the difference factor selected by an exact rational interval test
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
