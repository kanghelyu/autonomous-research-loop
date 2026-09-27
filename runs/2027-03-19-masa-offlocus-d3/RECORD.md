# Run 2027-03-19-masa-offlocus-d3

| | |
|---|---|
| opened | 2026-09-25T01:18:13+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-offlocus-degree3-determinant` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T01:22:56+08:00 |

## The question, verbatim

> Row (FG) (run ar-run-masa-oprh-drop-conjunct-named) proved that the determinant cannot stand in for the minors: in d >= 3 exactly 7536 matrices of {-1,0,1}^9 have det = 0 with rank >= 2 (the certificate being diag(1,1,0)), whereas in d = 2 the two conditions coincide. Question: decide the off-locus drop in the first case where the dimension is genuinely three -- i.e. for qutrit sites (d = 3) with a rank-2 coupling matrix, on a declared box. Compute, for the declared box of qutrit coupling matrices and declared field data, the exact maximal drop modulus at the maximiser for every datum, stratify by (rank, whether det = 0, singular spectrum), and report whether the qutrit off-locus behaviour differs from the qubit off-locus behaviour of the campaign's known datum M0 = [[0,1,0],[1,0,0],[0,0,0]]. In particular decide whether there is any datum in the box where the maximal modulus is zero (no positive modulus at all) -- an exact witness is the campaign's first, and is the more valuable result. State the box, the tie rule, and the exact counts. Deliverable: the declared box, the per-datum verdicts, the exact stratification counts, and any witness with its exact coordinates.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: exact cells of the d3 and d2 boxes give the dimensional contrast with exact witnesses and zero-modulus counts; ar verify verified=3 failed=0 open=0
- the criterion discharged by: C1, C2, C3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1,C2,C3 frozen; G3 artifacts/out/D3_C2.json; G4 ar verify verified=3 failed=0 open=0; G5 review/REVIEW.md; G6 C1,C2,C3; G7 ar anchor --met

## What the run established

d=3 box 19683 data: c* = max(0,(sig1^2-sig2^2)/2) vanishes on exactly 1921 data (degenerate plus M=0), 17 in d=2; failing rank-2 locus has det != 0 in d=2 (16/16) and det = 0 in d=3 (480/480); witnesses M0 and the identity matrix; 7536 det=0 rank-2 reproduced
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
