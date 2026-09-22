# Run 2026-09-22-masa-tracefactor

| | |
|---|---|
| opened | 2026-09-22T01:17:23+08:00 |
| agent | unknown |
| host | linux |
| engine run directory | `/home/kanghelyu/下载/ar-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-tracefactor` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-22T01:18:13+08:00 |

## The question, verbatim

> For the two-local Hermitian interaction V on n qubits (the Ising chain with transverse field V = J sum_{i=1}^{n-1} sigma_z^(i) sigma_z^(i+1) + sum_{i=1}^n h_i sigma_x^(i)) and the product maximal commutative subalgebra C = C(n_1,...,n_n) with unit n_i in S^2: prove at kernel grade (Lean 4/Mathlib, 0 sorry, no custom axioms) the matrix-layer trace factorisation of Proposition prop:matrixcheck(3) -- with V and p_s = tensor_i (1 + s_i n_i.sigma)/2 built as explicit 2^n x 2^n matrices, Tr(p_s V) = J sum_{i=1}^{n-1} s_i s_{i+1} n_{i,z} n_{i+1,z} + sum_{i=1}^n h_i s_i n_{i,x} -- the last non-formalized input of Theorem thm:isingchain.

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

Formalized at kernel grade, for arbitrary n, the matrix-layer trace factorisation of prop:matrixcheck(3): Tr(p_s V) = J sum_bonds s_i s_j n_iz n_jz + sum_i h_i s_i n_ix, with V and p_s explicit matrices on the product index type Fin n -> Fin 2. C1 kronAll multiplicativity, C2 the n-site trace factorisation (from Mathlib Fintype.prod_sum), C3 the assembled identity. 0 sorry, 0 user axiom; independent numeric recompute 24 rows worst residual 6.66e-16. This closes the one input the note's rem:leancoverage and B-ISING-LEAN-PLAN s7.3 name as the last non-formalized piece of thm:isingchain.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
