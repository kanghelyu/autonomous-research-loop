# Run 2026-10-30-masa-cube-projective

| | |
|---|---|
| opened | 2026-09-23T16:30:46+08:00 |
| agent | arl-linux-subagent |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-cube-projective` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-23T16:41:36+08:00 |

## The question, verbatim

> Formalise the passage from the reduced (cube) maximiser set of the uniform anisotropic Ising chain to the maximiser set on the product-MASA space (RP^2)^n. Does the chain Phi_V depend on the per-site axes only through the squared x- and z-components and is it nondecreasing in the squared x-components, with the third component eliminated at a maximiser (chain_functional_two_components)? Are the maximisers of Phi_V over the unit axis tuples exactly the sign-orbits of the cube maximisers of the reduced function (cube_maximiser_is_projective_maximiser)? And does the multiplicity sentence transfer to the product-MASA space -- one maximiser off the critical ratio h^2 n = J^2 (n-1) and exactly two at it (chain_multiplicity_transferred)?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertions passed every verification channel
- the criterion discharged by: B1,B2,B3 (kernel)
- gates and the evidence cited for each: G0-G6 ok, G7 discharged by anchor --met

## What the run established

The passage from the reduced (cube) maximiser set of the uniform anisotropic Ising chain to the maximiser set on the product-MASA space (RP^2)^n is kernel-proved for the axis model: 3/3 claims at kernel grade, plus an exact numeric channel that rebuilds Phi_V from its definition.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
