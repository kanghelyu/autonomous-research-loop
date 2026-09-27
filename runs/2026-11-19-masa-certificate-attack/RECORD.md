# Run 2026-11-19-masa-certificate-attack

| | |
|---|---|
| opened | 2026-09-24T05:26:01+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-certificate-attack` |
| status | closed |
| terminal state | **EXHAUSTED** |
| closed | 2026-09-24T12:04:31+08:00 |

## The question, verbatim

> From the definition (matrices, projections, traces) and independently of the earlier runs' scripts, do the six family certificates' statements hold at their stated points, and is each stated point a maximiser of the stated functional on the stated domain? Report every discrepancy exactly, with its layer.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **EXHAUSTED**
- terminal reason: wall-clock budget exhausted (398 min against 240); every gate closed and every claim verified before the terminal was recorded
- the criterion discharged by: R1, R2, R3 (verified; R1 kernel, R2/R3 exact numeric and symbolic)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 R1,R2,R3 frozen; G3 artifacts/out/CERTAUTH.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 R1,R2,R3; G7 ar anchor --met

## What the run established

The independent audit of the six certified graph instances and the pure-field control, re-derived from the definition (matrices, rank-one product projections, squared traces) without importing the earlier scripts: R1 makes the refutation unrescuable (a point with a strictly higher witness fails the drop at that witness for every non-negative modulus), R2 is the audit table (definition-level values at each stated point, the exact rational witness above it where the stated point is not a maximiser, the margin at the modulus), R3 is the sharpness (the same routine refutes the chain and the star and confirms the one-bond, the triangle, the disjoint bonds and the four-cycle, with the pure-field control pinning the modulus from both sides). The terminal is EXHAUSTED only because the engine's wall-clock budget ran out while the run was parked; the science closed.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
