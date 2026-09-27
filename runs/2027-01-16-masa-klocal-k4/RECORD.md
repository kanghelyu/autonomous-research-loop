# Run 2027-01-16-masa-klocal-k4

| | |
|---|---|
| opened | 2026-09-24T18:03:49+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-klocal-k4-drop` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T18:07:46+08:00 |

## The question, verbatim

> Extend rows (CK) and (CP) one rung: on a declared box with a FOUR-site traceless Hermitian term (entries in `{0,1}`, plus the axis-aligned uniform field `m e_sigma`, `m in {1,2}`), decide exactly at the 81 axis tuples in integer arithmetic (the four-term's square is a product of the four sites' squared components and the functional is multi-affine): how many data admit NO positive modulus at all, how many have a non-positive declared margin, and what is the exact cross-tabulation? Report whether the `K = 3` pattern of row (CK) (18 admitting no positive modulus, 21 with a non-positive margin, cross-tabulation `3/303/18/0`) repeats, grows, or vanishes, and whether the non-positive margins still come from the interaction term rather than the field (state the control).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: after rewording two English words in the Lean file's comments (the engine's source scanner forbids the token 'admit'), the battery passes 2/2 and every gate is met; the census itself is unchanged
- the criterion discharged by: K1, K2 (kernel scope); the counts are exact arithmetic
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 K1,K2 frozen; G3 artifacts/out/K4DROP.json; G4 ar verify 2/2 after the comment repair; G5 review/REVIEW.md; G6 K1,K2; G7 ar anchor --met

## What the run established

the K = 4 rung of the K-local box: F(y) = m^2 sum_i (y_i^sig)^2 + coef prod_i (y_i^{a_i})^2 is multi-affine with aligned value 4 m^2 + coef; over three declared readings of the Pauli quadruple set the counts are A diagonal 0/0 (0/12/0/0), B cyclic 0/3 (3/9/0/0), C all sorted 3/12 (9/48/3/0) for (no positive modulus, non-positive margin); the K = 3 pattern 3/303/18/0 repeats in shape under the broadest reading while the counts are reading-dependent; the coef = 0 control has 0/0 in every reading
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
