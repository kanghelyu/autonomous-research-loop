# Run 2027-01-11-masa-independent-boxa

| | |
|---|---|
| opened | 2026-09-24T17:21:02+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-independent-box-a-census` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T17:29:59+08:00 |

## The question, verbatim

> Independent recomputation of row (BU)'s census, by a method that does not import, copy or read any script of `ar-run-masa-adversary-drop-failure`. On the same declared box (`n = 3` path, axis fields of magnitude `{1,2,3}`, rank-one Pauli couplings `c e_alpha e_beta^T`, `c in {0,1,2}`, `|A| = 263169`, decided at the 27 axis triples), recompute from the definitions: the number of data with a unique maximising axis triple, the number with two or more, the number with `min_i rho_i <= 0`, and the number carrying the drop at the exact pool constant. Compare against 204147 / 59022 / 247698 / 188676 and against the pool-constant range `[1/3, 35/3]`. A disagreement is the deliverable: give the exact datum where the two censuses differ and decide by hand which is right. Declare your exact enumeration and your maximiser certification criterion before running.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the declared box of row (BU) was recomputed from the definitions by a second independently written implementation and reproduces all four counts and the pool-constant interval at datum level, with both cross-checks closing; 2/2 claims verified
- the criterion discharged by: V1, V2 (finite exact integer/rational scope; no kernel claim)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 V1,V2 frozen; G3 artifacts/out/IBAC.json; G4 ar verify 2/2; G5 review/REVIEW.md; G6 V1,V2; G7 ar anchor --met

## What the run established

Independent recomputation of row (BU) declared box (n=3 path, magnitudes {1,2,3}, rank-one Pauli couplings, 263169 data) from the definitions by a second implementation: 204147 unique / 59022 multi / 247698 with min rho <= 0 / 188676 unique-and-nonpositive / pool constant in [1/3, 35/3], all matching row (BU); cross-checks residual 0 at 972 matrix evaluations and 16 of 16 midpoints attaining the maximum; two bugs of the new code were caught by the checks and are reported
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
