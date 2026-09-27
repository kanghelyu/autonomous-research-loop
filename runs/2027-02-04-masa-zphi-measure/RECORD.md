# Run 2027-02-04-masa-zphi-measure

| | |
|---|---|
| opened | 2026-09-24T18:39:17+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-thinness-Zphi-measure` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T18:42:28+08:00 |

## The question, verbatim

> Rows (CL) and (DB) make the thin object the degeneracy locus `Z(Phi)`. Quantify its thinness on a declared box: give the exact measure (or exact bounds on it) of `Z(Phi)` on a declared box in the coupling data, for both the rank-one slice `Z(P)` and the general-coupling locus. In particular decide the 2-dimensional Lebesgue measure of `Z(P)` on the box of row (CZ), and state whether it is exactly zero with a proof, or whether the box's boundary contributes. Give the exact computation and the exact box; a nonzero measure would refute the codimension-one reading and must be reported as such.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertions (Z1,Z2,Z3) passed every verification channel at symbolic strength; the rank-one degeneracy locus has 2-dimensional Lebesgue measure exactly zero on row (CZ)'s box with a Fubini argument and no boundary term, the failure region on the same box has the exact positive measure 215/12 - sqrt(1201)/12, and the general locus is a proper hypersurface with its lower-dimensional caveat -- the codimension-one reading is CONFIRMED, not refuted
- the criterion discharged by: Z1, Z2, Z3 (symbolic scope; exact channel scripts/zpm_check.py)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 Z1,Z2,Z3 frozen; G3 artifacts/out/ZPM.json; G4 ar verify 3/3 verified at symbolic; G5 review/REVIEW.md; G6 Z1,Z2,Z3; G7 ar anchor --met

## What the run established

The exact box is row (CZ)'s B = [0,2] x [0,10] in (alpha,beta) with the coupling fixed at J = C on the rank-one zz slice, so P = 12(beta - lambda_+ alpha)(beta - lambda_- alpha) with lambda_+ = 25/24 + sqrt(1201)/24 = 2.485643... and lambda_- = 25/24 - sqrt(1201)/24 = -0.402310... < 0. THE RANK-ONE LOCUS: Z(P) n B is EXACTLY the segment from (0,0) to (2, 2 lambda_+) -- the lambda_+ branch leaves the box at alpha = 2 since 2 lambda_+ = 4.97128... <= 10, and the lambda_- branch leaves the quadrant at once because lambda_- < 0 -- so its 2-dimensional Lebesgue measure is EXACTLY ZERO by FUBINI (each vertical section is the at-most-two point set {lambda_+ alpha, lambda_- alpha}, of 1-dimensional measure zero), with NO smoothness, NO transversality and NO boundary term: the intersection is a closed segment and a segment has zero area whatever its endpoints (both endpoints are exhibited on Z(P)). The exact length of the thin set is 2 sqrt(1 + lambda_+^2) = 5.358516..., so thinness is quantified. On the SAME box the failure region {P >= 0} has the exact positive measure 20 - 2 lambda_+ = 215/12 - sqrt(1201)/12 = 15.028712... with complement 25/12 + sqrt(1201)/12 = 4.971287..., summing to 20 exactly: the degeneracy locus is THIN while the failure region is FAT, both exact on one box. THE GENERAL LOCUS: Phi is non-constant in the coupling data (73 at (T,D,E,g) = (1,1,0,1) against 0 at (14,49,36,8)), so Z(Phi) is a proper hypersurface of measure zero on any declared box in the FULL data space, with the exact caveat that a lower-dimensional declared box can meet it with positive measure only if that box is contained in Z(Phi) -- the declared rank-one box is not (P(1,1) = -25 != 0). NO REFUTATION was found: the codimension-one reading is CONFIRMED on the declared box
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
