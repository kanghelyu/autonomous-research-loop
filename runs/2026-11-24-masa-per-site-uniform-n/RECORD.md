# Run 2026-11-24-masa-per-site-uniform-n

| | |
|---|---|
| opened | 2026-09-24T22:20:24+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-per-site-uniform-n` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T22:22:30+08:00 |

## The question, verbatim

> Does the per-site domination of `2026-11-21-masa-per-site-domination` — `F(y) ≤ F(x) − Σ_i ρ_i (1 − (x_i·y_i)²)` with `ρ_i = γ_i − Σ_{e∋i} c_e²κ_e` — hold with an explicit single-site Lipschitz constant for the rank-one `zz` graph family on an arbitrary edge set at arbitrary `N` and for arbitrary coupling strengths `c_e > 0` (not only the certified datum `Σ_e c_e² = N·25(4β−3α)(4α+3β)/384`), and do the per-site margins reproduce the degree law of `2026-11-13-masa-maximiser-degree-law` and the `W/d` relation of `2026-11-14-masa-maximiser-two-degree` as consequences, i.e. is `min_i ρ_i > 0` at every maximiser of the certified slice for every datum in the two-degree class?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3/3 claims verified at symbolic: the readings' difference, the exact integer sign tests, and the four-reading census at the certified slice answering the decisive half negatively with exact witnesses
- the criterion discharged by: P1, P2, P3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 criteria frozen (P1..P3); G3 artifacts/out/PSUN.json (+PSUN.probe); G4 ar verify verified=3 failed=0 open=0; G5 review/REVIEW.md; G6 P1..P3; G7 anchor --met P1..P3

## What the run established

on the declared two-degree box (8480 certified of 13824) min_i rho_i > 0 at every certified maximiser is FALSE in every reading of the single-site constant (864 at kappa=0, 69 at kappa=1, 68 at 2sqrt2-1, 57 at 2sqrt2), the star and the path differ, and the general-N input is named as a missing statement rather than claimed
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
