# Run 2026-12-18-masa-rho-rational

| | |
|---|---|
| opened | 2026-09-24T16:50:20+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-rho-rational-in-data` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T16:54:34+08:00 |

## The question, verbatim

> Is `min_i rho_i` a rational function of the interaction data on each declared family, with numerator proportional to `P = 12 beta^2 - 25 alpha beta - 12 alpha^2` (row (BJ) proves `rho_i = c* = -(25/384) P` identically at the certified tilt)? Give the exact rational function, the zero set of its denominator, and its degree in each coupling datum. Decide exactly whether the numerator equals `P` identically or differs by a non-zero rational factor, in exact rational arithmetic, and clear denominators before declaring any identity (the symbolic channel reports a non-vanishing difference for a true identity declared in quotient form).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertions (R1,R2,R3) passed every verification channel at symbolic strength; the question's four asks are answered: min_i rho_i = c* = -(25/384)P is a polynomial in the local-field data with denominator 1 and empty denominator zero set, degree 0 in the coupling datum J, and numerator P times the non-zero rational factor -25/384 (so proportional to but not identically P); rationality is equivalent to the tilt being stationary, and off that locus the gap diverges with the closed form (Q_i'(3/4)k + q2)/16
- the criterion discharged by: R1, R2, R3 (symbolic scope; exact-rational channel scripts/rho_check.py)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 R1,R2,R3 frozen; G3 artifacts/out/RHO.json; G4 ar verify 3/3 verified at symbolic; G5 review/REVIEW.md; G6 R1,R2,R3; G7 ar anchor --met

## What the run established

On the declared families (certified locus W = W*) min_i rho_i = c* = -(25/384) P is a POLYNOMIAL in the local-field data: denominator 1 with EMPTY denominator zero set, degree 0 in the coupling datum J, and numerator P multiplied by the non-zero rational factor -25/384, cleared as 384c* = 300alpha^2 + 625alpha beta - 300beta^2 = -25P. Rationality is EQUIVALENT to the tilt being stationary: Q_i(3/4) = 0 identically in (alpha,beta,W) and the stationary polynomial is Q_i'D - Q_iD' = -2(4s-3)^2(12W + 12alpha^2 - 7alpha beta - 12beta^2), whose zero locus is exactly W = W*; there Q_i = (25/12)alpha beta D so the ratio is the constant 25 alpha beta/12
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
