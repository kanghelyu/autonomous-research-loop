# Run 2026-12-28-masa-per-site-n5-ladder

| | |
|---|---|
| opened | 2026-09-24T17:37:11+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-per-site-n5-ladder` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T17:55:59+08:00 |

## The question, verbatim

> Extend the ladder past row (BN) (`n = 3` path, two independent couplings, exact trajectory `A^2 <= (2 sqrt 2 - 1) p_1^2`) and past the `n = 4`, three-coupling rung: on the `n = 5` path with four independent couplings `c_1..c_4` on consecutive bonds, is the intermediate-site margin exactly `rho_i = gamma_i - sum_{e contains i} c_e^2 kappa_e` with each site charged by its incident couplings, and what is the exact trajectory of `min_i rho_i <= 0`? Declare the box before scanning; give the exact trajectory or the theorem that the minimum is never attained. Also decide the `n`-step form: for the path with `n-1` independent couplings, does `min_i rho_i` have a closed form in `n`?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: five kernel claims S1..S5 all verified at kernel scope by the battery (verified=5 failed=0), each with exact-arithmetic decisions and its own tooth; the run answers the five-site clause, the trajectory clause and the n-step-form clause, declining the value's closed form with the reason
- the criterion discharged by: S1, S2, S3, S4, S5 (kernel scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 S1..S5 frozen; G3 artifacts/out/N5LAD.json; G4 ar verify 5/5; G5 review/REVIEW.md; G6 S1..S5; G7 ar anchor --met

## What the run established

at the n=5 rung the assembly is the same charged-degree identity with four edges (S1) and the per-site trajectory the same iff (S2), so each site is charged by its incident couplings with the three interior sites carrying the pairwise sums; the interior sum strictly exceeds the endpoint's when the shared coupling is non-zero (S4), so at equal fields the interior binds (276/276); the exact trajectory of the five-site minimum is the disjunction of the five per-site trajectories (S3); the n-STEP FORM is that the same existential criterion decides every rung with no n in it (S5), while the VALUE has no closed form in n beyond the minimum over the n site-forms because the data enter through the incident sums; the minimum is never attained on rational data with non-zero incident sum (0 exact zeros, 22384 degenerate ones counted separately)
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
