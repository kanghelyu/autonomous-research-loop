# Run 2027-01-29-masa-ladder-n-general

| | |
|---|---|
| opened | 2026-09-24T18:49:52+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-ladder-n-general-couplings` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T18:52:03+08:00 |

## The question, verbatim

> Row (DK) (run `ar-run-masa-ladder-general-n-closed`) closes the uniform-coupling ladder with the position-indexed incident sum `S_1 = c_1^2`, `S_i = c_{i-1}^2 + c_i^2`, `S_n = c_{n-1}^2`. Extend it to couplings that are not uniform in the site index in a stronger sense: on the `n`-site path with an arbitrary positive coupling vector, give the exact binding-site criterion (which site minimises `rho_i`, as a function of `A_i` and the adjacent couplings), the exact number of binding sites, and the exact trajectory of `min_i rho_i <= 0`. Prove the criterion in kernel scope if the algebra allows, or state the exact `n` and the exact datum at which the uniform-case pattern first fails.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertions (L1,L2,L3) passed every verification channel at symbolic strength; the exact binding-site criterion for arbitrary couplings and data is argmin_i rho_i = argmax_i[K S_i - A_i^2], and the uniform-case pattern first fails at n = 3 with the exact datum c = (1,1), A = (1,3,1)
- the criterion discharged by: L1, L2, L3 (symbolic scope; exact channel scripts/lng_check.py)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 L1,L2,L3 frozen; G3 artifacts/out/LNG.json; G4 ar verify 3/3 verified at symbolic; G5 review/REVIEW.md; G6 L1,L2,L3; G7 ar anchor --met

## What the run established

On the n-site path with an ARBITRARY positive coupling vector and arbitrary data, with rho_i = A_i^2 - K S_i, K = 2 sqrt 2 - 1 = 1.828427... and S_i = c_{i-1}^2 + c_i^2 (c_0 = c_n = 0), the EXACT BINDING-SITE CRITERION is argmin_i rho_i = argmax_i [K S_i - A_i^2], the binding sites being exactly {i : A_i^2 <= K S_i} of count #{i : A_i^2 <= K S_i}. Row (DK)'s per-site identity rho(A,S) - rho(A,S') = K(S' - S) compares margins at the SAME A, so its summary that 'the binding sites are the maximisers of S_i' is the EQUAL-A_i case only; with unequal A_i the cross-site comparison is between K S_i - A_i^2, and the exact boundary between the two criteria is A_j^2 - A_i^2 = K(S_j - S_i). THE UNIFORM-CASE PATTERN FIRST FAILS AT n = 3, at the exact rational datum c = (1,1), A = (1,3,1): at n = 1 there is no comparison, at n = 2 the incident sums coincide (S_1 = S_2 = c_1^2) so no datum can separate the criteria, while at n = 3 that datum has S = (1,2,1) -- maximal at the interior site 2 -- but rho = (2 - 2 sqrt 2, 11 - 4 sqrt 2, 2 - 2 sqrt 2) = (-0.8284..., 5.3431..., -0.8284...), whose MINIMISER is sites 1 and 3: the site with the LARGEST incident sum has the LARGEST margin. The certificates are exact and rational: rho_2 - rho_1 = 9 - 2 sqrt 2 > 0 because 9 > 2 sqrt 2 (81 > 8), and rho_1 < 0 because 1 < 2 sqrt 2 - 1 (16 < 32). The trajectory for arbitrary couplings and data remains the union of n cylinders {min_i rho_i <= 0} = OR_i {A_i^2 <= K(c_{i-1}^2 + c_i^2)}, and the count is data-dependent -- 2 at the failing datum against the max-S reading's 1 -- so it is not a function of n alone. KERNEL: lane T is symbolic; the kernel-cheap targets are the per-site shape, the per-site monotonicity identity and the position-indexed incident sums
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
