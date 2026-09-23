# Run 2026-10-17-masa-cycle

| | |
|---|---|
| opened | 2026-09-23T09:48:58+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-cycle` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-23T09:49:42+08:00 |

## The question, verbatim

> Run 22's forest bound -- every nonempty set of sites spans at most its cardinality minus one edge -- is false as soon as the graph has a cycle, and the numeric channel of that run records a triangle where it fails. Does carrying the excess explicitly, as a cycle surplus with the corrected bound that every nonempty set's edge count is at most its cardinality minus one plus the surplus, give the right hypothesis: does the surplus never increase under peeling a site of degree at most one, is every set's surplus carried by a core reached by peeling, and does the corrected bound collapse the vertex expression of the uniform-field cube function?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertion(s) passed every verification channel
- the criterion discharged by: C1,C2,C3
- gates and the evidence cited for each: G0,G1,G2,G3,G4,G5,G6

## What the run established

The cycle-corrected vertex bound replaces run 22's leaf condition: C1 surplus_peel (the cycle surplus never increases when a site of degree at most one is removed -- the peel step), C3 surplus_core (every set has a core reached by peeling on which the surplus is at least as large and on which no site has degree at most one), and C2 cycle_vertex_collapse (under the corrected bound the vertex expression of the uniform-field cube function is bounded by the closed form with the cycle term, whose zero-surplus instance is exactly run 22's forest collapse). 3/3 at kernel grade, 0 errors and 0 warnings. The identification of the cycle surplus with the cyclomatic number m - n + #components is not kernel and is recorded as ISSUE-1; it is checked numerically on every subset of 150 graphs with worst excess 0.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
