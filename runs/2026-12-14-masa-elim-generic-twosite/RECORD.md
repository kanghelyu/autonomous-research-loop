# Run 2026-12-14-masa-elim-generic-twosite

| | |
|---|---|
| opened | 2026-09-24T16:30:11+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-elimination-generic-twosite` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T16:36:18+08:00 |

## The question, verbatim

> For a general two-site system (`n = 2`) with a general traceless coupling matrix `J` and general local fields `h_1, h_2`, build the elimination polynomial of the failure locus `{ min_i rho_i <= 0 }` where `rho_i = gamma_i - 2 sqrt 2 sigma_max(G)^2` is row (BK)'s modulus. Is that polynomial of degree exactly one in `J`, as it is on the `zz` slice (row (BO), whose root `J = C` makes `rho` degenerate exactly to `-(25/384) P`)? Give the polynomial, its degree in each entry of `J`, its exact root locus, and a rational witness datum at which it is non-zero (which is what makes the locus thin). General `J` is in scope; do not reduce to the `zz` slice.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertions (Z1,Z2,Z3) passed every verification channel at symbolic strength; the frozen question's four clauses are answered: the elimination polynomial is exhibited in the invariants of G^T G, its degree is 12 in the coupling (3 in gamma^2, 6 in J on the rank-one slice), its root locus is gamma^2 = 8 s_i^2, and a rational non-vanishing datum is given
- the criterion discharged by: Z1, Z2, Z3 (symbolic scope; exact-rational channel scripts/elim_check.py)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 Z1,Z2,Z3 frozen; G3 artifacts/out/ELIM.json; G4 ar verify 3/3 verified at symbolic; G5 review/REVIEW.md; G6 Z1,Z2,Z3; G7 ar anchor --met

## What the run established

Elimination polynomial of the failure locus {min_i rho_i <= 0} at row (BK)'s modulus 2 sqrt2 sigma_max^2, for a general coupling: Phi = prod_i (gamma^2 - 8 s_i^2) = 8^3[(g/8)(g/8+D)^2 - (Tg/8+E)^2] with T,D,E the trace, 2x2-minor sum and determinant of G^T G; degree 3 in gamma^2 and 12 in the coupling, degree 6 in J on the rank-one zz slice -- so degree one is FALSE, and the degree-one polynomial on the slice is row (BO)'s STATIONARITY polynomial, a different object; root locus gamma^2 = 8 s_i^2; Phi non-zero at a rational instance of a general coupling
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
