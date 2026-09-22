# Run 2026-10-05-masa-drop-char

| | |
|---|---|
| opened | 2026-09-22T20:24:56+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-drop-char` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-22T20:28:21+08:00 |

## The question, verbatim

> For a sum of squares Q y = sum_k (a_k . y)^2 on a real inner product space --- the form of one site of the reduced functional of a general interaction --- characterize completely the global quadratic drop at a unit point x, D(c): for all unit y, Q y <= Q x - c (1 - (x.y)^2). Prove at kernel grade (Lean 4/Mathlib, 0 sorry, no custom axiom): (Q1) D(c) with c > 0 implies that x maximises Q over the unit sphere and that the tangential gap is at least c; (Q2) D(c) with c > 0 implies that the only unit vectors attaining the value Q x are x and -x, so the site's maximiser is unique up to sign; (Q4) if a unit tangential vector xi (xi perpendicular to x) attains Q x - delta, then D(c) is false for every c > delta, so the best modulus is the gap; (Q3) therefore D(c) holds for some c > 0 exactly when x maximises Q and carries a positive tangential gap. Boundary: the finite-dimensional spectral reading (x is the top eigenvector of the operator sum_k a_k (x) a_k and the top eigenvalue is simple, with the gap equal to the spectral gap lambda_1 - lambda_2) rests on the attainment of the tangential maximum (the variational principle) and is stated in prose and checked numerically, not formalised; the multi-site assembly of per-site drops is a different statement and is not claimed here.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 4 assertion(s) passed every verification channel
- the criterion discharged by: Q1,Q2,Q4,Q3
- gates and the evidence cited for each: G0..G7 true

## What the run established

The global quadratic drop at a single site is now COMPLETELY characterized at kernel grade (Lean 4/Mathlib, 0 sorry, no user axiom; 4/4 claims verified in the first battery pass). Q1: the drop with c>0 implies the point maximises the per-site form and the tangential gap is at least c (necessity). Q2: the drop with c>0 implies the only unit maximisers are x and -x, so the site's maximising axis is unique up to sign. Q4: a unit tangential vector attaining Q x - delta refutes the drop for every c > delta (sharpness: the best modulus is the gap). Q3: therefore the drop holds for some c>0 IFF the point maximises the form and carries a positive tangential gap. With run 2026-10-04-masa-rh-skeleton this makes the hypothesis of the program's open input (RH) optimal rather than merely sufficient: the per-site target is exactly maximiser + non-degeneracy, and the admissible moduli are exactly the interval below the gap. Independent numeric channel in three dimensions with two constructed teeth: 300 instances with a positive gap, 0 violations of the drop at the sharp modulus and 0 mismatches between the tangential gap and the spectral gap lambda_1 - lambda_2 (checked at the attained second-eigenvector direction and at random tangential directions), the inflated modulus detected 300/300; and the degenerate instance (repeated top eigenvalue) refutes both positive moduli and exhibits a circle of maximisers (1092 pairwise non-parallel pairs), so c > 0 in Q2 is load-bearing. Boundary: one sum of squares on one sphere (the per-site reading is prose); the spectral dictionary (top eigenvector, simple top eigenvalue) is prose plus numeric, not a claim, since it needs the attainment of the tangential maximum; the multi-site assembly and the genericity of the drop remain open.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
