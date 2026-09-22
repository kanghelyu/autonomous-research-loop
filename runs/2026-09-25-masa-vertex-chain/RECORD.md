# Run 2026-09-25-masa-vertex-chain

| | |
|---|---|
| opened | 2026-09-22T01:50:12+08:00 |
| agent | unknown |
| host | linux |
| engine run directory | `/home/kanghelyu/下载/ar-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-vertex-chain` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-22T01:50:34+08:00 |

## The question, verbatim

> For the variable-field Ising chain V = J sum_{i=1}^{n-1} sigma_z^(i) sigma_z^(i+1) + sum_{i=1}^n h_i sigma_x^(i) on n qubits, with arbitrary real J and h_i: prove at kernel grade (Lean 4/Mathlib, 0 sorry, no custom axioms) the vertex layer of Theorem thm:varfield -- the chain functional g(u) = J^2 sum_i u_i u_{i+1} + sum_i h_i^2 (1 - u_i) is multilinear, its value at the vertex u = 1_S is H + (J^2 adj(S) - sum_{i in S} h_i^2) with adj(S) the number of bonds with both endpoints in S, the cube maximum of g is H + max_S (J^2 adj(S) - sum_{i in S} h_i^2), and S attains that maximum if and only if its W-value is maximal.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 4 assertion(s) passed every verification channel
- the criterion discharged by: C1,C2,C3,C4
- gates and the evidence cited for each: G0,G1,G2,G3,G4,G5,G6,G7

## What the run established

Formalized at kernel grade, for arbitrary n and arbitrary real J and non-uniform h_i, the vertex layer of thm:varfield in the adj form the note writes: the chain functional g(u) = J^2 sum_i u_i u_{i+1} + sum_i h_i^2 (1-u_i) is multilinear (C1), g(1_S) = H + (J^2 adj(S) - sum_{i in S} h_i^2) (C2), the cube maximum is H + max_S (J^2 adj(S) - sum_{i in S} h_i^2) (C3), and S attains it iff its W-value is maximal (C4). This is the chain specialisation of the companion run ar-run-masa-vertex-graph; the adj(S) reindexing is the only thing the chain adds.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
