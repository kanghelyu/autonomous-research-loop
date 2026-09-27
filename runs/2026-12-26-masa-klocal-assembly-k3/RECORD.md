# Run 2026-12-26-masa-klocal-assembly-k3

| | |
|---|---|
| opened | 2026-09-24T17:32:58+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-klocal-assembly-k3` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T17:36:44+08:00 |

## The question, verbatim

> Row (BZ) (run `ar-run-masa-drop-half-unconditional`, claim U3) proved that for general `k >= 3` the term-level square-root order is dominated by no linear form, and named the missing ingredient exactly: "a class-level assembly of the per-term bounds into one positive constant for general K-local V", with row (BP)'s L3 as the conjunct that fails. On a DECLARED class of three-site terms (state the class: rank-one `M_T = m u_T u_T^T` at rational unit vectors, and any further restriction you impose), either (a) exhibit such an assembly -- a single positive constant `c` with `F(y) <= F(x) - c sum_i (1-(x_i.y_i)^2)` at every maximiser and every `y` of the class -- or (b) exhibit the exact obstruction: a datum of the class together with the exact pair of per-term bounds whose assembly is infeasible, i.e. the linear program over the `t_i` that has no positive optimum. Report the class, the exact programme, and its exact optimum; (a) and (b) are both complete deliveries.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: four kernel claims R1..R4 all verified at kernel scope by the battery (verified=4 failed=0), each with exact-arithmetic decisions and its own tooth; the run delivers BOTH halves the frozen question offers -- the class-level assembly with its exact constant m/3 and the per-term programme's exact optimum 0 -- and keeps them apart as statements about different objects
- the criterion discharged by: R1, R2, R3, R4 (kernel scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 R1..R4 frozen; G3 artifacts/out/K3ASM.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 R1..R4; G7 ar anchor --met

## What the run established

on the declared rank-one three-site class the assembly EXISTS with the exact optimal constant m/3 -- 3 s1s2s3 <= s1^2+s2^2+s3^2 on the cube, proved WITHOUT any square root because the class is a product, sharp because the all-unaligned datum attains it (exact infimum 1/3 at (0,0,0) over 729 cube points) -- while the per-term programme sum t_i >= c sum sqrt(t_i) has exact optimum 0 and no positive optimum (witness t_i = (c/2)^2 for every c > 0, objective decaying 1/2 -> 1/64, two-site control feasible at every scale); so 'the assembly is missing' is true of the per-term route and false of the class
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
