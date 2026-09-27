# Run 2027-03-21-masa-offlocus-audit

| | |
|---|---|
| opened | 2026-09-25T00:56:23+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-offlocus-vline-audit` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T01:11:28+08:00 |

## The question, verbatim

> Independent recomputation, from the definitions, of the drop conjunct at the campaign's off-locus datum M0 = [[0,1,0],[1,0,0],[0,0,0]] (row (FG), run ar-run-masa-oprh-drop-conjunct-named). The audited question is `offlocus-drop-witness-modulus`, which computes the exact maximal modulus c* = inf over y != x of [F(x) - F(y)] / [sum_i (1 - (x_i . y_i)^2)] at the maximiser and decides whether c* > 0. Question: recompute that quantity by a THIRD route, from the definition of the maximisation, without importing, sourcing or copying the audited run's script. A second route that shares the first route's reduction is not a second route: declare in review/SCOPE.md which reduction you are using and why it is independent (e.g. solve the stationarity and tangential-gap conditions instead of enumerating pairs; or reduce the quartic to a Sturm sequence or a resultant elimination). Report, per datum of the declared box, the maximiser found, the exact modulus, and per-datum agreement or disagreement with the audited run; a disagreement is the deliverable, not a failure. Reproduce the audited run's known starting point from the definitions first (the pair x = ((3/5,4/5,0),(3/5,4/5,0)), y = ((0,1,0),(0,1,0)), the numbers 18/25, 576/625 and the factor 32/25) and say whether it reproduces. Deliverable: the independent route, the per-datum comparison table, and every disagreement with its exact numbers.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the off-locus modulus at M0 is confirmed on a third route: the maximiser circle is DERIVED by a change of variables and a Lagrange identity (c* = 0 exactly, witness pair displacing both sites, audited starting point 18/25 576/625 32/25 reproduced), and the audited B1 value c* = sigma - S is not beaten by an independent one-sided exact-rational search at any of the 81 data (smallest gap 257/262656) with the census 79/2 and the criterion reproduced on all 81 verdicts
- the criterion discharged by: V1, V2, V3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 V1,V2,V3 frozen; G3 artifacts/out/OFFLOCUS_AUDIT.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 V1,V2,V3; G7 ar anchor --met

## What the run established

Third-route audit of the campaign s headline off-locus result: the maximiser circle derived rather than exhibited, c* = 0 with a two-site witness, and an independent exact-rational adversarial search finding no falsification of the audited c* at any of the 81 data.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
