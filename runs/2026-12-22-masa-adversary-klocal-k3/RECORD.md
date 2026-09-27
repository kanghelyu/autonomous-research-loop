# Run 2026-12-22-masa-adversary-klocal-k3

| | |
|---|---|
| opened | 2026-09-24T17:16:01+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-adversary-klocal-k3` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T17:20:20+08:00 |

## The question, verbatim

> Declare the box first, then search for a datum on which the general `K`-local class at `K = 3` (one three-site traceless Hermitian interaction term, entries in `{0,1}`, uniform field components in `{0,1,2}`) has a maximiser at which (i) `min_i rho_i <= 0` with `rho_i` built from the conditional gaps, and (ii) `eq:drop` actually FAILS for some `y` -- reporting (i) and (ii) separately and never conflating them, since row (BP) L3 proved they are different statements and rows (BL)/(BK) showed (i) holds without (ii). Report the box, the exact counts for (i) and for (ii), and every witness with its exact rational margin.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the three-site box was decided exactly at the 27 axis triples in integer arithmetic, with the two clauses of the frozen question counted and cross-tabulated separately and every drop-failure witness recorded with its exact margin; 2/2 claims verified
- the criterion discharged by: K1, K2 (symbolic identity and finite exact integer/rational scope; no kernel claim)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 K1,K2 frozen; G3 artifacts/out/K3ID.json,K3C.json; G4 ar verify 2/2; G5 review/REVIEW.md; G6 K1,K2; G7 ar anchor --met

## What the run established

Box K1 (324 data: one three-site traceless term with entries in {0,1} plus an axis-aligned uniform field of magnitude 1 or 2, decided exactly at the 27 axis triples because the functional is multi-affine in the squared components): 18 drop failures with exact witnesses (c_adm = 0) against 21 data with a non-positive declared K=3 margin, cross-tabulation 3/303/18/0, so a non-positive margin is not a drop failure while all 18 drop failures have one; the 162 data with the term switched off form a control with 0 non-positive margins
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
