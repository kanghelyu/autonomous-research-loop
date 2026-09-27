# Run 2027-02-08-masa-vline-audit-r6

| | |
|---|---|
| opened | 2026-09-24T21:17:32+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-vline-audit-r6` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T21:20:35+08:00 |

## The question, verbatim

> Independent recomputation (V line, sixth instalment; NO script of any earlier run may be imported, copied, executed or read). From the definitions alone, in exact rational arithmetic: (a) row (CZ)'s `lambda(failure) = 215/12 - sqrt(1201)/12` and `lambda(complement) = 25/12 + sqrt(1201)/12` on the declared box, summing to 20; (b) row (DB)'s discriminant identity `Delta(T,D,E) = T^2 D^2 - 4D^3 - 4T^3 E - 27E^2 + 18TDE` evaluated at the two recorded data `(T,D,E) = (6,9,4)` and `(T,D,E) = (g^2 g^2 0 datum)`, including that `Delta = 0` in both; (c) row (DK)'s position-indexed incident sum at `n = 5` with three declared coupling values, computed from the definition of the reduced functional rather than from the formula; (d) row (DE)'s `c_opt = 25` and radius `25/2` at its declared site form by an independent eigenvalue route. Report each against its row with the exact arithmetic, and state every disagreement as the deliverable.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 4/4 claims verified at symbolic scope; the anchored criterion is discharged and the one disagreement is filed
- the criterion discharged by: V1,V2,V3,V4 (independent exact recomputation; V2 reports a datum discrepancy)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 V1..V4 frozen; G3 artifacts/out/V6AUDIT.json; G4 ar verify 4/4 verified; G5 review/REVIEW.md; G6 V1..V4; G7 ar anchor --met

## What the run established

Independent recomputation reproduces rows (CZ), (DK) and (DE) exactly and the (DB) discriminant identity at the row construction invariants; the (DB) datum as literally written does not vanish and is filed as an ISSUE.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
