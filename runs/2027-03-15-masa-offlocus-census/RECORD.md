# Run 2027-03-15-masa-offlocus-census

| | |
|---|---|
| opened | 2026-09-25T00:45:32+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-offlocus-drop-census-rank2` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T00:58:49+08:00 |

## The question, verbatim

> Row (FG) (run ar-run-masa-oprh-drop-conjunct-named) fixed the boundary of the campaign's remaining input as the rank-one locus of the coupling matrix: the per-term charge exists if and only if every 2x2 minor vanishes, and in d >= 3 the determinant is not a substitute -- exactly 7536 matrices of {-1,0,1}^9 have det = 0 with rank >= 2. Question: on a declared box of rank-2 coupling matrices (begin with the two-site qubit box {-1,0,1}^{2x2} cut to rank exactly 2, then widen to the off-locus part of {-1,0,1}^{3x3} restricted to its rank-2 strata) together with a declared field box, decide for EVERY datum whether the drop conjunct holds with a positive modulus at some maximiser, and give the exact counts: how many data admit a positive modulus, how many do not, stratified by (matrix rank, singular spectrum, whether the maximiser is unique or the maximiser set has positive dimension, whether the maximal modulus is attained or only approached). The control is mandatory: the rank-1 sub-box must reproduce the campaign's positive result, and any disagreement with it is a defect of this run to be filed as an issue. Report per-stratum counts as exact integers and the smallest positive modulus found. Deliverable: the declared boxes, the per-datum verdicts as a machine-readable table, the exact counts, and the control's reproduction.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the exact census of the two declared boxes plus the dichotomy c* > 0 iff sig1 > sig2 closed the anchored criterion; ar verify: verified=4 failed=0 open=0
- the criterion discharged by: C1, C2, C3, C4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1,C2,C3,C4 frozen; G3 artifacts/out/CENSUS_C1.json; G4 ar verify: verified=4 failed=0 open=0; G5 review/REVIEW.md; G6 C1,C2,C3,C4; G7 ar anchor --met

## What the run established

Exact census of two-site pure couplings on d=2 {-1,0,1}^{2x2} and d=3 {-1,0,1}^{3x3}: the drop holds with a positive modulus exactly when the top singular value is not repeated; 17762 of 19683 data pass, 1921 fail (1 + 480 + 1440 degenerate); rank-one control reproduced exactly (c* = sig1^2/2 = t/2)
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
