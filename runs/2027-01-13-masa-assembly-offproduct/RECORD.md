# Run 2027-01-13-masa-assembly-offproduct

| | |
|---|---|
| opened | 2026-09-24T18:12:28+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-assembly-off-product-class` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T18:21:08+08:00 |

## The question, verbatim

> Row (CP) (run `ar-run-masa-klocal-assembly-k3`) supplies row (BZ)'s missing conjunct on the rank-one three-site PRODUCT class with the exact constant `m/3`, and proves that proof is available precisely because the class is a product -- the premise row (BP)'s L3 denies to a general term. Decide the frontier: on a declared class of three-site terms that are NOT products (state the class, e.g. a sum of two rank-one terms, or a term with a genuinely entangled Bloch matrix), does an assembly into ONE positive constant exist? Give either the exact constant and its attaining datum, or the exact infeasibility certificate (the linear programme over the `t_i` and its exact optimum). Report the class, the exact programme, and its optimum; both outcomes are complete.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertions (O1,O2,O3) passed every verification channel at symbolic strength; both outcomes are delivered: the exact infeasibility certificate for the equal-mass off-product class (optimum 0), and the positive-constant side for strict masses; and the frontier is identified as the tie of the masses, i.e. the loss of uniqueness of the maximiser rather than productness
- the criterion discharged by: O1, O2, O3 (symbolic scope; exact-rational channel scripts/aop_check.py)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 O1,O2,O3 frozen; G3 artifacts/out/AOP.json; G4 ar verify 3/3 verified at symbolic; G5 review/REVIEW.md; G6 O1,O2,O3; G7 ar anchor --met

## What the run established

Declared off-product class: F(y) = m_1 prod_i(u.y_i) + m_2 prod_i(v.y_i) with u, v rational orthogonal unit vectors (a rank-two Bloch tensor, so not a product and row (BP)'s L3 applies), per-site constraint sigma_i^2 + tau_i^2 <= 1. Equal masses m_1 = m_2 = m: F(x_u) = F(x_v) = m and m IS the maximum (prod sigma + prod tau <= 1 on the per-site disks with equality only at the pure points; the interior critical point gives sqrt(2)/2 < 1), so there are TWO maximisers, and the drop inequality at x_u evaluated at y = x_v gives m <= m - 3c (every t_i = 1 - (u.v)^2 = 1, so sum_i t_i = 3), hence c <= 0: the programme's OPTIMUM IS 0 and no positive constant exists, with the pair (x_u, x_v) as the exact certificate. Strict masses m_1 > m_2: F(x_u) - F(x_v) = m_1 - m_2 > 0 with x_u the UNIQUE maximiser, so the constant is POSITIVE -- a NON-PRODUCT class with a positive assembly; at m_2 = 0 the class is row (CP)'s rank-one product class with the exact constant m_1/3. The frontier is therefore m_1 = m_2, i.e. the loss of uniqueness of the maximiser, not productness
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
