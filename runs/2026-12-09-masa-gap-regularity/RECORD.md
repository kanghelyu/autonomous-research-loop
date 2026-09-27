# Run 2026-12-09-masa-gap-regularity

| | |
|---|---|
| opened | 2026-09-24T16:57:00+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-single-site-gap-regularity` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T17:03:42+08:00 |

## The question, verbatim

> On the certified slice of the rank-one `zz` graph family, is the conditional gap `gamma_i(x)` of the single-site functional `g_i` -- the top-minus-second eigenvalue gap of the conditional type, normalised exactly as in `ar-run-masa-drop-char` Q1-Q4 -- a real-analytic function of the maximiser `x` on the certified domain, and is its zero set `{gamma_i = 0}` exactly the degeneracy locus `Z(P)` with `P = 12 beta^2 - 25 alpha beta - 12 alpha^2` (row (BJ) proves `gamma_i = 25 alpha beta / 12` at the certified tilt)? Deliver either the exact identity `gamma_i(x) = 0  <=>  P = 0` on the domain, or the exact failure of it: the datum and the point at which the two zero sets differ. State separately what is proved in kernel scope and what is exact-arithmetic evidence on a declared box.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: eight kernel claims A1..A8 all verified at kernel scope by the battery (verified=8 failed=0), each with an exact-arithmetic decision on a declared box and its own tooth; the run answers both halves of the frozen question explicitly (analyticity confirmed with the tilt cancellation, the requested zero-set identity refuted with two exact witnesses, and the corrected statement separates kernel from arithmetic)
- the criterion discharged by: A1, A2, A3, A4, A5, A6, A7, A8 (kernel scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 A1..A8 frozen; G3 artifacts/out/GAPREG.json; G4 ar verify 8/8; G5 review/REVIEW.md; G6 A1..A8; G7 ar anchor --met

## What the run established

the conditional gap is real-analytic on the certified domain because the tilt dependence cancels identically (Q = (25/12) alpha beta (4s-3)^2, so the gap is the polynomial 25 alpha beta / 12 in the field data); the requested identity gamma_i = 0 iff P = 0 FAILS, since the gap's zero set is the pair of axes while Z(P) is the irreducible quadratic; what holds instead is rho_i = gamma_i - half charge = -(25/384) P, so Z(P) is the zero locus of the per-site modulus and not of the gap; the on-domain witness is (24, 25 + sqrt 1201)
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
