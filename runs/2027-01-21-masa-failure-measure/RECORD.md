# Run 2027-01-21-masa-failure-measure

| | |
|---|---|
| opened | 2026-09-24T17:48:53+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-failure-set-measure` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T17:53:35+08:00 |

## The question, verbatim

> Row (BY) proves the failure set `{P > 0}` has non-empty interior, giving `P >= 133/20 > 0` on the rational square `|alpha-1| <= 1/10`, `|beta-3| <= 1/10`. Quantify it: on a declared box in the interaction data, give the exact Lebesgue measure (or the exact rational bounds on it) of the failure set `{min_i rho_i <= 0}` and of its complement, for both the `kappa = 1/2` family (`{P >= 0}`) and the general-coupling locus (`{E <= 0}` of rows (BV)/(CL)). State the box, the exact measure or bounds, and the exact method; a negative result (the measure is not rational or not computable on the box) must be stated with the obstruction named.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertions (F1,F2,F3) passed every verification channel at symbolic strength; both failure measures are quantified on a declared box: the kappa = 1/2 area is exact in Q(sqrt 1201), and the general-coupling measure is computed as an algebraic number of degree 4 with exact rational bounds and is NOT rational, with the obstruction named
- the criterion discharged by: F1, F2, F3 (symbolic scope; exact-rational channel scripts/fsm_check.py)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 F1,F2,F3 frozen; G3 artifacts/out/FSM.json; G4 ar verify 3/3 verified at symbolic; G5 review/REVIEW.md; G6 F1,F2,F3; G7 ar anchor --met

## What the run established

On the declared box B = [0,2]x[0,10] (area 20): the kappa = 1/2 failure set {P >= 0} is the cone beta >= lambda_+ alpha with lambda_+ = (25+sqrt(1201))/24, so lambda({P >= 0} INTERSECT B) = 20 - 2 lambda_+ = 215/12 - sqrt(1201)/12 = 15.028712... and its complement is 25/12 + sqrt(1201)/12 = 4.971287..., summing to 20 exactly (row (BY)'s square of area 1/25 lies inside the failure set); the general-coupling locus {E <= 0} at J = C is the union of the cones {beta <= t1 alpha} and {beta >= t2 alpha} with t1,t2 the positive real roots of f = 144t^4+168t^3-271t^2-168t+144, so its complement on B is the wedge of area 2(t2-t1) and the failure area is 20 - 2(t2-t1), with exact rational bounds [24297/1258, 66928/3465] = [19.313990, 19.315440] from the isolating intervals t1 in [41/68,38/63] and t2 in [52/55,35/37]; and the measure is NOT rational -- it is algebraic of degree 4, the obstruction being the irreducibility of f over Q together with gcd(f(t), f(t+q)) = 1 for rational q != 0
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
