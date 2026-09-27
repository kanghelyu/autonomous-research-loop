# Run 2026-11-29-masa-per-site-klocal

| | |
|---|---|
| opened | 2026-09-24T14:51:40+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-per-site-klocal` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T15:14:20+08:00 |

## The question, verbatim

> Does the per-site domination hold for a general `K`-local traceless Hermitian `V` at `N` sites — i.e. for `V` a sum of terms each supported on `k ≤ K` sites, is `F(y) ≤ F(x) − Σ_i ρ_i (1 − (x_i·y_i)²)` with `ρ_i` built from the conditional gaps `γ_i` and the per-term Lipschitz constants, and if not, exactly which lemma fails: the single-site Lipschitz bound for a `k`-site factor, the factorisation `|∏_k t_k(y) − ∏_k t_k(x)| ≤ Σ_k |t_k(y_k) − t_k(x_k)|`, or the positivity of the resulting `min_i ρ_i`?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: all three claims verified at kernel scope and every item of the anchored criterion reached
- the criterion discharged by: L1,L2,L3
- gates and the evidence cited for each: G0,G1,G2,G3,G4,G5,G6,G7

## What the run established

For a general K-local traceless Hermitian V, which of the three named lemmas fails: the product-case factorisation is a sharp kernel theorem (L1), a general two-site term's charge is its Frobenius norm and the order is the square root (L2), and there is no product of per-site factors for a general term (L3) -- so clause (b) fails structurally, clause (a) fails only in its linear reading, and clause (c) fails independently of K.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
