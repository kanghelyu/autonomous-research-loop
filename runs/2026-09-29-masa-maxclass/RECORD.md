# Run 2026-09-29-masa-maxclass

| | |
|---|---|
| opened | 2026-09-22T14:37:43+08:00 |
| agent | unknown |
| host | linux |
| engine run directory | `/home/kanghelyu/下载/ar-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-maxclass` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-22T14:37:44+08:00 |

## The question, verbatim

> For the constant-field Ising chain on n qubits with nonzero real couplings J and h, prove at kernel grade (Lean 4/Mathlib, 0 sorry, no custom axioms) the strict classification of the maximisers of the vertex functional W(S) = J^2 adj(S) - h^2 |S|: every nonempty proper subset is strictly below the maximum max(0, J^2(n-1) - h^2 n); if h^2 n < J^2(n-1) then the full set is the only maximiser; and if J^2(n-1) < h^2 n then the empty set is the only maximiser. This is the critical-ratio content of Theorem thm:isingchain.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertion(s) passed every verification channel
- the criterion discharged by: F1,F2,F3
- gates and the evidence cited for each: G0,G1,G2,G3,G4,G5,G6,G7

## What the run established

Formalized at kernel grade the strict classification of the maximisers of the uniform-chain vertex functional W(S) = J^2 adj(S) - h^2 |S| for nonzero real couplings: every nonempty proper subset is strictly below the maximum max(0, J^2(n-1) - h^2 n) (F1); if h^2 n < J^2(n-1) the full set is the only maximiser (F2); if J^2(n-1) < h^2 n the empty set is the only maximiser (F3). This is the critical-ratio content of thm:isingchain: the maximiser is unique away from the critical ratio, so the note's statement that it is [n] or the empty set is now kernel except at the tie.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
