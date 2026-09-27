# Run 2026-11-23-masa-twosite-general-coupling-b

| | |
|---|---|
| opened | 2026-09-24T13:49:49+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-twosite-general-coupling-b` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T14:05:30+08:00 |

## The question, verbatim

> For a two-site system (`n = 2`) with `V = h_1·σ^{(1)} + h_2·σ^{(2)} + σ^{(1)}·J σ^{(2)}` (a general traceless coupling matrix `J`, general local fields), does the per-site domination of `2026-11-21-masa-per-site-domination` hold at every maximiser with an explicit modulus — i.e. is `F(y) ≤ F(x) − min_i ρ_i Σ_i (1 − (x_i·y_i)²)` with `ρ_i` built from the conditional gaps and the coupling's own Lipschitz constants — and what is the exact set of `(h_1,h_2,J)` at which the minimum is `≤ 0`?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 4 assertion(s) passed every verification channel: three kernel-carried algebraic obligations (closed radical form of the conditional gap, factorisation of the coupling residual, the arithmetic-geometric assembly) and one exact-rational channel fixing both signs of the minimum margin, the cleared failure locus and a lower bound on any valid charging constant
- the criterion discharged by: C1, C2, C3 (kernel scope), C4 (finite scope); the two conditional gap inequalities of C3 are a citation to 2026-10-31-masa-two-qubit-coupled
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1,C2,C3,C4 frozen (re-frozen at VERIFY, see ISSUE-1); G3 artifacts/out/RHO66.json DISC66 RES66 ASM66 AXIS66; G4 ar verify 4/4 (first attempt refused on the stale freeze, ISSUE-1/2); G5 review/REVIEW.md; G6 C1,C2,C3,C4; G7 ar anchor --met

## What the run established

At n=2 with a general traceless coupling matrix and general fields, per-site domination holds with the explicit modulus rho_i = gamma_i - 2*sqrt2*sigma_max(G)^2, where gamma_i is the spectral gap of the rank-at-most-two conditional matrix and equals a single radical; the exact-rational channel reports both signs of min_i rho_i with certificates, the cleared failure locus min_i gamma_i^2 <= 8 sigma^4, and the exact obstruction that at the pure-coupling top singular pair gamma_i = sigma^2 while any valid charging constant is at least 1, so the strict form of H* cannot hold for this construction even though drop holds there by citation.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
