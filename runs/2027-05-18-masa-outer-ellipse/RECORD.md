# Run 2027-05-18-masa-outer-ellipse

| | |
|---|---|
| opened | 2026-09-25T06:17:26+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-drop-outer-ellipse-region` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T06:20:55+08:00 |

## The question, verbatim

> FROZEN QUESTION — drop-outer-ellipse-region
id: 2027-05-18-masa-outer-ellipse
Lane: symbolic.

WHY: Row (HL) decided the drop inside the exact ellipse beta^2 + 2 lambda^2 <= 1 (75 of 189 grid data, the
same rational witness pair, F = 1, displacement 32/25, ratio 0) and left the OUTER region UNDECIDED at the
114 remaining data, exhibiting F = beta^2 + 2 lambda^2 > 1 at a = b = +-e_z. The outer region is the other
half of the (coupling-deformation, field) plane and is unclaimed.

DELIVERABLES:
(1) Decide the drop at the 114 outer data of (HL)'s declared box (J(beta) = M0 + beta e3 e3^T, field
    lambda e_z on both sites, the same 9 x 21 declared grid plus the controls).
(2) Give the exact maximiser set and the exact c* there, or the exact obstruction with its datum and counts.
(3) MANDATORY CONTROLS: the ellipse boundary itself; the inner region's 75 witnesses reproduced (F = 1,
    D = 32/25, ratio 0); the rank-one control c* = 1/2; the certified family c* = lambda^2 - 1/2 at beta = 0.
HONEST BOUNDARY: min_i rho_i <= 0 is never reported as a drop failure; an undecided datum must be named as
undecided rather than folded into a count that reads as decided.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 4 claims verified at symbolic scope: the outer region of (HL)'s box is decided with c* = (beta^2+2 lambda^2-1)/2 and the whole 189-data grid is now classified
- the criterion discharged by: U1,U2,U3,U4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 U1-U4 frozen; G3 artifacts/out/OUTER_ELLIPSE.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 U1-U4; G7 ar anchor --met

## What the run established

Outer region of J(beta)=M0+beta e3e3^T with field lambda e_z: maximiser (e_z,e_z), the drop holds and c* = (beta^2+2 lambda^2-1)/2 sharp at the circle datum; 75 inner (c*=0) + 114 outer = 189; the beta=0 value lambda^2-1/2 reproduced from the definitions
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
