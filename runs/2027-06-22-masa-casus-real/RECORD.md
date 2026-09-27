# Run 2027-06-22-masa-casus-real

| | |
|---|---|
| opened | 2026-09-25T08:18:19+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-casus-irreducibilis-real-form` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T08:21:56+08:00 |

## The question, verbatim

> FROZEN QUESTION — casus-irreducibilis-real-form
id: 2027-06-22-masa-casus-real
Lane: symbolic.

WHY: run 2027-06-15-masa-rank3-radical (note row (IV)) decided that every rank-3 class with c* > 0 has
delta = 2c* = lambda_1 - lambda_2 radical over Q, with explicit towers, BUT that only 7 of the 12 admit a REAL
radical expression -- the other 5 being blocked by casus irreducibilis, certified by three real roots and
-(cubic discriminant)/27 < 0. Its own stated boundary is that solvability constrains c* as an algebraic
number and says nothing more. The natural completion is to say what the 5 casus values ARE, since "no real
radical expression" is a statement about a FORM, not about the number.

DELIVERABLES:
(1) For each of the 5 casus classes, give an exact REAL description of delta that is not a nested radical --
    e.g. a trigonometric closed form cos(3 theta) = c, or a Chebyshev/continued-fraction form, or the exact
    certificate that no real expression of a declared class of formulase exists.
(2) Give the exact MODULUS c* = delta/2 for those classes as a real algebraic number with certified isolating
    intervals, so a reader has the numerical value even where the closed form is impossible.
(3) MANDATORY CONTROLS: row (IV)'s uniform certificate reproduced (irreducible, three real roots, Cardano
    resolvent discriminant q^2 + 4p^3/27 = -(cubic discriminant)/27 < 0); the 7 real-radical classes and the
    5 casus classes reproduced as a split of 12; and (7,7,1) reproduced as delta = 2 + 2 sqrt2, x^2 - 4x - 4.

HONEST BOUNDARY: the box is D with zero field data and the rank-3 stratum only; a real description is NOT a
radical expression, so do not claim radicals for the casus classes and do not claim impossibility for a class
of formula you did not rule out -- say which family you ruled out; state which computer-algebra facts you
rely on; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the five casus values are given exact real trigonometric descriptions with their branches matched by exact interval containment and certified by the triple-angle identity, and their moduli with certified rational intervals; 3 of 4 claims verified and K4 triaged for a claim-wiring defect (a control identity combined with a params/columns recompute)
- the criterion discharged by: K1, K2, K3 (symbolic scope, verified); K4 triaged (wiring)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 K1,K2,K3,K4 frozen; G3 artifacts/out/CS.json; G4 K1-K3 verified 3/4, K4 triaged; G5 review/REVIEW.md; G6 K1,K2,K3; G7 ar anchor --met

## What the run established

of the twelve positive rank-3 classes on D = {-1,0,1}^{3x3}, seven admit a real radical expression for delta = 2c* (two rational, five quadratic) and five are casus -- (5,6,1), (6,5,1), (6,9,1) through their cyclic cubics and (7,11,1), (8,16,4) through y^3 - 32y^2 + 256y - 592 in y = delta^2; each casus value is given exactly and really by Viete's trigonometric solution delta = 2A cos(theta_0 + 2 pi k/3) with A = sqrt(-p/3), cos 3 theta_0 = c = -q/(2A^3): A = sqrt21/3 and c = -3sqrt21/14 (branch z0) for (5,6,1), A = sqrt7 and c = -sqrt7/14 (z0) for (6,5,1), A = sqrt3 and c = -sqrt3/2 (z2) for (6,9,1), and A = 16/3 and c = 487/512 (branches z2 and z1) for the two sextic classes; the branch is fixed by exact interval containment, the order z0 > z2 > z1 is forced by |c| < 1 which is equivalent to disc > 0, the certificate is the triple-angle identity, and the real form reproduces delta with zero agreement error at 40 digits; the moduli c* = delta/2 are given with certified rational isolating intervals, e.g. (5,6,1) c* in [9883261939/11682194472, 98350622/116252215]; the (7,7,1) control reproduces delta = 2 + 2 sqrt2 with x^2 - 4x - 4 and the rational control (6,9,4) delta = 3
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
