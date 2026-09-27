# Run 2026-12-23-masa-adversary-three-degree

| | |
|---|---|
| opened | 2026-09-24T17:02:41+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-adversary-three-degree` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T17:15:33+08:00 |

## The question, verbatim

> Declare the box first, then search for a drop failure on the graph classes with three or more distinct coupling degrees, where `maximiser-two-degree`'s one-parameter reduction has no analogue. Box: `N = 5` sites with degree multiset `(2,2,1,1,0)` and `N = 6` sites with `(3,2,1,1,1,0)`, edge couplings rational on a declared grid, uniform field `(beta,0,alpha)` with `beta/alpha > 3/4`; exact rational arithmetic. Report the box, the exact number of maximisers, and every drop-failure witness with its exact margin -- or, for the negative result, the box counts and the exact stratification. Do not report `min_i rho_i <= 0` as a drop failure: they are different statements.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the declared pool of the two three-degree graph classes was decided exactly with 0 drop failures and the two strata cross-tabulated, and the pool gap to the family was certified by datum; 3/3 claims verified
- the criterion discharged by: T1, T2, T3 (symbolic identity and finite exact rational scope; no kernel claim)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 T1,T2,T3 frozen; G3 artifacts/out/DEG3I.json,DEG3C.json,DEG3G.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 T1,T2,T3; G7 ar anchor --met

## What the run established

Declared three-degree box (G5 degrees 2,2,1,1,0 and G6 degrees 3,2,1,1,1,0, 16 data, exact pool of 6 rational in-plane directions swept at 7776 and 46656 tuples): 0 drop failures, all 16 data with a unique pool maximiser, exact pool constant in [307998/2656777, 29/4], 14 of 16 data with a non-positive declared margin on the HIGH-degree sites while carrying the drop (cross-tab 14/2/0/0), and a pool-gap certificate showing the declared refinement beats the pool at 4 of 16 data
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
