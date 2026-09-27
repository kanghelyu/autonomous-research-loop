# Run 2026-11-21-masa-per-site-domination-b

| | |
|---|---|
| opened | 2026-09-24T13:48:14+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-per-site-domination-b` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-09-24T14:11:11+08:00 |

## The question, verbatim

> For the rank-one `zz` graph family `V = Σ_i h_i·σ^{(i)} + Σ_{e∈E} c_e·(σ^z_{e1}⊗σ^z_{e2})` on an arbitrary edge set `E` at `N` sites, with the uniform field `h_i = (β,0,α)` (`α,β>0`, `β/α>3/4`) and the certified datum `C = Σ_e c_e² = N·25(4β−3α)(4α+3β)/384`, let `x` be a maximiser of the reduced functional `F` on `(RP²)^N`. Fixing every site but `i` at `x` gives the conditional site functional `g_i(ξ) = F(x_1,…,ξ,…,x_N)` and its tangential gap `γ_i` at `x_i`, characterised by `g_i(ξ) ≤ g_i(x_i) − γ_i (1 − (x_i·ξ)²)`. Is it a theorem that the total functional obeys the per-site domination `F(y) ≤ F(x) − Σ_i [γ_i − Σ_{e∋i} c_e²·κ_e]·(1 − (x_i·y_i)²)` for every `y ∈ (RP²)^N`, with an explicit single-site Lipschitz constant `κ_e` (the bound `|t(y_k) − t(x_k)| ≤ κ·(1 − (x_k·y_k)²)` for the site factors `t(n) = (n^z)²` and `t(n) = (h·n)²` on the certified domain), and is the resulting modulus `c = min_i ρ_i`, `ρ_i := γ_i − Σ_{e∋i} c_e²κ_e`, strictly positive at every maximiser on the certified slice — and equal to the previously certified modulus `c* = 25α²/32 + 625αβ/384 − 25β²/32`?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **PARTIAL**
- terminal reason: 6 of 6 claims verified at kernel scope; the anchored criterion was NOT discharged, because its last conjunct (the measured min_i rho_i on the certified datum against c*) needs the explicit gamma_i of the six certified families and a characterisation of the slice's maximiser, neither of which this run has
- the criterion discharged by: none: the criterion's last conjunct is unreached; K1..K6 are verified but are not offered as an answer to the c* comparison
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 K1,K2,K3,K4,K5,K6 frozen; G3 artifacts/out/SPINE.json; G4 ar verify 6/6 verified 0 failed 0 open; G5 review/REVIEW.md; G6 K1,K2,K3,K4,K5,K6; G7 unmet, not discharged

## What the run established

The corrected per-site spine of the rank-one zz graph family is kernel-checked: the site Lipschitz bound must carry the square root of the displacement (constant 1; beta^2+alpha^2 for the field factor), the question's own linear clause is refuted for every kappa, and the per-site domination holds with the corrected modulus rho_i = gamma_i - (1/2) sum_{e ni i} c_e^2; the comparison of min_i rho_i with c* is not reached.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
