# Run 2027-04-05-masa-oprh-density-2

| | |
|---|---|
| opened | 2026-09-25T01:11:50+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-oprh-density-second-family` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T01:15:41+08:00 |

## The question, verbatim

> Run ar-run-masa-oprh-assembled carries a HIGH-severity ISSUE: the density/finiteness hypothesis of (RH) is established on ONE declared family (the certified graph family, rows (EM) and (EV)) and the assembled sentence says so, but a reader can take the hypothesis for established; the filed fix is to freeze a question that decides the density on ONE FURTHER declared family, e.g. the arbitrary traceless diagonal coupling. Question: decide the density/finiteness half -- the maximiser set of Phi_V on (RP^2)^n being finite with all maximisers non-degenerate local maxima -- on a second, explicitly declared family outside the graph family. Declare the family, its parameter space and its measure, then decide: whether the positive-dimensional maximiser locus has empty interior, whether the single-maximiser set is open and dense, and, if the family admits an explicit open set, give its exact size (the graph family's is margin 3, so a sup-norm perturbation below 3/(N+|E|) = 3/5 preserves uniqueness -- the second family's analogue is the deliverable). If the second family's density statement FAILS, that is the more valuable result and must be stated with the exact positive-dimensional locus and its dimension. Deliverable: the declared second family, the density verdict with an explicit open set or an explicit failure locus, and the exact measure/counts used.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the density/finiteness half is decided on a second declared family: the family is declared with its parameter space and measure, F is affine so the pairwise differences are linear forms (9477 instances, 9189 non-structural proper hyperplanes, 288 structural), the box gives 13824 = 7896 + 5928 with smallest margin 1 as an explicit openness radius and 0 structural pairs at the maximum, and the family-level structural question is named as the residual gap
- the criterion discharged by: D1, D2, D3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 D1,D2,D3 frozen; G3 artifacts/out/DENSITY_SECOND_FAMILY.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 D1,D2,D3; G7 ar anchor --met

## What the run established

Second family for (RH) density half: the graph family argument does not transfer (288 structural pairs), the box verdict is full with an explicit openness radius 1, and the family-level structural question is named rather than assumed.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
