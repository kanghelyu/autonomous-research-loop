# Run 2027-02-15-masa-margin-sign-measure

| | |
|---|---|
| opened | 2026-09-24T21:47:48+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-margin-sign-measure` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T21:54:02+08:00 |

## The question, verbatim

> Quantify row (DS)'s split on a declared box: compute the exact measure (or exact rational bounds) of `{min_i rho_i <= 0}` and of `{min_i rho_i > 0}` in the box's parameter space, for the star and for the path of row (DS), and state the exact fraction. Then decide whether the `min_i rho_i > 0` stratum is thin in the sense of row (BY)'s reading (d) --- contained in a proper algebraic subset --- or has non-empty interior, giving the exact boundary. A stratum that is not thin must be reported as such, since it would mean the sufficient certificate's validity region is not small.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3/3 claims verified at symbolic: the reciprocal identity, the star's exact measure identity in Q(sqrt2), and the 23328-slice census with its exact fractions and the thinness verdict
- the criterion discharged by: M1, M2, M3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 criteria frozen (M1..M3); G3 artifacts/out/MSM.json (+MSM.probe); G4 ar verify verified=3 failed=0 open=0; G5 review/REVIEW.md; G6 M1..M3; G7 anchor --met M1..M3

## What the run established

on the declared 1-dimensional slice parameter space the {min_i rho_i > 0} stratum has positive measure on 52 of 23328 slices (exact fractions 0.00098485 and 0.00102780); it is open and non-empty, so it is NOT thin in (BY)'s reading (d), while its measure is about 0.1% of the box
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
