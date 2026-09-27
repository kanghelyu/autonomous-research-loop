# Run 2027-02-28-masa-vline-audit-r8

| | |
|---|---|
| opened | 2026-09-24T22:00:52+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-vline-audit-r8` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T22:06:32+08:00 |

## The question, verbatim

> Independent recomputation (V line, eighth instalment; NO script of any earlier run may be imported, copied, executed or read). From the definitions alone, in exact rational arithmetic: (a) row (EQ)'s star histogram `1:4316, 2:1992, 3:264, 4:276, 5:48, 8:16` and its no-positive-modulus count `2596` on `6912` data, recomputed on a declared sub-box by an independent enumeration; (b) row (ER)'s `22.42` and `39.35` per-cent tie rates from the counts `59022/263169` and `3497904/8889264`; (c) row (ES)'s exact fractions `0.00098484994440695642719` and `0.0010277995610391116862` from `26/11664`-type counts, verifying the decimals by exact rational long division; (d) row (EG)'s eight sign-vector data as the exact attainment set at the tie, by solving the conditions rather than by enumerating a grid. Report each against its row with the exact arithmetic, and state every disagreement as the deliverable.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 4/4 claims verified at symbolic scope; the anchored criterion is discharged and the two disagreements are filed
- the criterion discharged by: V1,V2,V3,V4 (independent exact recomputation; V1 and V3 report disagreements)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 V1..V4 frozen; G3 artifacts/out/V8AUDIT.json; G4 ar verify 4/4 verified; G5 review/REVIEW.md; G6 V1..V4; G7 ar anchor --met

## What the run established

Independent recomputation reproduces the (EQ) census histogram and the no-positive-modulus count 2596, the (ER) rates and the (EG) eight attainment data; the two margin numerals disagree (544 against 34, and a slice fraction 0.07977 against 0.00098485) and are filed as issues at the question layer.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
