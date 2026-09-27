# Run 2027-02-14-masa-common-n4

| | |
|---|---|
| opened | 2026-09-24T21:42:02+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-drop-failure-common-at-n4` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T21:55:17+08:00 |

## The question, verbatim

> Row (DS) (run `ar-run-masa-adversary-drop-n4`) finds that on the `n = 4` box admitting NO positive modulus is the COMMON case (3497904 of 8889264 data for the star), while on the `n = 3` box of row (BU) it was the exception (59022 of 263169). Explain the jump structurally rather than statistically: identify the exact mechanism by which the multi-maximiser set of a `n = 4` datum is positive-dimensional more often, express the phenomenon in terms of the number of attaining axis tuples and the rank of the stationarity system, and give the exact crossing point (in `n`, or in the box's parameters) at which the multi-maximiser fraction exceeds one half. Prove the mechanism or exhibit the exact data at the crossing.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3/3 claims verified at symbolic scope; the anchored structural-explanation criterion is discharged, with the crossing exhibited
- the criterion discharged by: C1,C2,C3 (both boxes, the class-rate mechanism, the exhibited crossing)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1..C3 frozen; G3 artifacts/out/COMMONN4.json; G4 ar verify 3/3 verified; G5 review/REVIEW.md; G6 C1..C3; G7 ar anchor --met

## What the run established

The n=3 to n=4 jump is explained as a mass-weighted average of the tie rate per class of the number of nonzero couplings (rates rising with the class index, the star carrying 85% of its mass in its top class), and the exact crossing is exhibited: the star K_{1,4} with unit magnitudes and the single coupling value 1 gives 1787022 of 2430000 above one half.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
