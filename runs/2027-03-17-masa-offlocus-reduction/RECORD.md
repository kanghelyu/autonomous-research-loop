# Run 2027-03-17-masa-offlocus-reduction

| | |
|---|---|
| opened | 2026-09-25T01:00:17+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-offlocus-two-site-reduction` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T01:04:22+08:00 |

## The question, verbatim

> The campaign's drop half is a theorem on the rank-one locus of the coupling matrix, and off that locus only one datum has been examined (row (FG), run ar-run-masa-oprh-drop-conjunct-named). Question: reduce the general two-site problem to a normal form that makes the drop conjunct decidable. For F = (field part) + n_a^T M n_b with M a general traceless coupling matrix, write the singular value decomposition M = U diag(sigma_1, sigma_2, sigma_3) V^T and decide, symbolically and exactly, the condition on (sigma, the two field axes h_a, h_b and their magnitudes) under which the drop conjunct of equation (eq:drop) holds at the maximiser with a positive modulus. The reduction must say explicitly how each of the three singular values enters; the rank-one case (sigma_2 = sigma_3 = 0) must reproduce the campaign's known positive result and the rank-two case sigma_1, sigma_2 > 0 the known 18/25 versus 32/25 failure of the substitute route. Decide the condition on a declared box of (sigma, h_a, h_b) with exact arithmetic and report the per-datum verdicts. Deliverable: the normal form, the condition, the box, the per-datum table and the control's reproduction.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the general two-site problem has the exact SVD normal form; the drop is decided by the centred criterion S_centred <= sigma with c* = sigma - S_centred; both controls reproduced (aligned rank-one c* = sigma + ||M||_F^2/2; rank-two M0 c* = sigma - 2 beta^2/sigma with 32/25); 3/3 claims verified
- the criterion discharged by: R1, R2, R3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 R1,R2,R3 frozen; G3 artifacts/out/REDUCTION.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 R1,R2,R3; G7 ar anchor --met

## What the run established

SVD normal form + exact centred criterion + both controls + a 175-data declared box (79 maximiser / 96 not)
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
