# Run 2026-09-23-masa-tracefactor-graph

| | |
|---|---|
| opened | 2026-09-22T01:25:15+08:00 |
| agent | unknown |
| host | linux |
| engine run directory | `/home/kanghelyu/下载/ar-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-tracefactor-graph` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-22T01:25:38+08:00 |

## The question, verbatim

> For the two-local Hermitian interaction V = sum_{(ij) in E} J_ij sigma_z^(i) sigma_z^(j) + sum_i h_i sigma_x^(i) on n qubits, with E an arbitrary finite edge set with no self-loop, and the product maximal commutative subalgebra C = C(n_1,...,n_n): prove at kernel grade (Lean 4/Mathlib, 0 sorry, no custom axioms) the matrix-layer trace factorisation of Proposition prop:matrixcheck(3) for the general edge set E -- with V and p_s = tensor_i (1 + s_i n_i.sigma)/2 built as explicit matrices on the product index type Fin n -> Fin 2, Tr(p_s V) = sum_{(ij) in E} J_ij s_i s_j n_{i,z} n_{j,z} + sum_i h_i s_i n_{i,x} -- the statement as the note writes it, of which the companion run ar-run-masa-tracefactor proved the chain case.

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
- gates and the evidence cited for each: G0,G1,G2,G3,G4,G5,G6,G7

## What the run established

Formalized at kernel grade, for arbitrary n and an arbitrary finite edge set E with no self-loop, the matrix-layer trace factorisation of prop:matrixcheck(3) as the note writes it: Tr(p_s V) = sum_{(ij) in E} J_ij s_i s_j n_iz n_jz + sum_i h_i s_i n_ix. This removes the chain restriction the companion run ar-run-masa-tracefactor recorded as its D4, and closes the trace input of thm:anygraph (checks (W), previously numeric only). 0 sorry, 0 user axiom; independent numeric recompute 57 rows over 5 graph families, worst residual 9.93e-16.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
