# Run 2026-10-11-masa-forest

| | |
|---|---|
| opened | 2026-09-23T08:32:03+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-forest` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-23T08:32:51+08:00 |

## The question, verbatim

> For an arbitrary forest (an edge list with no self-loops whose every nonempty site set carries a site of degree at most one into it), does the chain's corner reduction extend: is every site set's internal edge count at most one less than its size, does the vertex problem then collapse to the closed form, is the uniform-field cube functional bounded by it, and is the ceiling attained when the forest is a tree?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: (not yet fixed)
- the criterion discharged by: F1,F2,F3,F4
- gates and the evidence cited for each: G0,G1,G2,G3,G4,G5,G6

## What the run established

The Ising chain's corner bound b <= k-1 is extended from a path to an arbitrary forest, and the whole corner reduction travels with it: F1 forest_span_bound (the forest edge bound from the leaf condition), F2 forest_vertex_collapse (the closed-form collapse of the vertex problem), F3 forest_cube_max (the cube ceiling of the uniform-field functional), F4 forest_tree_sharp (attainment for a tree). Four claims, 4/4 at kernel grade in the first round, 0 errors and 0 warnings; numeric channel FOREST.json with constructed teeth T1-T4.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
