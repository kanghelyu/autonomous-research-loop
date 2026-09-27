# Run 2026-11-04-masa-onebond

| | |
|---|---|
| opened | 2026-09-23T19:41:36+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-onebond` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-23T20:25:16+08:00 |

## The question, verbatim

> For the one-bond family V = Σ_{i=1}^n h_i·σ^{(i)} + c·σ_a^z⊗σ_b^z with arbitrary local fields h_i ∈ R³ and one rank-one coupling, what is the exact maximiser set of Φ_V on (R P²)^n, and what is the exact condition on (h,c) under which the drop eq:drop of Problem op:RH fails — at n = 2 (calibration) and n = 3 (the target)?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertion(s) passed every verification channel
- the criterion discharged by: C1, C2, C3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1,C2,C3; G3 artifacts/out/ONEBONDRED.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 C1,C2,C3; G7 ar anchor --met

## What the run established

The one-bond family's diagonal mass reduces exactly to sum_i (h_i.n_i)^2 + c^2 (n_a^z n_b^z)^2 (from the definition at n = 2,3); on the certified symmetric slice the maximiser is the unique interior critical point and the optimal drop modulus of eq:drop is exactly c* = 25 al^2/32 + 625 al be/384 - 25 be^2/32, attained at the complementary axes, with the drop failing at the field tuple; and an explicit nonzero polynomial p contains the exact failure locus be/al = (25 +- sqrt(1201))/24, the zero field, the c = 0 degeneration and the n = 2 discriminant locus of G^T G.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
