# Run 2027-01-22-masa-adversary-nonvertex

| | |
|---|---|
| opened | 2026-09-24T21:37:47+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-adversary-nonvertex-maximiser` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T21:39:13+08:00 |

## The question, verbatim

> Row (CQ) (run `ar-run-masa-adversary-strict-increase`) proves a strict increase `F(y) > F(x)` is impossible because the functional is multi-affine on the product of simplices and the vertex weights sum to one, so `F(y) <= U` at every point. That argument uses the vertex maximum, so it is conclusive when the maximiser IS a vertex. Search for a declared datum whose maximiser is NOT a vertex: box `n = 3`, rank-one `zz` couplings with entries in `{1,2}`, axis-aligned fields of magnitude in `{1,2}`, exact rational arithmetic, and report every datum whose maximiser set contains a non-vertex point, with the exact certification. If none exists on the box, state the box and the counts, and give the exact structural reason (e.g. an argument that the maximum is always attained at a vertex). Both outcomes are results; do not merge them.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3/3 claims verified at symbolic: the normalisation identity, the exact non-vertex certificate, and the three-class census that separates the sub-cube criterion from the coarse multiplicity reading
- the criterion discharged by: V1, V2, V3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 criteria frozen (V1..V3); G3 artifacts/out/NVM.json (+NVM.probe); G4 ar verify verified=3 failed=0 open=0; G5 review/REVIEW.md; G6 V1..V3; G7 anchor --met V1..V3

## What the run established

row (CQ)'s vertex hypothesis fails on 320 of 864 declared data; the exact criterion is the sub-cube condition, and 16 data separate it from 'multiplicity >= 2'
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
