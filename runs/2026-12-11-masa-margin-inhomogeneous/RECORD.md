# Run 2026-12-11-masa-margin-inhomogeneous

| | |
|---|---|
| opened | 2026-09-24T17:05:52+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-margin-criterion-inhomogeneous` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T17:09:27+08:00 |

## The question, verbatim

> Row (BQ) proves `rho(d) = c* - (c_2/2)(d - 2|E|/N)` for every real `d` with the sign criterion `min_i rho_i >= 0  <=>  c* >= (c_2/2)(d_max - 2|E|/N)`, the binding site being the site of maximal coupling degree. Does that criterion survive when the local field is site-dependent, `h_i = (beta_i, 0, alpha_i)` with distinct ratios `beta_i/alpha_i > 3/4` on the certified domain? Give the exact criterion in that generality (the exact expression for the binding site's margin), or name precisely which step of (BQ)'s derivation fails and exhibit the datum together with a point `y` at which the criterion inverts. A proof of the generalised criterion and a named failure are both complete results.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertions (M1,M2,M3) passed every verification channel at symbolic strength; the frozen question's alternatives are both delivered: the failing step is isolated (the constancy of the conditional gap), the generalised criterion is stated exactly with the binding site maximizing the corrected degree, and the criterion inverts at an exact rational datum inside the certified domain
- the criterion discharged by: M1, M2, M3 (symbolic scope; exact-rational channel scripts/mi_check.py)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 M1,M2,M3 frozen; G3 artifacts/out/MI.json; G4 ar verify 3/3 verified at symbolic; G5 review/REVIEW.md; G6 M1,M2,M3; G7 ar anchor --met

## What the run established

With a site-dependent field h_i = (beta_i,0,alpha_i) and per-site gap gamma_i = 25 alpha_i beta_i/12: row (BQ)'s affine degree law rho(d) = c* - (c2/2)(d - 2|E|/N) holds if and only if the gap is site-independent, because rho_i - [c* - (c2/2)(d_i - 2|E|/N)] = gamma_i - gamma identically; the exact criterion is min_i rho_i >= 0 <=> c2 d_i <= 2 gamma_i for every i, so the binding site maximises the CORRECTED degree d_i - 2 gamma_i/c2 = d_i - 25 alpha_i beta_i/(6 c2), not the degree; and the criterion inverts at the exact rational datum c2 = 2, degrees (3,4), fields (9/10,4/5) and (1,12/5) (ratios 8/9 and 12/5, both > 3/4), where gamma = (3/2,5), rho = (-3/2,1), the minimum is at the LOWER-degree site, and the degree criterion returns a non-negative verdict
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
