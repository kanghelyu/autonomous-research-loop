# Run 2027-05-31-masa-floor-attaining

| | |
|---|---|
| opened | 2026-09-25T07:02:45+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-floor-attainment-general-m` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T07:07:34+08:00 |

## The question, verbatim

> FROZEN QUESTION — floor-attainment-general-m
id: 2027-05-31-masa-floor-attaining
Lane: symbolic.

WHY: Row (HX) proved R <= s_1^2/delta on the floored box and exhibited the ATTAINING datum at M0 with
delta = 18/25, but its own stated boundary is that for a GENERAL M the attaining datum solves G = 0, one
equation in the two free rotation angles, and is NOT exhibited. That is the residue and it is unclaimed.

DELIVERABLES:
(1) For a general coupling M on a declared box, decide whether R = s_1^2/delta is attained, and exhibit the
    exact attaining datum (a rational point satisfying G = 0 with the magnitudes at the floor).
(2) If it is not always attained, give the exact condition on M for attainment (an algebraic condition in the
    singular values) and the exact datum that fails it, with its exact ratio.
(3) MANDATORY CONTROLS: (HX)'s M0 datum reproduced (y = ((4/5,3/5,0),(4/5,-3/5,0)), G = 0, D = 18/25,
    R = 25/18); the third floor |G| >= gamma and the bound [s_1^2 - rho_min^4 gamma^2]/delta; (HU)'s unbounded
    family as the delta -> 0 limit.
HONEST BOUNDARY: min_i rho_i <= 0 is never a drop failure; the directional floor is D >= delta (the
invariant quantity of the ratio), not a per-site angular floor.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: in row (HX)'s floored box the attainment of R = s_1^2/delta by a general coupling has TWO exact conditions: (i) ARITHMETIC ON THE FLOOR -- a rational attaining datum has rational a = y_a.e1, b = y_b.e1 and D = 2-(a^2+b^2), so 2 - delta must be a sum of two rational squares (necessary; delta = 18/25 passes via 32/25 = (4/5)^2+(4/5)^2 and delta = 1/2 fails since 6 is not a sum of two integer squares); (ii) ON THE COUPLING -- with y_a fixed, G = y_b.(M^T y_a) is LINEAR, so the admissible y_b lie on the rational line {v : v.e1 = b, v.alpha = 0} with alpha = M^T y_a, and the unit condition is a quadratic whose rational roots are decided exactly by an integer square test on its discriminant. The construction reproduces (HX)'s M0 datum and its sign variant at delta = 18/25 (G = 0, D = 18/25, R = 25/18 = s_1^2/delta) and over the declared rational-frame couplings 44 candidates pass the arithmetic test and NONE admits a rational unit point, so attainment is arithmetic rather than automatic and not a grid search; the failing datum y_a = y_b = (4/5,3/5,0) at M0 is admissible (D = 18/25 = delta) with G = 24/25, giving R = 589/450 < 25/18 exactly
- the criterion discharged by: N1, N2, N3, N4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 N1,N2,N3,N4 frozen; G3 artifacts/out/FLOORATTAIN.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 N1,N2,N3,N4; G7 ar anchor --met

## What the run established

The general-M attainment of the floored bound is decided by an arithmetic condition on the floor (2 - delta a sum of two rational squares) and an exact rational-square test on the coupling once the first direction is fixed; (HX)'s M0 datum is reproduced by the construction while the declared rational-frame couplings miss it, and the failing datum with its exact ratio 589/450 is exhibited
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
