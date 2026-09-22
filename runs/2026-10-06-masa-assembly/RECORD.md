# Run 2026-10-06-masa-assembly

| | |
|---|---|
| opened | 2026-09-22T20:46:52+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-assembly` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-22T20:48:42+08:00 |

## The question, verbatim

> For an interaction whose reduced functional splits over a finite family of unit vectors into a transverse field part sum_i m_i^2 (u_i . y_i)^2 plus a coupling part psi of squared two-site products, prove at kernel grade (Lean 4/Mathlib, 0 sorry, no custom axiom) the multi-site assembly that the skeleton run left open: (N1) if psi vanishes at the field tuple and is dominated by the summed tangential displacements with coefficient A, then whenever the squared field strength at every site dominates A + c the functional obeys the global drop F y <= F u - c * sum_i (1 - (u_i . y_i)^2) at the field tuple; (N2) under those hypotheses with c > 0 every maximiser of F over unit families differs from the field tuple by per-site signs, so the maximising product MASA is unique; (N3) the domination holds for couplings whose directions are perpendicular to the fields they act on, with A the sum of the products of the squared coupling-direction norms, so the hypothesis is not empty and the assembly applies to the geometry of the solvable families; (N4) for that transverse family, field strengths dominating the summed coupling strengths plus a positive margin give the unique maximiser modulo per-site signs. Boundary: the regime is sufficient, not necessary; uniqueness is modulo the per-site sign and the MASA-level reading is prose; the assembly is at one interaction and does not prove the genericity of the drop, which remains the other open item of the program.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 4 assertion(s) passed every verification channel
- the criterion discharged by: N1,N2,N3,N4
- gates and the evidence cited for each: G0..G6 closed with evidence; G7 discharged by the four kernel-verified claims

## What the run established

Multi-site assembly proved at kernel grade (Lean 4/Mathlib, 0 sorry, no user axiom; 4/4 claims verified in the first battery pass). N1: a functional split into field squares plus an arbitrary coupling part obeys the global drop at the field tuple with modulus c whenever the coupling part vanishes there, is dominated by the summed tangential displacements with coefficient A, and every squared field strength dominates A + c. N2: with c > 0 every maximiser is the field tuple up to per-site signs -- the maximising product MASA is unique. N3: the domination hypothesis is non-empty: couplings perpendicular to the fields satisfy it with A = sum_k ||c_k||^2 ||d_k||^2, the geometry of the solvable families. N4: for that family, field strengths dominating the summed coupling strengths plus a positive margin give the unique maximiser modulo signs. With runs 2026-10-03-masa-onebody and 2026-10-05-masa-drop-char this closes the assembly half of the program's open input (RH) for a concrete class of interactions; the genericity of the drop remains the other open item. Independent numeric channel in three dimensions with constructed teeth: 200 transverse instances / 4000 configurations violate neither the domination nor the drop at the largest admissible modulus; the non-transverse instance violates the domination at the field tuple while its transverse version does not; a constructed instance attains equality at exactly the admissible modulus and fails a hair above it, and an instance with A > m_i^2 fails the drop with any positive modulus; 1200 projected-gradient endpoints all reach the field tuple value and are sign-aligned, while on a zero-margin instance the same search finds 18/40 endpoints off the field axis, so the uniqueness check can fire.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
