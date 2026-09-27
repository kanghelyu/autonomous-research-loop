# Run 2026-11-11-masa-anygraph-tilt

| | |
|---|---|
| opened | 2026-09-23T22:30:23+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-anygraph-tilt` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-23T22:40:58+08:00 |

## The question, verbatim

> For the rank-one zz graph family `V = Σ_{i=1}^{n} h_i·σ^{(i)} + Σ_{e∈E} c_e·σ_{e1}^z⊗σ_{e2}^z` on an arbitrary edge set `E` at arbitrary `n`, with the uniform field `h_i = (β, 0, α)` (`α, β > 0`, `β/α > 3/4`) and the coupling datum `C = Σ_{e∈E} c_e² = n·25(4β−3α)(4α+3β)/384`, does the drop `eq:drop` of Problem `op:RH` hold with an explicit modulus at the tilted maximiser along the diagonal one-variable axis family — kernel grade in Lean/Mathlib, uniformly in the graph and in the number of sites `n` — and what is the exact boundary condition on the data at which that modulus vanishes?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertion(s) passed every verification channel
- the criterion discharged by: G1, G2, G3 (kernel scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 G1,G2,G3 frozen; G3 artifacts/out/ANYGRAPHTILT.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 G1,G2,G3; G7 ar anchor --met

## What the run established

The drop eq:drop is kernel on the certified uniform slice of the rank-one zz graph family, uniformly in the graph and in the number of sites: the modulus c*=25a^2/32+625ab/384-25b^2/32, the remainder and the boundary 12b^2-25ab-12a^2=0 carry no graph data and no N, the total coupling datum scales linearly as C=N*25(4b-3a)(4a+3b)/384, and the definition-level reduction is corroborated at n=2,3,4 for six topologies including the star K13 and the triangle.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
