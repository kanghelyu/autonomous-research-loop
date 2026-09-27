# Run 2026-11-07-masa-varfield-cube

| | |
|---|---|
| opened | 2026-09-23T19:44:16+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-varfield-cube` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-23T19:57:38+08:00 |

## The question, verbatim

> For the variable-field anisotropic Ising chain (`V = Σ_i h_i·σ_i^x + Σ_i J_i·σ_i^z⊗σ_{i+1}^z`, site-dependent fields and couplings), is the cube reduction of the uniform-chain and graph passages still kernel-true: does `Φ_V/2^n` depend on the axes only through `(x_i², z_i²)`, does the third component vanish at every maximiser under positive fields, and do cube maximisers and `(R P²)^n` maximisers correspond in both directions, with the strict-uniqueness boundary written into the statement?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertion(s) passed every verification channel
- the criterion discharged by: W1,W2,W3 (kernel scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 W1,W2,W3; G3 artifacts/out/VARCUBE.json,lean/round1/C1.lean; G4 W1,W2,W3; G5 review/REVIEW.md; G6 W1,W2,W3; G7 ar anchor --met

## What the run established

The cube-to-product-MASA passage is kernel for the anisotropic Ising chain whose field AND coupling vary from site to site, in a fresh 338-line Lean file that imports Mathlib alone: the functional sees an axis only through (x_i^2, z_i^2) and is nondecreasing in each squared x-component (W1); with h_i != 0 at every site every product-MASA maximiser is flat with x_i^2 = 1 - z_i^2 (W2); and cube maximisers correspond to product-MASA maximisers in both directions, the value is constant on a per-site sign orbit, and under a unique cube maximiser the maximiser set is exactly the flat axis tuples carrying its square profile (W3). All three verified at kernel grade (3/3, 0 errors, 0 warnings, no sorry/axiom) and corroborated by an exact-rational numeric channel with six refuted teeth.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
