# Run 2026-11-24-masa-per-site-uniform-n-b

| | |
|---|---|
| opened | 2026-09-24T14:52:07+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-per-site-uniform-n-b` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T15:25:45+08:00 |

## The question, verbatim

> For the rank-one `zz` graph family, whose per-site domination is `2026-11-21-masa-per-site-domination-b`'s `F(y) ≤ F(x) − Σ_i ρ_i (1 − (x_i·y_i)²)` with the corrected modulus `ρ_i = γ_i − (1/2) Σ_{e∋i} c_e²` — the half-sum and not the sum, with site constant 1 and field factor `β² + α²` — does the site's coupling-degree `q_i := Σ_{e∋i} c_e²` enter that margin only through the half-sum, i.e. for an arbitrary finite graph at arbitrary `N` with arbitrary coupling strengths `c_e > 0` is `ρ_i = γ_i − q_i/2`, affine and strictly decreasing in `q_i`, so that the binding sites are exactly those maximising `q_i`, and on the certified uniform slice (`c_e² = c₂` constant, hence `q_i = c₂ d_i`) is this the same linear-in-the-degree structure that `2026-11-13-masa-maximiser-degree-law` finds in the per-site stationarity slope `φ'(t) − 2 t c₂ d ψ(t)³`, whose vanishing is the criterion `d = 2|E|/N`; and for the two-degree class of `2026-11-14-masa-maximiser-two-degree` does the margin at that run's two-class maximiser reproduce its `W/d` relation — the compatibility `W(s_{d_1})/d_1 = W(s_{d_2})/d_2` with `W(t) = (α+βt)(β−αt)/(t(1+t²))` — so that `min_i ρ_i ≥ 0` at every maximiser of the certified slice for every datum in that class, the inequality being taken non-strict because the strict form `min_i ρ_i > 0` is refuted by `2026-11-23-masa-twosite-general-coupling-b`'s pure-coupling obstruction and by `2026-11-26-masa-gap-failure-search`'s count of `18273` of `20736` certified unique maximisers with `min ρ ≤ 0` and no drop failure, and are the equality cases of `min_i ρ_i ≥ 0` named (which site, which datum)?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: all four claims verified at kernel scope and every item of the anchored criterion reached
- the criterion discharged by: U1,U2,U3,U4
- gates and the evidence cited for each: G0,G1,G2,G3,G4,G5,G6,G7

## What the run established

The n-step of the per-site spine: on the certified datum the margin at a site of degree d is c* - (c2/2)(d - 2|E|/N), so the degree enters the margin affinely with the AVERAGE degree as its offset and the margin is exactly c* at the average degree for arbitrary N and E (no regularity hypothesis); the binding sites are the maximisers of the coupling degree, and on a two-degree class the margin takes two values with the smaller at the larger degree. The declared instances decide the sign: the chain gives min_i rho_i = 325/512 > 0, the star K_{1,3} gives -25/128 < 0 at the certified tilt, and the criterion c* >= (c2/2)(dmax - 2|E|/N) names exactly which.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
