# Run 2026-09-28-masa-projalg

| | |
|---|---|
| opened | 2026-09-22T14:24:14+08:00 |
| agent | unknown |
| host | linux |
| engine run directory | `/home/kanghelyu/下载/ar-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-projalg` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-22T14:24:14+08:00 |

## The question, verbatim

> For the product maximal commutative subalgebra C with unit axes n_i on the two-sphere: prove at kernel grade (Lean 4/Mathlib, 0 sorry, no custom axioms) the projector algebra behind prop:matrixcheck(2) -- the Pauli square law (n.sigma)^2 = |n|^2 * 1 for a field vector n, its unit case (n.sigma)^2 = 1, the orthogonality p_s p_t = delta_st p_s for the single-site projectors p_s = (1 + s n.sigma)/2, the same orthogonality for the n-site product projectors built as explicit matrices on the product index type, and consequently Tr(W^2) = sum_s a_s^2 for W = sum_s a_s p_s and arbitrary coefficients a_s.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 5 assertion(s) passed every verification channel
- the criterion discharged by: E1,E2,E3,E4,E5
- gates and the evidence cited for each: G0,G1,G2,G3,G4,G5,G6,G7

## What the run established

Formalized at kernel grade, for arbitrary n: the projector algebra behind prop:matrixcheck(2) -- the Pauli square law (n.sigma)^2 = |n|^2 * 1 (E1) and its unit case (E2), the single-site projector orthogonality p_s p_t = delta_st p_s (E3), the n-site orthogonality (E4), and the trace-of-square identity Tr(W^2) = sum_s a_s^2 for W = sum_s a_s p_s with arbitrary coefficients (E5). This completes the operator layer of the reduction; the conditional expectation identification W = E_C(V) and the maximiser relation remain separate inputs.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
