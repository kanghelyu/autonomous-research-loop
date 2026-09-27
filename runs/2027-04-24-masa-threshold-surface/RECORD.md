# Run 2027-04-24-masa-threshold-surface

| | |
|---|---|
| opened | 2026-09-25T01:35:38+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-field-threshold-surface-general` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T01:40:29+08:00 |

## The question, verbatim

> Row (FX) (run ar-run-masa-offlocus-field-repair-threshold, this window) made the M0 repair threshold exact AND grid-free for the direction h = lambda e_z: c*(lambda) = max(0, lambda^2 - 1/2), threshold the positive root of 2x^2-1, i.e. repaired iff |lambda| > 1/sqrt2, certified by Cauchy-Schwarz plus two elementary inequalities on [0,1]^2 with no grid. It also mapped the threshold surface: the constrained gradient of Psi at (u,u) vanishes iff u_x u_y = 0 or u = +-(e_x +- e_y)/sqrt2; off that set S_centred = +infinity; on the eigenvector locus S_centred = 0 and c* = |h|^2 for every magnitude; and on the in-plane locus the threshold DEPENDS on the direction -- 1/sqrt2 for e_z but 1 for (1,0,1)/sqrt2. But that run's own honest boundary is that the in-plane thresholds are CITED from run 2027-03-12's declared-grid certificate, not re-derived.

Question: derive the full threshold surface with no grid, so that every direction's threshold is an exact quantity and not a citation. On the declared unit sphere of field directions, with the M0 datum and its two-site box: (i) for the in-plane locus (u_x u_y = 0) decide the exact threshold as a function of the direction -- in particular derive the value 1 at (1,0,1)/sqrt2 and 1/sqrt2 at e_z by the same grid-free route that row (FX) used for e_z, or exhibit the exact obstruction if a single closed form does not exist; (ii) off the stationary set, where S_centred = +infinity, give the exact criterion for the field point's failure (the exhibited rational y suffice as witnesses; the question is whether the failure set has an exact characterisation); (iii) on the eigenvector locus confirm c* = |h|^2 exactly for every magnitude, and say whether the monotonicity in |lambda| that row (FX) proved along e_z holds along every stationary direction, with an exact refuting pair if it does not. Controls, mandatory: the e_z threshold 1/sqrt2 and its c*(lambda) = max(0, lambda^2 - 1/2) must be reproduced by your route; c*(0) = 0 with the circle witness; and the rank-one class must give 1/2. Deliverable: the exact threshold as a function of the direction (closed form, or per-direction exact values with the obstruction named), the grid-free certificates, the mandatory controls, and -- if monotonicity fails in some direction -- the exact refuting pair.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: every declared field direction now has an exact threshold: the in-plane closed form S = 2c^2 (s <= c) or 1/(2s^2) (s >= c) with the named values 1/sqrt2 at e_z and 1 at (1,0,1)/sqrt2; the failure set is exactly the complement of the two stopping loci; the eigenvector locus has c* = lambda^2; monotonicity in |lambda| holds along every stationary direction with no refuting pair; the grid-free uniform bound S <= 2 and the named obstruction are separated; 3/3 claims verified
- the criterion discharged by: W1, W2, W3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 W1,W2,W3 frozen; G3 artifacts/out/THRESHOLD.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 W1,W2,W3; G7 ar anchor --met

## What the run established

exact per-direction threshold closed form; failure set characterised; grid-free bound vs grid-certified sharp value separated with the obstruction named
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
