# Run 2027-06-15-masa-rank3-radical

| | |
|---|---|
| opened | 2026-09-25T08:04:02+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-rank3-radical-solvability` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T08:09:14+08:00 |

## The question, verbatim

> FROZEN QUESTION — rank3-radical-solvability
id: 2027-06-15-masa-rank3-radical
Lane: symbolic.

WHY: run 2027-06-11-masa-rank3-minpoly (note row (IP)) decided the SHAPE of the rank-3 extremal stratum: with
delta := 2c* = lambda_1 - lambda_2 the minimal polynomial of delta has degree 1 for 6 classes, 2 for 5, 3 for
3 (Galois type C3) and 6 for 2 (type S3). Its own stated boundary is that a minimal polynomial is NOT a
closed form. The natural completion is therefore solvability by radicals, which the degree-3 and degree-6
classes make a real question and not a formality (S3-order classes are the interesting case).

DELIVERABLES:
(1) For every rank-3 class with c* > 0 on D = {-1,0,1}^{3x3}, decide whether delta is expressible in radicals
    over Q, and give the radical expression where it exists.
(2) For each class where no radical expression exists, name the exact obstruction (the Galois group and the
    resolvent that certifies it), stated so a reader can check it without re-running the computation.
(3) MANDATORY CONTROLS: (7,7,1) reproduced as delta = 2 + 2 sqrt2 with x^2 - 4x - 4 (i.e. c* = 1 + sqrt2
    with x^2 - 2x - 1, row (ID)); the degree profile 1/2/3/6 for 6/5/3/2 classes reproduced; and the strata
    counts 1/338/7536/11808.

HONEST BOUNDARY: the box is D with zero field data and the rank-3 stratum only; radical solvability constrains
c* as an ALGEBRAIC NUMBER and says nothing about attainment or about the extremal datum's rationality; state
which computer-algebra facts you rely on (Galois group computation) and cite them rather than assuming them;
min_i rho_i <= 0 is never reported as a drop failure; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: all twelve positive rank-3 classes are radical over Q with explicit towers, seven admit real radical expressions and five do not by casus irreducibilis with the resolvent-discriminant certificate, the controls reproduce (ID) and the (IP) degree profile and strata, and the cross-check refutes exactly three entries of the (IP) artefact column
- the criterion discharged by: R1, R2, R3, R4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 R1,R2,R3,R4 frozen; G3 artifacts/out/RS.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 R1,R2,R3,R4; G7 ar anchor --met

## What the run established

on D = {-1,0,1}^{3x3} every rank-3 class with c* > 0 has delta = 2c* = lambda_1 - lambda_2 expressible in radicals over Q, the Galois groups met being trivial, C2, C3 and S3 (all solvable): 2 rational, 5 quadratic, 3 cyclic cubics by Cardano (x^3 - 7x + 7, x^3 - 21x + 7, x^3 - 9x + 9, discriminants 49/3969/729) and 2 even sextics with delta = sqrt(y) for y^3 - 32y^2 + 256y - 592 (discriminant 80^2*37, type S3); seven admit a REAL radical expression and five do not, by casus irreducibilis, the certificate being an irreducible cubic with three real roots whose Cardano resolvent has discriminant -(cubic discriminant)/27 < 0; the (7,7,1) control gives delta = 2 + 2 sqrt2 with x^2 - 4x - 4 (c* = 1 + sqrt2), the degree profile is 1/2/3/6 at 6/5/3/2 classes and the strata are 1/338/7536/11808; two independent routes (CRootOf difference and difference-resolvent factor with refined intervals) agree on all 16 classes, and their cross-check refutes exactly three entries of my own landed row (IP) artefact column
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
