# Run 2026-10-26-masa-chain-kernel

| | |
|---|---|
| opened | 2026-09-23T13:20:02+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-chain-kernel` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-23T13:37:40+08:00 |

## The question, verbatim

> Assemble the paper's best-known solvable family -- the uniform anisotropic Ising chain on n qubits, V = J sum_{i=1}^{n-1} sigma_z^{(i)} sigma_z^{(i+1)} + h sum_{i=1}^{n} sigma_x^{(i)}, maximised over the product-MASA space (RP^2)^n -- into one kernel-checked statement for all n. In the axis model the reduced function is g(u) = h^2 (n - sum_i u_i) + J^2 sum_{i=1}^{n-1} u_i u_{i+1} on the cube u in [0,1]^n (the u_i = n_{i,z}^2), which is multilinear. Is the maximum of the reduced function over the admissible set equal to max{h^2 n, J^2 (n-1)}, with both bounds attained (chain_max_closed_form)? Is the maximiser set classified exactly -- the all-x vertex (the empty set of z-sites) alone when h^2 n > J^2 (n-1), the all-z vertex alone when h^2 n < J^2 (n-1), and exactly both when h^2 n = J^2 (n-1) (chain_maximiser_classification)? And does Phi_max/2^n = max{h^2 n, J^2 (n-1)} hold at the level the paper states it, i.e. is the reduced function identified with Phi_V/2^n for the chain (chain_Phi_max)?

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

One end-to-end kernel statement of the note's thm:isingchain for every n, inside the axis model: chain_max_closed_form (the reduced function g(u) is bounded by max(h^2 n, J^2 (n-1)) with both bounds attained), chain_maximiser_classification (the maximising subsets are the empty set alone, the full set alone, and exactly both at the critical ratio h^2 n = J^2 (n-1)) and chain_Phi_max (Phi_max/2^n = max(h^2 n, J^2 (n-1))); 3/3 verified at kernel grade, 0 errors, 0 warnings, corroborated by an exact-rational enumeration of 8176 vertices with the critical-ratio tooth counting exactly two maximisers.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
