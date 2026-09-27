# Run 2027-04-15-masa-adversary-offlocus-n4

| | |
|---|---|
| opened | 2026-09-25T02:28:10+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-adversary-offlocus-n4` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T02:32:39+08:00 |

## The question, verbatim

> Attack the campaign's remaining input at the size where it has never been tested. Row (FG) (run ar-run-masa-oprh-drop-conjunct-named) fixed the drop half's boundary as the rank-one locus of the two-site coupling matrix; every adversarial box so far has been two-site (or a certified graph family). Question: build a declared four-site off-locus box and search it for a drop-failure witness -- a datum at which the maximal modulus c* = inf over y != x of [F(x) - F(y)] / [sum_i (1 - (x_i . y_i)^2)] is zero at every maximiser. The box must contain at least one coupling matrix of rank two (begin with the campaign's exact datum M0 = [[0,1,0],[1,0,0],[0,0,0]]) and at least one off-axis field, and the search must be exact. Row (CQ) proves a strict increase is impossible, so a witness must be a plateau or a displaced maximiser: target those explicitly. If no witness exists in the box, the deliverable is the box, its exact cardinalities, and the exact counts of positive-modulus versus zero-modulus data -- never the sentence "no counterexample exists". Deliverable: the declared four-site box, the exact per-datum verdicts, the controls (the rank-one sub-box must reproduce the campaign's positive result), and either the witness with its exact coordinates or the boxed negative with its counts.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: all three claims passed every verification channel: the decoupled four-site box has c* = min_k c*_k exactly; 140 of its 192 declared data have c* = 0 with explicit four-site witnesses (two distinct maximisers at positive displacement, ratio 0, positive-dimensional maximiser set); 52 have c* > 0 with the exact values 1/2, 1, 3/2; and the rank-one and certified-positive controls are reproduced
- the criterion discharged by: N1, N2, N3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 N1-N3 frozen; G3 artifacts/out/N4.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 N1-N3; G7 ar anchor --met

## What the run established

the first four-site off-locus box is censused exactly: c* = min over its blocks, 140 of 192 data are drop-failure witnesses (the freeze's premise that the campaign has none is stale), 52 are positive with values 1/2, 1, 3/2, and the cheapest witness is a free site (no coupling, no field)
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
