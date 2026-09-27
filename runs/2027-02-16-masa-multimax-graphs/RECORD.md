# Run 2027-02-16-masa-multimax-graphs

| | |
|---|---|
| opened | 2026-09-24T21:54:25+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-multi-max-census-general-graphs` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T21:56:43+08:00 |

## The question, verbatim

> Extend row (DS)'s census to general graphs: declare a box over three graph shapes (the star, the path, and a degree-3 tree) at `n = 4`, with rank-one Pauli couplings in `{0,1,2}` and axis fields in `{1,2}`, and report for each graph the exact number of data, the exact multiplicity histogram of the maximiser set, the exact number admitting no positive modulus, and the exact number with `min_i rho_i > 0`. Decide whether the shape of the histogram is a function of the graph's degree multiset alone, giving the exact evidence; if it is not, give the smallest pair of graphs with the same multiset and different histograms.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3/3 claims verified at symbolic: the exact rho sign test, the star's internal partition, and the three-shape census with the vacuity of the degree-multiset clause
- the criterion discharged by: G1, G2, G3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 criteria frozen (G1..G3); G3 artifacts/out/MMG.json (+MMG.probe); G4 ar verify verified=3 failed=0 open=0; G5 review/REVIEW.md; G6 G1..G3; G7 anchor --met G1..G3

## What the run established

on the declared shrunken box the three n=4 shapes give multi-maximiser fractions 0.3756 (star), 0.3602 (path), 0.3344 (4-cycle) with no-positive-modulus 2596/2490/6934 and min rho > 0 34/34/47; the degree-multiset clause is vacuous at n = 4 and no third tree exists there
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
