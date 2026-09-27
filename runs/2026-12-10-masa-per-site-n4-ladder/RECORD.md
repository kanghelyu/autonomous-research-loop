# Run 2026-12-10-masa-per-site-n4-ladder

| | |
|---|---|
| opened | 2026-09-24T17:04:03+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-per-site-n4-ladder` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T17:10:10+08:00 |

## The question, verbatim

> Extend the multi-coupling ladder (row (BN): the `n = 3` path with two independent couplings, exact trajectory `A^2 <= (2 sqrt 2 - 1) p_1^2`) to the `n = 4` path with three independent couplings `c_1, c_2, c_3` on the three consecutive bonds. Is the intermediate-site margin exactly the sum of the incident couplings' contributions, `rho_i = gamma_i - sum_{e contains i} c_e^2 kappa_e` (the shape row (BN) found at `n = 3`), does the per-site domination survive with the same modulus shape, and what is the exact trajectory of `min_i rho_i <= 0` for the three-coupling case? Declare the box before any scan; give the exact trajectory or the theorem that the minimum is never attained, and report the two separately.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: five kernel claims S1..S5 all verified at kernel scope by the battery (verified=5 failed=0), each with an exact-rational decision on a box declared before the scan and its own tooth; the run answers both clauses of the frozen question and reports the trajectory and the non-attainment separately
- the criterion discharged by: S1, S2, S3, S4, S5 (kernel scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 S1..S5 frozen; G3 artifacts/out/LADDER4.json; G4 ar verify 5/5; G5 review/REVIEW.md; G6 S1..S5; G7 ar anchor --met

## What the run established

the ladder's second rung keeps the modulus shape verbatim: rho_i = gamma_i - 2 sqrt2 S_i with S_i the incident sum, so the four-site margins are A^2 - (2 sqrt2 - 1) p^2, B^2 - (2 sqrt2 - 1)(p^2+q^2), C^2 - (2 sqrt2 - 1)(q^2+r^2), D^2 - (2 sqrt2 - 1) r^2, with TWO interior sites now carrying sums; the exact trajectory of min_i rho_i <= 0 is the disjunction of the four per-site trajectories (an iff), and it is never ATTAINED on rational data with non-zero incident sum because 2 sqrt2 - 1 is irrational (a theorem, not a scan)
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
