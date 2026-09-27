# Run 2026-12-27-masa-sqrt-vs-linear

| | |
|---|---|
| opened | 2026-09-24T17:56:28+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-sqrt-vs-linear-sharp` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T17:59:54+08:00 |

## The question, verbatim

> Sharpen claim U3 of row (BZ) (run `ar-run-masa-drop-half-unconditional`): it proves that for every `M` there are positive `d` with `M sum_i d_i < sum_i sqrt(d_i)`, i.e. no linear form dominates the square-root order. Give the EXACT region of the cone: for a `k`-site term, the exact set `{M : M sum d_i >= sum sqrt(d_i) for all positive d}` (for `k = 2, 3` and general `k` if you can), together with the exact best constant `M*` and the exact extremal `d` attaining equality. State whether `M* = 1` is attained and at which `d`, and give the exact optimal constant in the inequality `sum sqrt(d_i) <= M sum d_i` restricted to the cone `sum d_i <= D`.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: five kernel claims Q1..Q5 all verified at kernel scope by the battery (verified=5 failed=0), each with exact-arithmetic decisions; the run answers the region, the best constant and the extremal datum as three separate objects and names the cone where M* = 1 lives
- the criterion discharged by: Q1, Q2, Q3, Q4, Q5 (kernel scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 Q1..Q5 frozen; G3 artifacts/out/SQTL.json; G4 ar verify 5/5; G5 review/REVIEW.md; G6 Q1..Q5; G7 ar anchor --met

## What the run established

the region {M : for all positive d, M sum d >= sum sqrt(d)} is EMPTY for every k >= 1 (witness d_i = (1/(2|M|+1))^2 for every M), so no best constant exists and no extremal datum attains equality; on the cone d >= 1 the domination holds with M = 1, M = 1 is optimal, and the equality is attained exactly at d = (1,...,1); on the slice sum d = D the ratio is at most sqrt(k/D) by Cauchy-Schwarz, attained at the equal split, while the cone sum d <= D has no maximum (ratio unbounded: 2,4,8,16,32 along the scales)
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
