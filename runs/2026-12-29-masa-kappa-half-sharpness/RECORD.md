# Run 2026-12-29-masa-kappa-half-sharpness

| | |
|---|---|
| opened | 2026-09-24T17:28:28+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-kappa-half-sharpness` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T17:32:38+08:00 |

## The question, verbatim

> Row (BX) (run `ar-run-masa-klocal-product-class-drop`, claims D3/D4) proves that the exact interaction constant of a two-site factorising term is the HALF-sum `|c_T|/2`, attained when the displacement is orthogonal to the term's axis, and that the un-halved reading over-charges by 2 and manufactures a spurious `rho = -1/4 < 0`. Is `|c_T|/2` the exact OPTIMAL constant for a two-site factorising term at EVERY maximiser of the declared class (not only on the pool where it was verified), or is there a maximiser at which the optimal constant is strictly smaller? Give the exact optimal constant as a function of the term and the maximiser, or the exact datum and maximiser where it is smaller, with the exact margin.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: six kernel claims W1..W6 all verified at kernel scope by the battery (verified=6 failed=0), each with exact-arithmetic decisions and its own tooth; the run answers the frozen question with the exact function kappa* = (|c|/2)R and an exact datum with its margin, and preserves (BX)'s exactness by identifying the cones for which the half is optimal
- the criterion discharged by: W1, W2, W3, W4, W5, W6 (kernel scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 W1..W6 frozen; G3 artifacts/out/KAPPA.json; G4 ar verify 6/6; G5 review/REVIEW.md; G6 W1..W6; G7 ar anchor --met

## What the run established

the optimal constant against (BX)'s shape kappa(d_a+d_b) is kappa* = (|c|/2) R with R = 2|Delta_a Delta_b|/(Delta_a^2+Delta_b^2); the AM-GM equality case is |A| = |B|, so the half is ATTAINED exactly on the diagonal of the displacement cone and is the optimal UNIFORM constant over any pool containing the diagonal (20 equality points = the 20 diagonal points on the declared box of 120); off the diagonal R < 1 strictly (100 points), so at a maximiser whose admissible cone misses the diagonal the optimal constant is strictly smaller, the exact datum (1,2) giving R = 4/5, optimum 2|c|/5 and margin |c|/10; the declared line cones give R = 2k/(1+k^2), equal to 1 exactly at k = 1
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
