# Run 2027-01-31-masa-elim-factorisation

| | |
|---|---|
| opened | 2026-09-24T18:32:21+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-elim-factorisation` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T18:35:42+08:00 |

## The question, verbatim

> Row (BT)'s eliminant is `Phi = prod_i(gamma^2 - 8 s_i^2)`, whose root locus is `Phi = 0 <=> gamma^2 = 8 s_i^2`, i.e. a union of three components of which only the `i = max` one is the failure boundary (rows (BT), (DB)). Factor `Phi` exactly over the declared data: give the exact factorisation of `Phi` in the invariants `T, D, E` and `gamma^2`, identify each irreducible factor with its component, and decide whether the `i = max` component is in fact irreducible (or factors further, which would mean several boundary branches). Clear denominators before declaring any identity, and give exact non-vanishing data for each factor.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertions (F1,F2,F3) passed every verification channel at symbolic strength; the eliminant is irreducible in the invariants (so the component-by-component factorisation of the question does not exist), the components' merging is exactly {Delta = 0} via disc_g(Phi) = 8^6 Delta (DT-E)^2, and the i = max component is a single branch on the chamber
- the criterion discharged by: F1, F2, F3 (symbolic scope; exact channel scripts/ef_check.py)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 F1,F2,F3 frozen; G3 artifacts/out/EF.json; G4 ar verify 3/3 verified at symbolic; G5 review/REVIEW.md; G6 F1,F2,F3; G7 ar anchor --met

## What the run established

The eliminant Phi = prod_i(gamma^2 - 8 s_i^2) = g^3 - 8(T^2-2D)g^2 + 64(D^2-2TE)g - 512E^2 (integral coefficients, denominators cleared) is IRREDUCIBLE as a polynomial in the invariants (T,D,E,gamma^2): factor_list over Q[T,D,E,g] gives a SINGLE factor of degree 3 in g, while over Q[s1,s2,s3,g] the same polynomial is the three linear factors (g - 8 s_i^2). So the question's component-by-component factorisation does NOT EXIST: the single irreducible factor belongs to the whole three-component union and to no single component, the roots being permuted transitively by the S3-action on the eigenvalues while T, D and E are S3-invariant -- only the trivial factorisation can be invariant. The components' MERGING is exact: disc_g(Phi) = 8^6 * Delta * (DT - E)^2 with prod_{i<j}(s_i+s_j) = DT - E, so they coincide exactly on {Delta = 0}; at G = diag(2,2,0) the MAXIMAL pair merges (Phi = g(g-128)^2, Delta = 0) while at G = diag(2,1,1) the NON-maximal pair merges (Phi = (g-128)(g-8)^2, Delta = 0) and the maximal component stays simple. The i = max component does NOT factor further on the chamber: it is the piecewise-algebraic graph {g = 8 s_max(T,D,E)^2}, real-analytic where s_max is a strict maximum, hence a SINGLE smooth branch (one boundary branch). Exact non-vanishing data: Phi = -172922084807303/488281250 != 0 at the row (BT) datum G = [[1,0,1/2],[0,0,0],[0,0,2]], (alpha,beta) = (1,3); and all three components are non-empty, being the distinct numbers 8, 128, 648 at G = diag(1,2,3) where Delta = 14400
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
