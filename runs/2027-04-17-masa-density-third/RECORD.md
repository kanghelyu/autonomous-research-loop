# Run 2027-04-17-masa-density-third

| | |
|---|---|
| opened | 2026-09-25T09:44:24+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-density-third-family` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T09:46:46+08:00 |

## The question, verbatim

> The density/finiteness half of (RH) is decided on the certified graph family (rows (EM), (EV)) and a second family was frozen this window (`oprh-density-second-family`); run ar-run-masa-oprh-assembled carries the HIGH-severity ISSUE that a reader can take the hypothesis for established on the strength of one family. Question: decide the density/finiteness half on a THIRD, structurally different declared family -- one that is not a graph family and not the second family's class; a natural candidate is a coupling whose matrix is off the rank-one locus (the window's headline object), and another is a family with an isolated site plus a two-degree graph core (the campaign's own "free sites" mechanism, row (CC)). Declare the family, its parameter space and its measure, then decide whether the positive-dimensional maximiser locus has empty interior, whether the single-maximiser set is open and dense, and give the explicit open set if one exists (the graph family's is margin 3, so a sup-norm perturbation below 3/(N+|E|) = 3/5 preserves uniqueness -- the third family's analogue is the deliverable). A failure of density on the third family is the more valuable result and must be stated with the exact positive-dimensional locus and its dimension. Deliverable: the declared third family, the density verdict with an explicit open set or an explicit failure locus, and the exact counts/measure used.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 5/5 claims verified at symbolic scope, the criterion discharged; the density half is decided in the affirmative on a third, off-rank-one family, with the positive-dimensional locus identified as a hyperplane, the single-maximiser set open and dense, and the margin analogue given
- the criterion discharged by: Y1--Y5 (symbolic scope): the declared SVD-normal-form family with lambda e_z and s1 = 1 (1377-data box), the positive-dimensional locus {s1 = s2} with empty interior and measure zero, the single-maximiser set open and dense with the exact complement, the explicit margin min(1-s2,|2lambda^2+s3^2-1|) (smallest 1/64 on the box), and the box arithmetic 153+27-3 = 177 / 1377-177 = 1200
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 Y1--Y5 frozen; G3 artifacts/out/DENSITY3.json; G4 ar verify 5/5; G5 review/REVIEW.md; G6 Y1--Y5; G7 ar anchor --met

## What the run established

The density half holds on a third, off-rank-one family (SVD-normal-form couplings with a uniform field, s1 = 1): the positive-dimensional maximiser locus is the hyperplane s1 = s2 (empty interior, measure zero), the single-maximiser set is open and dense, and the margin analogue is min(1-s2,|2lambda^2+s3^2-1|).
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
