# Run 2027-01-24-masa-vline-audit-r5

| | |
|---|---|
| opened | 2026-09-24T18:39:08+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-vline-audit-r5` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T20:41:49+08:00 |

## The question, verbatim

> Independent recomputation (V line, fifth instalment; NO script of any earlier run may be imported, copied, executed or read). From the definitions alone, in exact rational arithmetic, recompute: (a) the row (BU) census `204147 / 59022 / 247698 / 188676` and the multiplicity histogram `204147/51570/6156/1296` on the declared `n = 3` box; (b) row (CR)'s `R = 4/5` at `D_b = 2 D_a` and the exact margin `|c|/10`; (c) row (CO)'s top coefficient `49` on the element `E13 + E31` and `1959921441/244140625` on one other basis element, recomputed from the eliminant `Phi = prod_i(gamma^2 - 8 s_i^2)`; (d) row (CP)'s exact constant `m/3` by an independent route (do not copy the `3 s1 s2 s3 <= s1^2 + s2^2 + s3^2` proof; find or verify an independent argument). Report each number against its row with the exact arithmetic shown, and state every disagreement as the deliverable.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 4/4 claims verified at symbolic scope; the anchored criterion (recompute the declared numerals in exact rational arithmetic) is discharged
- the criterion discharged by: V1,V2,V3,V4 (independent exact-rational recomputation; each sympy certificate reaches symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 V1,V2,V3,V4 frozen; G3 artifacts/out/BOXACENSUS.json + RATIOR.json + ELIMDEG.json + PRODUCTC.json; G4 ar verify 4/4 verified scope=symbolic; G5 review/REVIEW.md; G6 V1,V2,V3,V4; G7 ar anchor --met

## What the run established

Independent recomputation from the definitions reproduces every declared numeral of rows (BU),(CR),(CO),(CP); the 108-short gap of vline-audit-r4 is localised to the unnamed margin sign rule, not a census error.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
