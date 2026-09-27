# Run 2027-03-05-masa-multimax-zero

| | |
|---|---|
| opened | 2026-09-24T22:30:36+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-multimax-zero-criterion` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T22:57:40+08:00 |

## The question, verbatim

> Row (FD) (run `ar-run-masa-multimax-fraction-regular`) finds exact zero multi-maximiser fractions for `C_6`, `K_{3,3}`, the 3-prism and `K_5` on its boxes, and attributes them to structure: if every field lies on the coupling axis then the all-axis tuple strictly dominates every other tuple, so the maximiser is unique. Turn that attribution into a criterion: state and prove the exact necessary-and-sufficient condition on the declared box under which the multi-maximiser fraction is ZERO, for arbitrary graph and field, and decide whether the condition is exactly `all fields on the coupling axis` or strictly weaker. Then give the exact smallest multi-maximiser fraction attained when the condition fails, on a declared box, as a rational.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: ar finish reached SOLVED with all seven gates closed and battery verified=3 failed=0 open=0 at symbolic scope
- the criterion discharged by: Z1, Z2, Z3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 Z1,Z2,Z3 frozen; G3 artifacts/out/MMZ.json; G4 ar verify verified=3 failed=0 open=0; G5 review/REVIEW.md; G6 Z1,Z2,Z3; G7 ar anchor --met

## What the run established

Exact criterion for a ZERO multi-maximiser fraction on the declared boxes: zero iff the box has no off-axis field or the graph has no coupling; smallest positive fraction on BOX_A is 1/6, attained exactly by the single-coupling graphs
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
