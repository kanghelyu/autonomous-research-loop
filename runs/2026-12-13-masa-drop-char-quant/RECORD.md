# Run 2026-12-13-masa-drop-char-quant

| | |
|---|---|
| opened | 2026-09-24T18:00:14+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-drop-char-quantitative` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T18:03:24+08:00 |

## The question, verbatim

> The single-site drop characterisation (`ar-run-masa-drop-char` Q1-Q4) is qualitative: drop holds if and only if the point is a maximiser with positive tangential gap. Make it quantitative on the certified slice. (a) Give the exact function `c_opt(x)` = the largest modulus at the maximiser `x` for a single site, and verify `c_opt(x) = gamma_i` EXACTLY (not merely as a bound). (b) Give the exact radius of the open condition 'drop holds on `V`' in the interaction data as a function of `c_opt`, and compare it with the radius already recorded. Exact rational arithmetic; floats may guide but may never decide. State which part is kernel.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: five kernel claims C1..C5 all verified at kernel scope by the battery, each with exact-arithmetic decisions; both parts of the frozen question are delivered exactly (c_opt = gamma as an IsGreatest; the radius c_opt/2 attained), with the kernel/arithmetic split stated and the recorded radius's parametrisation flagged
- the criterion discharged by: C1, C2, C3, C4, C5 (kernel scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1..C5 frozen; G3 artifacts/out/DCQ.json; G4 ar verify; G5 review/REVIEW.md; G6 C1..C5; G7 ar anchor --met

## What the run established

on the declared single-site datum the exact optimal modulus is c_opt = gamma = 25 (admissible at every unit direction, sharp at the orthogonal eigenvector, stated as an IsGreatest), and the exact radius of the open drop condition is c_opt/2 = 25/2, attained by the worst-case rank-two perturbation eps (x x^T - y y^T) whose eigenvalues are 32 + eps and 7 - eps; the recorded radius 2 eps / c is stated in its own parametrisation and not equated numerically
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
