# Run 2026-10-09-masa-ce-unique

| | |
|---|---|
| opened | 2026-09-23T07:46:43+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-ce-unique` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-23T07:48:53+08:00 |

## The question, verbatim

> For the product maximal commutative subalgebra C of the matrix algebra M_iota(C) spanned by a family p_s of pairwise orthogonal idempotents with sum 1 and trace 1 (the note's unit axes), and the trace-preserving conditional expectation E_C(V) = sum_s tr(p_s V) . p_s onto C --- prove at kernel grade (Lean 4/Mathlib, 0 sorry, no custom axiom) that E_C is the unique map with the defining properties, i.e. that the reduction item the note still states in prose is a theorem: (U1) any map E with range in C, which preserves the trace and is left-linear over C (E (p_t X) = p_t * E X) equals E_C; (U2) the trace-weighted sum satisfies the normal equations --- its residual is trace-orthogonal to every axis, tr (p_t * (X - E_C X)) = 0; (U3) any map with range in C that fixes every axis and is self-adjoint for the Hilbert-Schmidt pairing equals E_C --- the route the note takes through P_C = E_C, with no trace-preservation hypothesis; (U4) any map with range in C that fixes the identity and is linear over C on both sides equals E_C --- no trace hypothesis is used, only the rank-one normalisation of the axes. Boundary: the algebra is the product MASA of orthogonal idempotents with trace one (unit axes), not an arbitrary subalgebra; nothing is claimed about a general finite-dimensional C*-algebra, about conditional expectations that are not trace-preserving, or about the classification of the exceptional set; the rank-one character of the axes enters U4 as an explicit hypothesis rather than being derived from idempotence plus trace one.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 4 assertion(s) passed every verification channel
- the criterion discharged by: claims U1,U2,U3,U4
- gates and the evidence cited for each: G0-G6 true; G7 derived (anchor discharged)

## What the run established

The trace-preserving conditional expectation onto the product MASA of unit axes is the UNIQUE map with the defining properties: U1 (range in C, trace preservation, left C-linearity), U2 (normal equations), U3 (range in C, fixes the axes, Hilbert-Schmidt self-adjoint -- no trace hypothesis), U4 (range in C, unital, two-sided C-linear -- no trace hypothesis). Four claims, all kernel-verified first round. The reduction item rem:leancoverage left in prose after run 18 is now a theorem; the result is the classical uniqueness of the trace-preserving conditional expectation kernelised in the note's coordinates, not new mathematics. Boundary: product MASA only; U4 carries the rank-one character of the axes as an explicit (redundant) hypothesis.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
