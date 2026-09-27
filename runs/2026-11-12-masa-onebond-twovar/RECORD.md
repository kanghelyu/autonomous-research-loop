# Run 2026-11-12-masa-onebond-twovar

| | |
|---|---|
| opened | 2026-09-23T23:17:22+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-onebond-twovar` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-23T23:22:27+08:00 |

## The question, verbatim

> For the one-bond family `V = Σ_{i=1}^{2} h_i·σ^{(i)} + c·σ_1^z⊗σ_2^z` at `n = 2` with the uniform field `h_i = (β, 0, α)` on the certified symmetric slice, does the drop `eq:drop` of Problem `op:RH` hold with the same explicit modulus `c*` for EVERY pair of in-plane axes `n(s_i) = (s_i, 0, 1)/√(1+s_i²)` — not only along the diagonal `s_1 = s_2` — and what is the exact equality set of that drop — kernel grade in Lean/Mathlib?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 4 assertion(s) passed every verification channel
- the criterion discharged by: C1, C2, C3, C4 (kernel scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1,C2,C3,C4 frozen; G3 artifacts/out/TWOVAR.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 C1,C2,C3,C4; G7 ar anchor --met

## What the run established

The one-bond drop at n=2 holds with the same modulus c*=25a^2/32+625ab/384-25b^2/32 for EVERY pair of in-plane axes, not only along the diagonal: the cleared deficit is one polynomial in the mean and the squared half-difference with the tilt factor (4b-3a)(4a+3b) in front, that polynomial is nonnegative on D>=0, its zero set is exactly the two diagonal points (so the diagonal is the binding locus and the drop is tight at the complementary axis), and the diagonal instance reproduces the one-variable remainder of the one-bond/two-bond certificates exactly.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
