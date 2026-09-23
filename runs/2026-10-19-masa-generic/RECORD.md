# Run 2026-10-19-masa-generic

| | |
|---|---|
| opened | 2026-09-23T10:42:23+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-generic` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-23T10:42:23+08:00 |

## The question, verbatim

> The corner reduction closed in run 27 leaves the equality case, which is the non-degeneracy half of (RH): every admissible point is dominated by some axis assignment, so the maximiser set lies in the finite family of assignments, but nothing says a maximiser IS a vertex. When is it? Does the support of a maximiser of an affine function on the simplex consist only of maximising vertices; if the vertex values are pairwise distinct, is the maximiser a vertex; and does the same equality case hold for the product of simplices, where the maximiser set of the reduced functional actually lives?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertion(s) passed every verification channel
- the criterion discharged by: V1,V2,V3
- gates and the evidence cited for each: G0,G1,G2,G3,G4,G5,G6

## What the run established

The equality case of the corner reduction, which is the non-degeneracy half of (RH) for a general V, is kernel. V1 simplex_maximiser_support (the support of a maximiser of an affine function on the simplex is contained in the set of maximising vertices), V2 simplex_maximiser_vertex (a tie-free vertex spectrum forces the maximiser to be a vertex, so a tie between vertex values is the whole of the failure), V3 multilinear_maximiser_support (the same equality case for the product of simplices, given the multilinear expansion, which is where the maximiser set of the reduced functional lives). 3/3 at kernel grade, 0 errors and 0 warnings. The genericity itself is NOT proved -- that the tie set is thin needs a semialgebraic dimension statement -- and is recorded as ISSUE-1.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
