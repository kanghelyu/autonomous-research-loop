# Run 2026-11-06-masa-onebond-drop

| | |
|---|---|
| opened | 2026-09-23T20:39:46+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-onebond-drop` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-23T20:52:39+08:00 |

## The question, verbatim

> On the certified symmetric slice of the one-bond family that run `2026-11-04-masa-onebond` delimits -- `h_a = h_b = (β, 0, α)`, `α, β > 0`, `β/α > 3/4`, `t* = 3/4`, datum `C = (α + 3β/4)(β − 3α/4)(25/16)/(3/4)` -- does the drop `eq:drop` of Problem `op:RH` hold, with the explicit modulus `c* = 25α²/32 + 625αβ/384 − 25β²/32`, at the tilted maximiser, kernel grade in Lean/Mathlib at `n = 3`, in the form the certificates support (the diagonal one-variable family and the exact axis pool), with the failure boundary `12β² − 25αβ − 12α² = 0` (where `c* = 0`) and the field tuple's failure written into the statements?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertion(s) passed every verification channel
- the criterion discharged by: C1, C2, C3 (kernel scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1,C2,C3 frozen; G3 artifacts/out/ONEBONDK.json,lean/round1/C1.lean; G4 ar verify 3/3; G5 review/REVIEW.md; G6 C1,C2,C3; G7 ar anchor --met

## What the run established

On R47's certified symmetric one-bond slice the drop of eq:drop holds with the explicit modulus c* along the diagonal one-variable family, its excess over c* is the exact square (4beta-3alpha)(4alpha+3beta)(3t-4)^2/(384(1+t^2)) vanishing only at the complementary axis t=4/3, the modulus is positive exactly below the failure boundary 12beta^2-25alphabeta-12alpha^2=0, and the boundary is the locus c*=0 -- all three kernel in a fresh import Mathlib file (0 errors, 0 warnings) with seven refuted teeth in an exact-rational channel.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
