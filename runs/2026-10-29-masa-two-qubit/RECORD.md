# Run 2026-10-29-masa-two-qubit

| | |
|---|---|
| opened | 2026-09-23T16:32:23+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-two-qubit` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-23T16:48:27+08:00 |

## The question, verbatim

> Is the general two-qubit case of the reduced maximisation unconditional, with the exceptional set exhibited? Three sentences: at n=2, is the reduction of the diagonal mass Phi_V to a per-site quadratic form proved for every two-local V with no genericity hypothesis; is the maximiser the top eigenvector of a sum of two rank-one symmetric operators, with the Rayleigh bound and an explicit spectral-gap drop; and is the exceptional set on which the maximiser fails to be unique exactly the discriminant locus of the Gram operator Gamma^T Gamma, exhibited as the zero set of a nonzero polynomial with empty interior and dense complement?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertion(s) passed every verification channel
- the criterion discharged by: A1,A2,A3
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 A1,A2,A3; G3 artifacts/out/TWOQ.json; G4 ar verify: verified=3 failed=0 open=0; G5 review/REVIEW.md; G6 A1,A2,A3; G7 anchor

## What the run established

The general two-qubit case of the reduced maximisation is unconditional, with its exceptional set exhibited, at kernel strength. For every two-local coupling V the reduction of the diagonal mass is a per-site quadratic form whose matrix is a sum of two rank-one symmetric operators, with the maximiser its top eigenvector and the Rayleigh bound; in the field-free case the maximum is the top eigenvalue of the Gram operator Gamma^T Gamma, attained at the top singular pair, with an explicit spectral-gap drop inequality and uniqueness off a simple top eigenvalue; and the exception is exactly the zero set of the Vandermonde-square polynomial in the eigenvalues of the Gram operator, nonzero, empty-interior and dense-complement. The numeric artifact rebuilds Phi_V from the definition in exact rational arithmetic and fires the constructive teeth: a datum placed exactly on the degenerate locus gives exactly two maximiser directions, a generic datum exactly one.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
