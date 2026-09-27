# Run 2026-11-22-masa-gap-algebra-b

| | |
|---|---|
| opened | 2026-09-24T13:48:31+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-gap-algebra-b` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T14:01:26+08:00 |

## The question, verbatim

> Compute, in exact rational arithmetic and then symbolically on the declared symbols, the conditional gap `γ_i` of the site functional at a maximiser for each of the six certified families, and the corrected per-site margin `ρ_i = γ_i − Σ_{e∋i} c_e²κ_e`; is `min_i ρ_i` a rational function of the data whose numerator is the degeneracy polynomial of the family, and does its sign reproduce, as an identity, the failure set that `2026-11-18-masa-failure-set-thin` bounded by `−(25/384)(12β²−25αβ−12α²)`?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the reduction, the closed forms, the cleared per-site identity rho_i = c* and the two exact exceptions were all decided over Q(alpha,beta) and passed the battery
- the criterion discharged by: G1,G2,G3,G4,G5,G6,G7 at symbolic scope on the certified uniform slice at the certified tilt
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 G1..G7 frozen; G3 artifacts/out/GAPALG.json; G4 ar verify 7/7; G5 review/REVIEW.md; G6 G1..G7; G7 ar anchor --met

## What the run established

per-site gap gamma_i = 25 alpha beta/12 and rho_i = c* = -25P/384 for every regular-graph site; K=1 and the non-regular graphs named as the two exceptions
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
