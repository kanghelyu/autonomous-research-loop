# Run 2026-12-08-masa-klocal-product-drop

| | |
|---|---|
| opened | 2026-09-24T15:48:45+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-klocal-product-class-drop` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T16:48:46+08:00 |

## The question, verbatim

> On the K-local class on which the per-site factorisation is a THEOREM (run `per-site-klocal`, note row (BP), lemma L1: a two-site term factors as a product of per-site factors), does the per-site domination `F(y) <= F(x) - sum_i [gamma_i - sum_{T contains i} kappa_T] (1 - (x_i . y_i)^2)` hold for every `y`, at every maximiser `x`, with an explicit modulus built from the conditional gap `gamma_i` and the product-term Lipschitz constants `kappa_T` -- i.e. is the Pi1 shape of `2026-11-21-masa-per-site-domination`'s K2 recoverable on this class by the factorisation instead of by the Frobenius-norm charge of L2? Give the exact modulus, and decide `min_i rho_i > 0` on the certified datum. Register `min_i rho_i > 0` as a SEPARATE claim from the domination claim: rows (BL), (BK), (BQ) proved these are two different statements, so a domination theorem is not evidence for the sign.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: six kernel claims D1,D2,D3,D4,S1,S2 all verified at kernel scope by the battery (verified=6 failed=0), each with its own numeric decision and its own tooth; the sign claim is separate and its failure at (1,3) is not a drop failure
- the criterion discharged by: D1, D2, D3, D4, S1, S2 (kernel scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 D1,D2,D3,D4,S1,S2 frozen at 16:19:02; G3 artifacts/out/KPDROP.json; G4 ar verify 6/6; G5 review/REVIEW.md; G6 D1,D2,D3,D4,S1,S2; G7 ar anchor --met

## What the run established

on the factorising K-local class the modulus shape is an identity (D1/D2), the two-site interaction constant is the AM-GM half |c_T|/2 attained (D3), a general k-site term obeys only the square-root order and does not linearise (D4), and min_i rho_i > 0 is a separate statement that fails at (1,3) without being a drop failure (S1/S2)
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
