# Run 2026-10-07-masa-ecv

| | |
|---|---|
| opened | 2026-09-22T21:10:37+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-ecv` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-22T21:11:34+08:00 |

## The question, verbatim

> For a finite family of Hermitian orthogonal idempotents of trace one --- the rank-one projections p_s of a product MASA C in finite dimension --- prove at kernel grade (Lean 4/Mathlib, 0 sorry, no custom axiom) that the trace-weighted sum W = sum_s tr(p_s X) p_s is the trace-preserving conditional expectation E_C onto the diagonal algebra: (M1) it is idempotent and unital; (M2) it preserves the trace; (M3) it is a bimodule map over the diagonal algebra, left and right multiplication by a member of the family pulling out; (M4) its fixed points are exactly the combinations of the family, so its range is the diagonal algebra and its coefficients are the trace-weights; (M5) it is self-adjoint for the Hilbert-Schmidt pairing tr(X^dagger Y), which together with idempotence identifies it with the Hilbert-Schmidt orthogonal projection P_C onto that algebra. Boundary: the family is finite and the matrices are complex; the uniqueness of the trace-preserving conditional expectation among such bimodule maps is standard and remains prose; the numerical channel checks the five identities on the note's own product families and exhibits a constructed teeth family for each hypothesis.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 5 assertion(s) passed every verification channel
- the criterion discharged by: M1,M2,M3,M4,M5
- gates and the evidence cited for each: G0..G6 closed with evidence; G7 discharged by the five kernel-verified claims

## What the run established

The last non-kernel reduction item of the note is closed at kernel grade (Lean 4/Mathlib, 0 sorry, no user axiom; 5/5 claims verified in the first battery pass): the explicit trace-weighted sum W = sum_s tr(p_s X) p_s over a Hermitian orthogonal idempotent family of trace one is (M1) idempotent and unital, (M2) trace-preserving, (M3) a bimodule map over the diagonal algebra, (M4) with fixed points exactly the combinations of the family -- so its range is the diagonal algebra and the coefficients are the trace-weights -- and (M5) self-adjoint for the Hilbert-Schmidt pairing, which with idempotence is the identity P_C = E_C the note's reduction invokes. The uniqueness of the trace-preserving conditional expectation among such bimodule maps is standard and remains prose, and is named in the claims' gaps. Independent numeric channel on the note's own two-site product families p_s = (1+s_1 n_1.sigma)/2 (x) (1+s_2 n_2.sigma)/2 for random unit n_i: the five identities hold at machine precision (residual maxima between 3.3e-16 and 3.7e-15 over 100 families and 400 member tests), the fixed-point characterisation is two-sided (100/100 random matrices moved, 100/100 constructed combinations fixed), and three constructed families break the hypotheses with the corresponding identity failing -- a non-Hermitian idempotent family (pairing residual 1.77 against a Hermitian control at 2.2e-16), a family not summing to the identity (unitality 1.0, trace 1.17), and a non-orthogonal family (bimodularity 0.86).
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
