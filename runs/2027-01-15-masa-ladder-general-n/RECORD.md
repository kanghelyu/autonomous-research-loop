# Run 2027-01-15-masa-ladder-general-n

| | |
|---|---|
| opened | 2026-09-24T18:10:51+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-ladder-general-n-closed` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T18:12:17+08:00 |

## The question, verbatim

> Row (CE) (run `ar-run-masa-per-site-n4-ladder`) proves the `n = 4`, three-coupling ladder keeps the modulus shape `A_i^2 - (2 sqrt2 - 1) S_i` verbatim and that the trajectory of `min_i rho_i <= 0` is the disjunction of the four per-site trajectories, an iff. Give the closed form for general `n`: for the path with `n-1` independent couplings, the exact per-site margin at each site as a function of the two incident couplings and the position index, the exact number of binding sites, and the exact trajectory as a disjunction over sites. Prove the general-`n` form in kernel scope if the algebra allows, or state the exact `n` at which the pattern first fails and the datum witnessing the failure.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertions (N1,N2,N3) passed every verification channel at symbolic strength; the general-n form of row (CE)'s ladder is given with its position-indexed incident sum, its disjunctive trajectory, the exact binding count, and the structural answer that no n fails
- the criterion discharged by: N1, N2, N3 (symbolic scope; exact-rational channel scripts/lgn_check.py)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 N1,N2,N3 frozen; G3 artifacts/out/LGN.json; G4 ar verify 3/3 verified at symbolic; G5 review/REVIEW.md; G6 N1,N2,N3; G7 ar anchor --met

## What the run established

General-n form of the ladder of row (CE) (which proved n = 4): on the n-site path with n-1 independent couplings c_1..c_{n-1}, the incident square sum at site i is position-indexed, S_1 = c_1^2, S_i = c_{i-1}^2 + c_i^2 for 1 < i < n, S_n = c_{n-1}^2 (c_0 = c_n = 0), the per-site margin is rho_i = A_i^2 - (2 sqrt2 - 1) S_i, and the trajectory is {min_i rho_i <= 0} = OR over i of {A_i^2 <= (2 sqrt2 - 1)(c_{i-1}^2 + c_i^2)}, a union of n CYLINDERS; the assembly identity is the general-n telescoping sum_i S_i d_i = sum_e c_e^2 (d_e + d_{e+1}), checked exactly for n = 4..8; the binding sites are the maximisers of S_i (from the monotonicity rho(A,S) - rho(A,T) = (2 sqrt2 - 1)(T - S)) with exact count #{i : S_i = max_j S_j} -- equal to n - 2 for equal couplings and n >= 3, and 2 for n = 2; and the pattern NEVER fails at any n because the site reduction is local
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
