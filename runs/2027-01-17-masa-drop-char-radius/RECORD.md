# Run 2027-01-17-masa-drop-char-radius

| | |
|---|---|
| opened | 2026-09-24T18:14:50+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-drop-char-sharp-radius` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T18:16:42+08:00 |

## The question, verbatim

> The single-site drop characterisation is qualitative. Make it quantitative on the certified slice: (a) give the exact function `c_opt(x)` = the largest modulus at the maximiser `x` for a single site, and verify `c_opt(x) = gamma_i` EXACTLY rather than as a bound; (b) give the exact radius of the open condition 'drop holds on `V`' in the interaction data as a function of `c_opt`, and compare it with the radius already recorded in the campaign; (c) decide whether `c_opt` is continuous in `x` on the certified domain and give the exact modulus of continuity, or the exact datum at which continuity fails. Exact rational arithmetic; floats may guide but never decide. State which part is kernel.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: three kernel claims verified and the five channel decisions all ok; the run answers (a) the exact c_opt = gamma on the certified slice, (b) the exact radius c_opt/2 with its attainment and the recorded radius in its own parametrisation, and (c) the continuity of c_opt with the exact modulus, constant on the certified domain and 2 = 2||P|| in the perturbation parameter, attained
- the criterion discharged by: T1, T2, T3 (kernel scope); every value is exact arithmetic
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 T1..T3 frozen; G3 artifacts/out/DCR.json; G4 ar verify; G5 review/REVIEW.md; G6 T1..T3; G7 ar anchor --met

## What the run established

on the certified datum c_opt = gamma = 25 exactly (25 admissible at all 246 declared exact rational unit directions, equality at 12, the inflated modulus 25 + 1/1000 firing at 10); the exact radius of the open condition is c_opt/2 = 25/2, ATTAINED at t = 25/2, with the recorded 2 eps / c of A11.0 stated in its own parametrisation and not equated; and c_opt is continuous -- the gap is CONSTANT 25 on the certified domain (modulus 0) while the declared perturbation family gives the affine gap 25 - 2t with the exact modulus of continuity 2 = 2||P||, attained at every pair with distinct parameters
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
