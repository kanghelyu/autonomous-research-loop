# Run 2027-05-09-masa-sharp-full-box

| | |
|---|---|
| opened | 2026-09-25T06:40:12+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-offlocus-sharp-modulus-full-box` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T06:44:08+08:00 |

## The question, verbatim

> FROZEN QUESTION — offlocus-sharp-modulus-full-box
id: 2027-05-09-masa-sharp-full-box
Lane: symbolic (kernel scope only if a Lean identity is reachable; declare which, either way).

WHY: The off-locus census and `offlocus-substitute-sharp` fixed the modulus formula but BRACKETED the
rank-3 values, and `offlocus-degree3-determinant` showed the rank-3 stratum is 11808 of the 19683 data
and that its modulus decides 10368 vs 1440. The rank-3 modulus is the largest still-undecided stratum
of the headline question, so this is the rung the campaign is missing.

DELIVERABLES:
(1) On the declared box D = {-1,0,1}^{3x3} (19683 data, field data zero) decide the maximal drop modulus
    c* for EVERY datum as an EXACT algebraic number: 0 / t/2 / sqrt(t^2-4s)/2 by rank for rank <= 2,
    and for rank 3 the value (lambda_1 - lambda_2)/2 together with its MINIMAL POLYNOMIAL (the cubic
    factor of the characteristic polynomial of M M^T).
(2) Give the exact minimum and maximum of c* over EACH rank stratum, with the extremal data named.
(3) MANDATORY CONTROLS: the rank-1 stratum's exact values; the census's rank-2 counts; the degree3 run's
    split 10368 / 1440 reproduced exactly.
HONEST BOUNDARY: if the rank-3 minimal polynomials have no closed form, give the exact polynomial plus
certified isolating intervals and say which part is a census rather than a proof. The campaign's
thm:generic line stays conditional throughout.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: on D = {-1,0,1}^{3x3} (19683 data) the maximal drop modulus c* = (lambda_1-lambda_2)/2 of M M^T is decided exactly at every datum: 0 for rank 0, t/2 for rank 1, sqrt(t^2-4s)/2 for rank 2 and the two largest roots of the integer cubic x^3-t x^2+s x-d halved for rank 3, with c* = 0 exactly at the integer tests t^2-4s = 0 or disc = t^2s^2-4s^3-4t^3d-27d^2+18tsd = 0; the census is 19683 = 1+338+7536+11808 with 1921 vanishing data (1+0+480+1440), reproducing the rank-3 split 10368/1440, and the extrema per stratum are exact with the rank-3 maximum bracketed around 1+sqrt2
- the criterion discharged by: J1, J2, J3, J4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 J1,J2,J3,J4 frozen; G3 artifacts/out/SHARP.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 J1,J2,J3,J4; G7 ar anchor --met

## What the run established

The rank-3 stratum of the drop modulus on the full {-1,0,1}^{3x3} box is decided per class as an exact algebraic number with certified isolating intervals (integer cubic + Sturm isolation), the zero-set is the exact 1440 and the box stratifies as 19683 = 1+338+7536+11808 with 1921 vanishing data; no closed form for the rank-3 roots is claimed
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
