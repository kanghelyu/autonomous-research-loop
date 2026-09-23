# Run 2026-10-16-masa-reduction

| | |
|---|---|
| opened | 2026-09-23T09:37:59+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-reduction` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-23T09:38:06+08:00 |

## The question, verbatim

> Run 25 proved G1 the one-site simplex bound, G2 the multilinearity in each site and G3 the vertex formula for a general two-body reduced functional, but its induction for the corner reduction did not converge. Does the reformulated induction -- Finset.induction_on over the set of sites already placed at a vertex, carrying the intermediate point and the accumulated value bound -- close the general two-body corner reduction, so that every admissible point is dominated by some axis assignment; and does the maximum then lie in the finite family of 3^#iota axis assignments?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 2 assertion(s) passed every verification channel
- the criterion discharged by: P1,P2
- gates and the evidence cited for each: G0,G1,G2,G3,G4,G5,G6

## What the run established

The general two-body corner reduction is kernel: P1 two_body_vertex_bound (every admissible point of the reduced functional is dominated by some axis assignment, proved by Finset.induction_on over the set of sites already placed at a vertex) and P2 vertex_max_attained (one assignment's vertex value dominates every admissible point, so the maximum lies in the finite family of assignments). 2/2 at kernel grade, 0 errors and 0 warnings. The reformulation removes the three sub-obligations the earlier induction needed -- the decidable non-vertex predicate, the card-decrease of its filter, and the extraction from an empty filter. The equality case (uniqueness of the maximising assignment) remains open and is recorded as ISSUE-1.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
