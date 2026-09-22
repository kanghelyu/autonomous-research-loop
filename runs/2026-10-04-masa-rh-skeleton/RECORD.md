# Run 2026-10-04-masa-rh-skeleton

| | |
|---|---|
| opened | 2026-09-22T18:54:28+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-rh-skeleton` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-22T19:01:51+08:00 |

## The question, verbatim

> For the general two-local Hermitian interaction V = sum_i h_i . sigma^(i) + sum_{i<j} (sigma^(i))^T J_ij sigma^(j) and the reduced functional Phi_V / 2^n = sum_{i<j} (n_i^T J_ij n_j)^2 + sum_i (h_i . n_i)^2 over the product of unit axes: prove at kernel grade (Lean 4/Mathlib, 0 sorry, no custom axiom) the skeleton and the quantitative forms of the generic-finiteness-and-nondegeneracy hypothesis (RH), with V kept abstract. (P1) the per-site critical-point and Legendre conditions: if a unit vector x maximises a sum of squares Q y = sum_k (a_k . y)^2 over the unit sphere, then every tangential direction xi (xi perpendicular to x) is stationary, sum_k (a_k.x)(a_k.xi) = 0, and satisfies Legendre, sum_k (a_k.xi)^2 <= (sum_k (a_k.x)^2) ||xi||^2; the site's quadratic form of the general functional is exactly such a sum of squares (a_k the transverse field and the adjoints of the couplings), so these are the critical-point equations at a maximiser. (P5) the local-to-global bridge: a strict tangential gap (sum_k (a_k.xi)^2 <= (Q x - delta) ||xi||^2 for tangential xi) at a stationary unit point forces a global quadratic drop on the sphere, Q y <= Q x - delta (1 - (x.y)^2), so non-degeneracy can be certified by one inequality. (P2) the sharp drop forces the maximiser to be unique modulo the per-site sign: if F y <= F x - c sum_i (1 - (x_i.y_i)^2) with c > 0 for all unit y, then every other maximiser x' has x'_i = +- x_i at every site, so the maximiser MASA is unique. (P3) quantitative stability: if F_0 carries the drop with modulus c at x_0 and F is within epsilon of F_0 in sup norm on the domain, then every maximiser of F satisfies sum_i (1 - (x_0_i.x_i)^2) <= 2 epsilon / c: the conclusion of (RH) is an open condition in V with an explicit radius, which is the quantitative form of the note's implicit-function-theorem step. (P4) the compactness step: for a continuous function on a compact space, if every maximiser has a neighbourhood containing no other maximiser, then the maximiser set is finite. Boundary, not claimed: the assembly of the per-site gaps into one global drop for the reduced functional (the couplings enter two sites and their loss must be charged to the same displacement), and the genericity of the drop over V (a semi-algebraic thinness argument, Tarski-Seidenberg, outside Mathlib); the general case of (RH) therefore remains open, and this run reduces it to a single quantitative inequality at one point.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 5 assertion(s) passed every verification channel
- the criterion discharged by: P1,P5,P2,P3,P4
- gates and the evidence cited for each: G0..G7 true

## What the run established

The skeleton of the program's generic-finiteness-and-nondegeneracy hypothesis (RH) is kernel for a general interaction, at the reduced level (Lean 4/Mathlib, 0 sorry, no user axiom; 5/5 claims verified in the first battery pass). P1: at a unit maximiser of the per-site sum of squares (transverse field plus adjoint couplings), every tangential direction is stationary and satisfies Legendre. P5: a strict tangential gap at a stationary point gives the GLOBAL quadratic drop Q y <= Q x - delta (1 - (x.y)^2), i.e. a local non-degeneracy computation controls all directions. P2: the drop with a positive modulus forces every other maximiser to differ by per-site signs, so the drop is the exact certificate for a unique maximiser MASA, with no genericity hypothesis. P3: the drop survives sup-norm perturbations with displacement <= 2 eps / c, so the conclusion of (RH) is an OPEN condition in V with an explicit radius (the quantitative replacement for the manifold-level IFT). P4: for a continuous function on a compact space, local uniqueness of maximisers implies finitely many. Numeric channel in explicit coordinates with four teeth: 6000 trials 0 violations of stationarity/Legendre/drop-with-sharp-gap; the drop constant is sharp (inflated by 1e-6 it fails, detected 300/300 in the constructed direction); the strictness is load-bearing (a repeated top eigenvalue refutes every positive delta); the modulus is load-bearing (a zero field removes uniqueness, 3192 non-parallel pairs found); the stability radius is respected and the displacement grows with eps. OPEN and named: the genericity of the drop over V (semi-algebraic thinness, Tarski-Seidenberg, outside Mathlib) and the multi-site assembly of per-site gaps (the couplings are shared by two sites). So (RH) is reduced to a single quantitative inequality at one point; the general case is not proved.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
