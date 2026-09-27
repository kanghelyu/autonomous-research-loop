# Run 2026-10-24-masa-nonaxis

| | |
|---|---|
| opened | 2026-09-23T13:21:54+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-nonaxis` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-23T13:30:39+08:00 |

## The question, verbatim

> Is run 27's general two-body corner reduction false for a general two-local V? Three sentences: does there exist an explicit two-site coupling for which every axis assignment is strictly dominated by the non-axis point, so the 3^#sites assignments do not carry the maximum; is the sum-of-squares reading of the same interaction data over admissible u at most one while the true value at the non-axis point is four; and is the obstruction exactly the cross term of the square of the bilinear form, equal at the witness to three, the gap between four and one?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertion(s) passed every verification channel
- the criterion discharged by: N1,N2,N3
- gates and the evidence cited for each: G0,G1,G2,G3,G4,G5,G6

## What the run established

Showed that run 27's kernel-proved general two-body corner reduction is FALSE for a general two-local coupling. At the explicit two-site witness J = [[1,1,0],[1,1,0],[0,0,0]], h = 0, n1 = n2 = (1,1,0)/sqrt 2: every axis assignment is strictly dominated by the non-axis point (axis maximum 1, attained at 4 of the 9 assignments, against the true 4), so the 3^#sites assignments do not carry the maximum; the sum-of-squares reading of the same data, summed over all four nonzero Pauli products, is at most 1 over admissible u while the true value at the non-axis point is 4, so the reading does not compute Phi_V/2^n for this V; and the square of a sum splits generally into sum of squares plus cross terms, the cross term at the witness being exactly 3, the gap between 4 and 1. 3/3 at kernel grade, 0 errors, 0 warnings; a numeric channel measures Phi_V/2^n from the definition (4x4 matrix, product-MASA projections, trace) and carries a constructed tooth.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
