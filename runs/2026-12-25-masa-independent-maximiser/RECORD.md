# Run 2026-12-25-masa-independent-maximiser

| | |
|---|---|
| opened | 2026-09-24T17:09:50+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-independent-maximiser-recompute` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T17:15:50+08:00 |

## The question, verbatim

> Independent recomputation of the maximiser census that rows (BL) and (BR) rely on. On the declared `n = 3` path box, recompute the set of maximisers of `F` by a method that does not import any earlier run's script: solve the stationarity system directly (resultants, or exact elimination over the rationals) rather than by numeric gradient ascent, and report the exact count of maximisers and the exact count of points with `min_i rho_i <= 0`, to be compared against the recorded 20736 maximisers and 18273 failures of row (BL). A disagreement is the deliverable: give the exact point where the two censuses differ, and decide by hand which one is right.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertions (V1,V2,V3) passed every verification channel at symbolic strength; the census is recomputed from the definitions by a route that imports nothing and agrees with row (BL) entry for entry, the maximiser claim is also reached by direct exact elimination on a declared sub-family, and a disagreement that appeared in a second independent route was traced by hand to an inverted flag there
- the criterion discharged by: V1, V2, V3 (symbolic scope; exact-rational channel scripts/imr_check.py)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 V1,V2,V3 frozen; G3 artifacts/out/IMR.json; G4 ar verify 3/3 verified at symbolic; G5 review/REVIEW.md; G6 V1,V2,V3; G7 ar anchor --met

## What the run established

Independent recomputation of the maximiser census on the declared n = 3 path box (531441 points): 20736 certified unique maximisers, 18273 with min_i rho_i <= 0, 2463 with > 0, 510705 not certified -- entry for entry the recorded counts of row (BL) -- with the certificate, the diagonal eigenvalue read-off and the margin comparison each re-derived (the integer comparison gamma_i^2 <= 8 Q^2 justified by (2 sqrt2 Q)^2 = 8 Q^2 with gamma_i >= 0); on a declared sub-family the stationarity system is solved by exact elimination and the axis triple is the unique maximiser by the difference identity P(1,1,1) - P(a,b,d) = m1(1-a^2) + m2(1-b^2) + m3(1-d^2) + c^2(1-a^2b^2) + c'^2(1-b^2d^2); the certified count is also derived in closed form as 27*3*16^2 = 20736; the first failing datum is h = (1,0) at every site with J12 = diag(0,0,0), J23 = diag(1,0,0)
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
