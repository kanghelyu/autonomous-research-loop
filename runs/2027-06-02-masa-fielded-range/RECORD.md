# Run 2027-06-02-masa-fielded-range

| | |
|---|---|
| opened | 2026-09-25T09:05:11+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-fielded-range-general-formula` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T09:08:45+08:00 |

## The question, verbatim

> FROZEN QUESTION — fielded-range-general-formula
id: 2027-06-02-masa-fielded-range
Lane: symbolic.

WHY: Row (IA) decided the fielded range on a declared box at M0 (the circle survives iff 2 tau^2 <= 1, above
which the maximiser set collapses to the four axis points) and its own stated boundary is that the general
(spectrum, field weights) formula is NOT obtained. That formula is the natural next rung and is unclaimed.

DELIVERABLES:
(1) For a general coupling M in SVD normal form with field weights (h_a, h_b) on a declared box, decide the
    exact range of R as a function of the spectrum and the field weights, or the exact datum exhibiting a new
    extremal value.
(2) State exactly when the maximiser set collapses as in (IA), and whether the collapse locus is the
    hyperbola of (IE), the ellipse of (HQ), or a third curve in the general case.
(3) MANDATORY CONTROLS: (IA)'s tau = 0 slice reproducing (HR) (pair 2, 3/2, 273/100); (IE)'s hyperbola
    2 lambda^2 - t^2 = 1 reproduced as the traceless slice; (HQ)'s ellipse and sharp value (Max-1)/2
    reproduced as the M0 slice; the (3/5, 1), eps = 4/5 datum with D = 16/41.
HONEST BOUNDARY: min_i rho_i <= 0 is never reported as a drop failure; if the formula is obtained only on a
sub-box, name the sub-box; a superseded claim must be narrowed, not widened.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the general (spectrum, field) formula row (IA) recorded as NOT obtained is obtained for a general coupling in SVD normal form with a uniform field: the two-site maximum reduces to h(p,q) = (s1 sqrt((1-p)(1-q)) + s3 sqrt(pq))^2 + lambda^2(p+q) via the Lagrange identity for the diagonal planar form, the chord bound h <= s1^2 + B(p+q) with B = (s3^2+2lambda^2-s1^2)/2 is sharp at the two corners, and hence the phase boundary is s3^2 + 2 lambda^2 = s1^2 with the sharp modulus c* = (s3^2+2lambda^2-s1^2)/2 above it and c* = 0 on and below it; rows (IE), (HQ), (IA) and (HR) are recovered as its s3 = 0, s1 = 1, s1 = s3 = 1 and lambda = 0 slices; 4/4 claims verified at symbolic scope, gates G0--G7 closed, anchor discharged
- the criterion discharged by: Q1, Q2, Q3, Q4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 Q1--Q4 frozen; G3 artifacts/out/SRG.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 Q1--Q4; G7 ar anchor --met

## What the run established

the fielded two-site range for a general coupling in SVD normal form with a uniform field: the phase boundary s3^2+2lambda^2 = s1^2 and the sharp modulus (s3^2+2lambda^2-s1^2)/2, with rows (IE)'s hyperbola, (HQ)'s ellipse, (IA)'s M0 threshold and (HR)'s tau = 0 values (2, 3/2, 273/100) all recovered as slices on a declared 120-data rational box
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
