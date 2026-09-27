# Run 2026-11-10-masa-twobond-drop

| | |
|---|---|
| opened | 2026-09-23T21:17:12+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-twobond-drop` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-23T21:36:06+08:00 |

## The question, verbatim

> For the two-bond anisotropic chain `V = Σ_{i=1}^{3} h_i·σ^{(i)} + c₁·σ_a^z⊗σ_b^z + c₂·σ_b^z⊗σ_c^z` at `n = 3`, with arbitrary local fields and two adjacent rank-one couplings, does the drop `eq:drop` of Problem `op:RH` hold with an explicit modulus at the maximiser on a certified symmetric slice — kernel grade in Lean/Mathlib — and what is the exact boundary condition on the data at which that modulus vanishes?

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
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1,C2,C3 frozen; G3 artifacts/out/TWOBONDK.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 C1,C2,C3; G7 ar anchor --met

## What the run established

The two-bond chain's diagonal drop is kernel on the certified symmetric slice with the same explicit modulus c*=25a^2/32+625ab/384-25b^2/32 and the failure boundary 12b^2-25ab-12a^2=0; the trace factorisation shows the two couplings enter as separate squares (C=c1^2+c2^2), correcting the plan's combined-square form.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
