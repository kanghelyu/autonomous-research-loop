# Run 2027-01-28-masa-sigma-half-opt

| | |
|---|---|
| opened | 2026-09-24T18:32:44+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-sigma-half-optimality` |
| status | closed |
| terminal state | **EXHAUSTED** |
| closed | 2026-09-24T18:36:22+08:00 |

## The question, verbatim

> Row (DJ) (run `ar-run-masa-ratio-R-general`) proves the optimal constant for a general two-site term is `(sigma_max/2) R` with `R = 2|D_a D_b|/(D_a^2 + D_b^2)` and that `inf R = 0` over the declared cone family is NOT attained. Decide whether `(sigma_max/2) R` is the OPTIMAL constant (not merely an upper bound) at every maximiser of a declared class, or exhibit the exact datum and maximiser where a strictly smaller constant suffices, with the exact margin. Also decide whether `sigma_max` can be replaced by a smaller spectral quantity (e.g. the largest singular value restricted to the admissible displacement cone) and give the exact improvement.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **EXHAUSTED**
- terminal reason: the engine's verdict is EXHAUSTED: all six claims failed the battery at finite scope although the run's own Lean file compiles with 0 errors and 0 warnings and the run's exact channel's six decisions (V1-V6) are all ok. The disagreement between the engine's finite channel and the run's artifact is unresolved and is filed as ISSUE-2 (engine). The mathematics is preserved on disk: the identity on the budgets, the attainment on the balanced class, the exact margin (|A|-|B|)^2 and the cone-restricted improvement factor 2.
- the criterion discharged by: none: the battery refuted all six candidates
- gates and the evidence cited for each: G0-G5 recorded in progress.log; G6 awarded by hand before the finish attempt failed; G7 unmet (the battery refuted the cited claims)

## What the run established

the half-sigma constant of row (DJ) was separated into an identity on saturated budgets, an attainment on the balanced class, an exact margin (|A|-|B|)^2 off it and a strictly smaller cone-restricted spectral quantity with improvement factor 2 at the declared coupling diag(2,1); 120 declared pairs, 0 identity violations, 18 equality points all balanced, margin exactly 1 at (A,B) = (1,2) -- all of it in exact arithmetic, with the Lean file compiling clean, but the engine's battery refuted all six candidates and the disagreement is unresolved
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
