# Run 2027-02-20-masa-vline-audit-r7

| | |
|---|---|
| opened | 2026-09-24T20:53:18+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-vline-audit-r7` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T20:58:32+08:00 |

## The question, verbatim

> Independent recomputation (V line, seventh instalment; NO script of any earlier run may be imported, copied, executed or read). From the definitions alone, in exact rational arithmetic: (a) row (DS)'s counts for the star --- `8889264` data, `5391360` unique maximiser, `3497904` admitting no positive modulus, `10530` with `min_i rho_i > 0` --- by an independent enumeration of a declared sub-box; (b) row (DU)'s `c* = |m_1 - m_2|/3` at two declared `(m_1, m_2)`; (c) row (DV)'s roots `t_1 = 0.603169876...` and `t_2 = 0.945600377...` recomputed from `(12w+7)^2 = 32` in `Q(sqrt 2)` and the measure `20 - 2(t_2 - t_1)`, together with the degree of the minimal polynomial of that measure (verify the degree independently, e.g. by eliminating `t` from the two polynomial equations); (d) row (DT)'s failing datum `c = (1,1)`, `A = (1,3,1)` with `rho = (2 - 2 sqrt 2, 11 - 4 sqrt 2, 2 - 2 sqrt 2)`. Report each against its row with the exact arithmetic, and state every disagreement as the deliverable.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 4/4 claims verified (3 at symbolic scope); the anchored criterion is discharged and the one disagreement is filed
- the criterion discharged by: V1,V2,V3,V4 (independent exact recomputation; V1 reports a disagreement)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 V1..V4 frozen; G3 artifacts/out/V7AUDIT.json; G4 ar verify 4/4 verified; G5 review/REVIEW.md; G6 V1..V4; G7 ar anchor --met

## What the run established

Independent recomputation reproduces three of the four (DS) star census numerals exactly and all of (DU), (DV), (DT); the fourth (DS) numeral 10530 is a margin-convention artefact (49410 under the stated margin form) and is filed as an ISSUE.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
