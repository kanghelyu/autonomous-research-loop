# Run 2027-06-09-masa-pair-census

| | |
|---|---|
| opened | 2026-09-25T07:38:52+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-pair-locus-census-arbitrary-axes` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T07:44:36+08:00 |

## The question, verbatim

> FROZEN QUESTION — pair-locus-census-arbitrary-axes
id: 2027-06-09-masa-pair-census
Lane: symbolic.

WHY: run 2027-05-11-masa-pair-axes (row (IH)) proved the characterisation -- for arbitrary unit field axes,
c_a(n_a) is constant in n_a iff M x_b is parallel to x_a (dually c_b iff M^T x_a is parallel to x_b), so row
(HA)'s pair is the sharp object iff BOTH conjuncts hold, site-wise -- but decided it on a declared finite
box, leaving the actual SIZE of the pair locus unmeasured. Row (FG)'s rank-one locus is strictly larger, so
the census is the natural next measurement and it is the one that tells a reader how special the pair case is.

DELIVERABLES:
(1) Census the four strata (both / only-a / only-b / neither) over D = {-1,0,1}^{3x3} crossed with a DECLARED
    rational field-axis grid, with exact counts per stratum and the total.
(2) Name the extremal data by the artifact's own key: the half-pair datum of run 2027-05-11-masa-pair-axes
    (M = e1 e3^T, x_a = e_x, x_b = (3/5,0,4/5)) and the pair (26,10) at diag(2,3,-1), and state where they
    sit in the census.
(3) MANDATORY CONTROLS: the (26,10) pair reproduced; the direction-dependent rank-1 datum at M_rank1_xz
    (c_a(e_x) = 25, c_a(e_y) = 26) reproduced; and the statement that the pair locus is strictly smaller
    than row (FG)'s rank-one locus, with the separating datum.

HONEST BOUNDARY: the census is on the declared box AND the declared axis grid -- it is not a statement about
all couplings or all axes; state the axis-grid convention explicitly, since the criterion is about the field
axis and a poor grid could make the locus look larger than it is; no drop failure is claimed; thm:generic
stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the four claims passed every channel after the artifact evidence rows were re-aligned (verified=4 failed=0 open=0) and the anchored criterion is discharged: the four-strata census, the rank spreading, the decided rank-one comparison and the controls
- the criterion discharged by: U1, U2, U3, U4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 U1,U2,U3,U4 frozen; G3 artifacts/out/PAIRCENSUS.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 U1,U2,U3,U4; G7 ar anchor --met

## What the run established

over D = {-1,0,1}^{3x3} crossed with the 13-axis grid the sharp-pair criterion splits 3307/51316/51316/3220488 and the both stratum is spread over ranks (986/1080/1072 plus 169 at M=0), so it is not a rank phenomenon and is not comparable with the rank-one locus per axis pair while being {M=0} for every axis pair
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
