# Run 2027-06-12-masa-subbox-order

| | |
|---|---|
| opened | 2026-09-25T07:42:47+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-subbox-ordering-sweep` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T07:58:27+08:00 |

## The question, verbatim

> FROZEN QUESTION — subbox-ordering-sweep
id: 2027-06-12-masa-subbox-order
Lane: symbolic.

WHY: run 2027-06-07-masa-rank-monotone's R2 and R3 (row (II)) decided the ordering of the per-stratum
maxima on the full box D = {-1,0,1}^{3x3} -- 9/2 (rank 1) > 2 sqrt3 (rank 2) > 1 + sqrt2 (rank 3), proved by
the exact inequalities 81/4 > 12 and 121 > 48 -- and showed the ordering is a property of the BOX, because on
the sub-box {at least one zero entry} the rank-1 maximum drops to exactly 3 and the order REVERSES to
rank 2 > rank 1 > rank 3. One reversal is known; the map of which sub-boxes reverse it, and why, is not.

DELIVERABLES:
(1) For each DECLARED sub-box -- at least: a zero required in a fixed position, traceless, a fixed spectrum
    class, and the rank-one stratum removed -- decide the ordering of the per-stratum maxima, with the exact
    values on that sub-box.
(2) For each sub-box, NAME the driver: the exact datum (by the artifact's own key) whose removal or inclusion
    changes the ordering, and the exact inequality that decides it.
(3) MANDATORY CONTROLS: the full box's 9/2 > 2 sqrt3 > 1 + sqrt2 reproduced with 81/4 > 12 and 121 > 48; the
    known D0 reversal to 2 sqrt3 > 3 > 1 + sqrt2 reproduced with the rank-1 maximum exactly 3; and the strata
    counts 1/338/7536/11808.

HONEST BOUNDARY: sub-boxes are DECLARED, so this is a census of named sub-boxes and NOT a classification of
all sub-boxes -- say explicitly which sub-boxes are left unnamed; a sub-box statement is a sub-box statement;
no drop failure is claimed; min_i rho_i <= 0 is never reported as a drop failure; thm:generic stays
conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the per-rank ordering of c* is swept over seven declared sub-boxes with exact values and minimal polynomials, and every reversal is traced to the single trace-9 datum with the inequality 9 > 6
- the criterion discharged by: U1, U2, U3, U4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 U1,U2,U3,U4 frozen; G3 artifacts/out/SB.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 U1,U2,U3,U4; G7 ar anchor --met

## What the run established

on D = {-1,0,1}^{3x3} the per-rank maxima of c* order as 9/2 > 2 sqrt3 > 1 + sqrt2 (minimal polynomials x - 9/2, x^2 - 12, x^2 - 2x - 1), and every declared sub-box that excludes the trace-9 coupling -- D0, a zero at (0,0), a zero at (1,1), traceless -- reverses to rank 2 > rank 1 > rank 3 with the rank-1 maximum dropping to exactly 3 (x - 3); the driver is that one datum-class and the deciding inequality is 9 > 6; the rank-2 and rank-3 maxima are unchanged across those boxes; every maximum is certified by exact interval dominance at 1e-9 isolation
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
