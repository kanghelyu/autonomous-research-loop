# Run 2026-12-03-masa-klocal-charge

| | |
|---|---|
| opened | 2026-09-24T16:41:27+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-klocal-charge-normal-form` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T16:46:05+08:00 |

## The question, verbatim

> Row (BP) L3 shows that a general two-site term has no product of per-site factors, so the per-site factorisation cannot carry a general `K`-local `V`. Using instead the charge of L2 — the term's Frobenius norm, with the square-root order — is there an explicit per-term domination `F(y) ≤ F(x) − Σ_T c_T Σ_{i∈T} (1 − (x_i·y_i)²)` for a sum of terms each supported on at most `K` sites, with each `c_T` explicit in that term's Frobenius norm, and what is the resulting criterion at a maximiser (a minimum over sites, or over terms)?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertions (K1,K2,K3) passed every verification channel at symbolic strength; the frozen question's clauses are answered: the sharp per-term constant on the declared rank-one family is ||M_T||_F^2/2 (attained at an orthogonal displacement, with ||M_T||_F refuted exactly), the assembled criterion at a maximiser is a minimum over SITES with rho_i = sum_{T containing i} c_T (an exact instance gives 1 versus min_T c_T = 1/2), and row (BP) L2's charge is only an upper bound
- the criterion discharged by: K1, K2, K3 (symbolic scope; exact-rational channel scripts/kl_check.py)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 K1,K2,K3 frozen; G3 artifacts/out/KL.json; G4 ar verify 3/3 verified at symbolic; G5 review/REVIEW.md; G6 K1,K2,K3; G7 ar anchor --met

## What the run established

Per-term domination for a K-local assembly of rank-one two-local terms M_T = m u_T u_T^T at the declared maximiser x = (u,u): the sharp per-term constant is c_T = ||M_T||_F^2/2 (the Frobenius norm SQUARED, halved), attained iff the displacement is orthogonal to the term axis, while c_T = ||M_T||_F is refuted exactly (drop 1 against first-power charge 2); the per-term and per-site forms are the same inequality with rho_i = sum_{T containing i} c_T, so the criterion at a maximiser is a minimum over SITES (an exact two-term instance gives 1 versus min_T c_T = 1/2); row (BP) L2's charge bounds |Delta_T| from above and does not by itself yield the claimed linear lower bound
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
