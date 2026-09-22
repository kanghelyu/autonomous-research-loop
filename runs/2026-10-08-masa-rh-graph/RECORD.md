# Run 2026-10-08-masa-rh-graph

| | |
|---|---|
| opened | 2026-09-22T23:09:57+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-rh-graph` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-22T23:15:04+08:00 |

## The question, verbatim

> For the graph model of the note's arbitrary-graph theorem --- V = sum_{(ij) in E} J_ij sigma_z^(i) sigma_z^(j) + sum_i h_i sigma_x^(i), with reduced functional F = sum_{(ij)} J_ij^2 u_i u_j + sum_i h_i^2 (1 - u_i) read in the per-site variables x_i^2 + z_i^2 <= 1, and vertex functional W(S) = sum_{(ij) in E, i,j in S} J_ij^2 - sum_{i in S} h_i^2 --- prove at kernel grade (Lean 4/Mathlib, 0 sorry, no custom axiom) an elementary genericity theorem that replaces the semi-algebraic thinness argument for this family: (P1) every admissible point is bounded by the maximal vertex value, i.e. the cube maximum is attained at a vertex; (P2) if the vertex maximiser S* is unique and strict and every per-site margin gamma_i --- h_i^2 minus the sum of the couplings from i into S* for a site outside S*, and that sum minus h_i^2 for a site in S* --- is positive, then the maximiser set on the product of circles is exactly the sign orbit of S*, so it is finite with 2^n points; (P3) the key deviation bound F(S*) - F(p) >= sum_i gamma_i disp_i - C (sum_i disp_i)^2, with disp_i the per-site tangential displacement and C the total coupling strength; (P4) hence there is c > 0 with F(S*) - F(p) >= c sum_i disp_i for every admissible p --- the drop at the vertex point, which is the conclusion of the program's open hypothesis (RH) for this family. Boundary: the model is the graph model (rank-one zz couplings plus transverse fields), not a general two-local V; the excluded coefficient set --- vertex-value ties and vanishing margins --- is a finite union of hyperplanes, and it is exactly what the strictness hypotheses exclude; nothing is claimed about the general K-local V, about the classification of the exceptional set, or about necessity of the regime.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 4 assertion(s) passed every verification channel
- the criterion discharged by: claims P1-P4
- gates and the evidence cited for each: G0-G6 true; G7 derived (anchor discharged)

## What the run established

elementary genericity of the drop for the graph model (RH): P1-P4 kernel-verified, no semi-algebraic thinness needed; excluded set = vertex ties and vanishing margins
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
