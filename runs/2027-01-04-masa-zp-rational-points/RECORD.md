# Run 2027-01-04-masa-zp-rational-points

| | |
|---|---|
| opened | 2026-09-24T17:36:31+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-zP-rational-points` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T17:42:18+08:00 |

## The question, verbatim

> Row (BY) (run `ar-run-masa-thinness-exact-reading`) proves that `Z(P)` is the union of the two distinct irrational lines `beta = ((25 +- sqrt 1201)/24) alpha` and that `(0,0)` is the ONLY rational point of `Z(P)`, with the exact empty-interior witness `P(eps,0) = -12 eps^2 < 0 < 12 eps^2 = P(0,eps)`. Prove the rational-point statement in KERNEL scope (not merely by the rational-root argument of a degree-2 form), and extend it: for the general-coupling locus `Z(Phi)` of rows (BT)/(BV), give the exact set of rational points (or prove that it is contained in an explicitly named proper algebraic subset). State exactly what is kernel and what is exact-arithmetic evidence.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the rational-point statement for the degree-2 form of row (BY) was decided exactly by three agreeing routes and the general eliminant was decided as a product of three factors whose rational points on the declared model are exactly the union of the three named hyperplanes, with the kernel conjunct explicitly filed as an ISSUE; 2/2 claims verified
- the criterion discharged by: Z1, Z2 (symbolic identity and finite exact rational scope; no kernel claim)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 Z1,Z2 frozen; G3 artifacts/out/Z1ID.json,ZPG.json; G4 ar verify 2/2; G5 review/REVIEW.md; G6 Z1,Z2; G7 ar anchor --met

## What the run established

Box R2 (P(a,b) = 12b^2 - 25ab - 12a^2 of row (BY)): Z(P) intersected with Q^2 is exactly the origin, decided by three independent exact routes that agree (discriminant identity with 1201 prime and non-square, 72 rational-root candidates none a root, exhaustive sweep at height 300 over 109591 reduced ratios and 361201 integer pairs), with the empty-interior witness at eps=3; extension: the eliminant of rows (BT)/(BV) is a product of 3 factors (gamma^2 - 8 s_i^2), Z(Phi) is their union (81 union samples, 141 hyperplane data, no disagreement) and the rational points of the declared model are exactly the union of the 3 hyperplanes gamma = 0, s_i = 0, proper by the exact non-vanishing datum Phi = -119
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
