# Run 2027-05-21-masa-nonunit-floor

| | |
|---|---|
| opened | 2026-09-25T06:33:44+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-nonunit-field-positive-floor` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T06:38:45+08:00 |

## The question, verbatim

> FROZEN QUESTION — nonunit-field-positive-floor
id: 2027-05-21-masa-nonunit-floor
Lane: symbolic (kernel only if the inequality is reachable in Lean; declare which).

WHY: Row (HU) proved that on the declared magnitude box [0,1]^2 the unit-field bound does NOT survive a
non-unit field -- R = s_1^2 + s_1^2(1-rho^2)/eps^2 is UNBOUNDED for every rho = rho_a rho_b < 1 -- and its
own stated boundary is that a box with a POSITIVE FLOOR is not decided there (it would need a floor on the
directions as well). That residue is exactly the physically relevant case and is unclaimed.

DELIVERABLES:
(1) Declare a magnitude box with a positive floor and a directional floor: (rho_a, rho_b, delta) with
    rho_i >= rho_min > 0 and the angle between the directions bounded away from degenerate, and decide the
    exact bound on R there, or exhibit the exact datum attaining +infinity.
(2) Decide whether the separation mechanism (`D` direction-only versus a numerator quartic in the
    magnitudes) is defeated by the floor, and if so give the exact finite bound as a function of the floor.
(3) MANDATORY CONTROLS: (HU)'s unbounded family reproduced as the floor -> 0 limit; the rho_a rho_b = 1 row
    where R = s_1^2 identically; the (rho_a, rho_b) = (3/5, 1), eps = 4/5 datum with D = 16/41; and the
    rho = (1,1) slice of (HN) (grid maximum 2819041/1609441, coefficient 504/2125).
HONEST BOUNDARY: min_i rho_i <= 0 is never reported as a drop failure; a box statement is a box statement;
if the bound depends on the floor in more than one way, report each regime separately.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: on the floored box (magnitudes rho_i >= rho_min > 0, directional floor D >= delta > 0) the ratio obeys R <= s_1^2/delta because rho^2 G^2 >= 0 and D >= delta; the bound contains no rho_min and is ATTAINED exactly at the declared rational datum for M0 with delta = 18/25 (y = ((4/5,3/5,0),(4/5,-3/5,0)), G = 0, D = 18/25, R = 25/18); with delta = 0 and the magnitudes at the floor the ratio is still unbounded (R = s_1^2[1+(1-rho_min^4)/eps^2]), so the separation mechanism is defeated by the directional floor only
- the criterion discharged by: I1, I2, I3, I4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 I1,I2,I3,I4 frozen; G3 artifacts/out/FLOOR.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 I1,I2,I3,I4; G7 ar anchor --met

## What the run established

A directional floor bounds the ratio exactly by s_1^2/delta (attained, and independent of the magnitude floor), while a magnitude floor alone leaves it unbounded: the (HU) degeneration is directional, and the three-floor function is [s_1^2 - rho_min^4 gamma^2]/delta
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
