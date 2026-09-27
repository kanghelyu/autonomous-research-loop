# Run 2026-11-15-masa-isolated-site-free

| | |
|---|---|
| opened | 2026-09-24T01:43:42+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-isolated-site-free` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T01:46:16+08:00 |

## The question, verbatim

> For the rank-one zz graph family on the certified uniform slice, with an arbitrary edge set that may include isolated sites (degree 0): is the drop eq:drop at the maximiser exactly additive over the graph connected components, in the sense that the deficit of a graph with an isolated site splits into the deficit of the sub-graph of non-isolated sites plus (norm(h)^2 - c) times (1 - (hhat . y)^2), so that the drop for the whole graph with modulus c holds if and only if the drop for the non-isolated core holds with modulus c and c <= norm(h)^2 -- and is the required margin norm(h)^2 - c* = (4 beta - 3 alpha)(171 beta - 28 alpha)/384 > 0 on the certified domain?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 4 assertion(s) passed every verification channel
- the criterion discharged by: L1, L2, L3, L4 (kernel scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 L1,L2,L3,L4 frozen; G3 artifacts/out/ISOFREE.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 L1,L2,L3,L4; G7 ar anchor --met

## What the run established

A site of degree 0 contributes exactly (|h|^2 - c)(1 - (hhat.y)^2) to the deficit at the maximiser, so the drop for a graph with isolated sites is inherited from its non-isolated core with the same modulus plus the scalar condition c <= |h|^2; the required margin |h|^2 - c* = (4beta-3alpha)(171beta-28alpha)/384 is positive on the certified domain by the same binding factor as every remainder, so isolated sites can never bind and the graph-family certificate's topological character has a reason.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
