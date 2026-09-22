# Run 2026-09-24-masa-vertex-graph

| | |
|---|---|
| opened | 2026-09-22T01:43:19+08:00 |
| agent | unknown |
| host | linux |
| engine run directory | `/home/kanghelyu/下载/ar-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-vertex-graph` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-22T01:43:43+08:00 |

## The question, verbatim

> For a rank-one zz two-local interaction V = sum_{(ij) in E} J_ij sigma_z^(i) sigma_z^(j) + sum_i h_i sigma_x^(i) on n qubits, with E an arbitrary finite edge set with no self-loop and J_ij, h_i arbitrary real data: prove at kernel grade (Lean 4/Mathlib, 0 sorry, no custom axioms) the multilinear vertex layer that Theorem thm:varfield and Theorem thm:anygraph of the note share -- the reduced functional g(u) = sum_{(ij) in E} J_ij^2 u_i u_j + sum_i h_i^2 (1 - u_i) is multilinear, its value at the vertex u = 1_S is H + W(S) with H = sum_i h_i^2 and W(S) = sum_{(ij) in E, i,j in S} J_ij^2 - sum_{i in S} h_i^2, the cube maximum of g is H + max_S W(S), and S attains that maximum if and only if W(S) = max_S W(S).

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

Formalized at kernel grade, for arbitrary n and an arbitrary finite edge set E with no self-loop and non-uniform J_ij, h_i, the multilinear vertex layer shared by thm:varfield and thm:anygraph: g(u) = sum_{(ij) in E} J_ij^2 u_i u_j + sum_i h_i^2 (1-u_i) is multilinear (C1), g(1_S) = H + W(S) (C2), the cube maximum of g is H + max_S W(S) (C3), and S attains it iff W(S) is maximal (C4). Reuses the project C38 multilinear vertex reduction; independent numeric check on three disjoint routes over random graphs (n=2..6).
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
