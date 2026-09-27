# Run 2027-01-27-masa-assembly-offproduct-opt

| | |
|---|---|
| opened | 2026-09-24T18:46:46+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-assembly-offproduct-optimal` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T18:49:21+08:00 |

## The question, verbatim

> Row (DG) (run `ar-run-masa-assembly-off-product-class`) declares the off-product class `F(y) = m_1 prod_i(u.y_i) + m_2 prod_i(v.y_i)` with `u, v` rational orthogonal unit vectors (a rank-two Bloch tensor) and delivers an exact constant or an exact infeasibility certificate. Give the EXACT optimal constant on that class as a function of `m_1, m_2, u, v` (or the exact infeasibility optimum of the linear programme over the `t_i`), and decide whether it is attained (a maximising `y` exists) or only approached. Then decide whether the class's constant is continuous in `(m_1, m_2)` at `m_2 -> 0`, i.e. whether the product class of row (CP) is the limit of the rank-two class or a genuine discontinuity. Exact rational arithmetic; give every witness exactly.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertions (W1,W2,W3) passed every verification channel at symbolic strength; the off-product class's exact optimal constant is |m1-m2|/3, it is attained at an explicit rational witness, and the product class of row (CP) is its continuous limit at m2 -> 0 with no discontinuity
- the criterion discharged by: W1, W2, W3 (symbolic scope; exact channel scripts/aoo_check.py)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 W1,W2,W3 frozen; G3 artifacts/out/AOO.json; G4 ar verify 3/3 verified at symbolic; G5 review/REVIEW.md; G6 W1,W2,W3; G7 ar anchor --met

## What the run established

On row (DG)'s off-product class F(y) = m_1 prod(u.y_i) + m_2 prod(v.y_i) with u, v rational orthogonal and sigma_i = u.y_i, tau_i = v.y_i on the per-site disks sigma_i^2 + tau_i^2 <= 1, the EXACT OPTIMAL CONSTANT is c*(m_1, m_2) = (m_1 - m_2)/3 for m_1 >= m_2 and |m_1 - m_2|/3 in general. Upper bound: the explicit datum y = x_v = (v,v,v) of the class has sigma_i = 0 and tau_i = 1 at every site, so F(y) = m_2 and sum_i(1 - sigma_i^2) = 3, giving the ratio (m_1 - m_2)/3. Lower bound: the splitting identity 3[m_1(1 - prod sigma) - m_2 prod tau] - (m_1 - m_2) sum_i(1 - sigma_i^2) = m_1[sum_i sigma_i^2 - 3 prod sigma] + m_2[sum_i(1 - sigma_i^2) - 3 prod tau], whose first bracket is row (CP)'s R1 expression (three times the product is at most the sum of the squares) and whose second is non-negative because 1 - sigma_i^2 >= tau_i^2 on the disks and sum_i tau_i^2 >= 3 prod tau by row (CP)'s inequality again; the two bounds meet, and a grid cross-check over the disks finds no violation. The infeasibility optimum at m_1 = m_2 is 0, which the formula reproduces (row (DG)'s tie). ATTAINED, not merely approached: the infimum is a minimum at the explicit rational witness y = x_v, and at the tie it is attained at both x_u and x_v. CONTINUITY AT m_2 -> 0: c* = |m_1 - m_2|/3 is LIPSCHITZ of constant 1/3 in (m_1, m_2), so as m_2 -> 0 it tends to m_1/3, which IS row (CP)'s exact sharp constant for the rank-one product class; the tie value 0 is likewise the formula's continuous value. The product class of row (CP) is therefore the LIMIT of the rank-two class -- NOT a genuine discontinuity -- with the caveat that the continuity claim is about the CONSTANT, the maximiser SET jumping from one point to two at the tie (row (DG))
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
