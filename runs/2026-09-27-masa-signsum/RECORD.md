# Run 2026-09-27-masa-signsum

| | |
|---|---|
| opened | 2026-09-22T14:10:40+08:00 |
| agent | unknown |
| host | linux |
| engine run directory | `/home/kanghelyu/下载/ar-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-signsum` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-22T14:10:40+08:00 |

## The question, verbatim

> For the rank-one zz interaction V = sum_{(ij) in E} J_ij sigma_z^(i) sigma_z^(j) + sum_i h_i sigma_x^(i) on n qubits with E an arbitrary finite edge set with no self-loop and no reversed pair: prove at kernel grade (Lean 4/Mathlib, 0 sorry, no custom axioms) the sign-sum orthogonality layer of the reduction from the trace layer to the reduced functional -- for sign patterns s : Fin n -> Bool with sign values +1/-1, the pair sums are 2^n on the diagonal and zero off it, every three-sign sum vanishes, the four-sign sum is 2^n exactly when the two pairs of sites coincide as multisets and zero otherwise, and consequently for arbitrary edge coefficients A and site coefficients b the sum over all sign patterns of (sum_e A_e s_e.1 s_e.2 + sum_i b_i s_i)^2 equals 2^n times (sum_e A_e^2 + sum_i b_i^2).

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

Formalized at kernel grade, for arbitrary n and an arbitrary finite edge set E with no self-loop and no reversed pair, the sign-sum orthogonality layer of the reduction: pair orthogonality (C1), the vanishing of every three-sign sum (C2), the four-sign coincidence rule (C3), and the assembled identity sum_s L(s)^2 = 2^n (sum_{e in E} A_e^2 + sum_i b_i^2) for arbitrary edge coefficients A and site coefficients b (C4). This generalizes the project's chain-only C39/C40 sign engine to a general edge set, which is the input thm:anygraph needs; the maximiser relation turning the right-hand side into g(u) is a separate input and is stated as out of scope.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
