# Run 2027-06-17-masa-pair-grid

| | |
|---|---|
| opened | 2026-09-25T08:10:38+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-pair-locus-finer-axis-grid` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-09-25T08:17:37+08:00 |

## The question, verbatim

> FROZEN QUESTION — pair-locus-finer-axis-grid
id: 2027-06-17-masa-pair-grid
Lane: symbolic.

WHY: run 2027-06-09-masa-pair-census (note row (IQ)) censused the sharp-pair criterion over row (IH)'s
13-axis rational grid and reported the sharp-pair stratum as 3307/3326427. Its own stated boundary is "a
census on the declared box and the declared 13-axis grid only". The criterion is ABOUT the field axis, so the
grid is the single most likely source of a spurious count: a coarse grid can make the locus look larger than
it is, and the note already records that a direction-dependent datum exists (c_a(e_x) = 25 vs c_a(e_y) = 26
at M_rank1_xz). This question tests the number's stability rather than recomputing it.

DELIVERABLES:
(1) Re-census on a STRICTLY FINER declared rational axis grid (state it), and report the four strata counts
    and the sharp-pair fraction again.
(2) Decide whether the count is GRID-STABLE: either state the exact data that newly enter or leave the
    sharp-pair stratum when the grid is refined, or give the exact reason no datum can change.
(3) MANDATORY CONTROLS: row (IQ)'s 3307/51316/51316/3220488 reproduced on its own grid; the rank spread of
    the "both" stratum (986 rank-1, 1080 rank-2, 1072 rank-3, plus 169 at M = 0) reproduced; and the
    direction-dependent datum c_a(e_x) = 25, c_a(e_y) = 26 at M_rank1_xz reproduced.

HONEST BOUNDARY: both the box and BOTH grids are declared, and a grid statement is a grid statement -- do not
claim a continuum result from two grids; if the count is not grid-stable, say which count is the artefact and
which survives; the criterion and the rank strata are cited from row (IH); thm:generic stays conditional on
(RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **PARTIAL**
- terminal reason: the mathematics is complete and the artifact carries 18 passing exact checks (row (IQ) reproduced exactly; the finer-grid census; the stability verdict; the gain histogram), but the frozen claim S1 cannot pass the battery: its sympy.rhs names an artifact column instead of an expression in its params, and the probe_sensitivity channel crashes with TypeError on it, aborting the battery before S2-S4; the freeze correctly forbids the rewrite and ar verify has no claim-subset flag
- the criterion discharged by: S2, S3, S4 authored (battery not reached); S1 blocked by the engine
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 S1,S2,S3,S4 frozen; G3 artifacts/out/PS.json; G4 NOT REACHED (engine defect); G5 review/REVIEW.md; G6 NOT REACHED; G7 NOT REACHED

## What the run established

on row (IQ)'s declared 13-axis grid the sharp-pair strata are reproduced exactly as both 3307 / only_a 51316 / only_b 51316 / neither 3220488 of 3326427, with rank spread 986/1080/1072 plus 169 at M = 0, transpose symmetry and the c_a = 25/26 control; on the declared strictly finer 54-axis grid (all primitive integer vectors of norm^2 in {1,9,25} in all signs and permutations) the strata are 26604 / 461088 / 461088 / 56446848 of 57395628 and the sharp-pair fraction falls from 0.09942 per cent to 0.04635 per cent; the count is NOT grid-stable -- the both stratum gains exactly 23297 data and can lose none, since the coarse grid is a strict subset and the criterion depends only on (M, x_a, x_b); the dominant mechanism is the sign completion (1512 matrices gain exactly 3) and 1795 matrices gain in all, exactly those with a coarse both-pair, with the single gain 2747 = 54^2 - 13^2 at the zero coupling; what is grid-stable is every per-datum label, the transpose symmetry, the rank stratification and the incomparability with the rank-one locus, while every count and the fraction are grid artefacts
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
