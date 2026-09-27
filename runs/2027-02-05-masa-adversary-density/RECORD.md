# Run 2027-02-05-masa-adversary-density

| | |
|---|---|
| opened | 2026-09-24T21:39:49+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-adversary-density-counterexample` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T21:41:40+08:00 |

## The question, verbatim

> Attack row (CW)'s hypothesis `(RH)` = density. Declare a box of `V` and search for a `V` with a POSITIVE-DIMENSIONAL maximiser set (row (BE) records such exist for the `zz` family; cite it and go beyond it), reporting the exact datum, the exact maximiser set's dimension, and the exact certificate. Then decide whether the set of such `V` has non-empty interior on the declared box (which would make density false) or is thin, giving the exact counts and the exact boundary. A negative result must state the box and the counts; a positive one must give the witness and the dimension argument.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3/3 claims verified at symbolic: the exact positive-dimensional witness with its dimension, the dimension distribution, and the 351 pair certificates that make the boundary proper and the locus of empty interior
- the criterion discharged by: X1, X2, X3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 criteria frozen (X1..X3); G3 artifacts/out/DCE.json (+DCE.probe); G4 ar verify verified=3 failed=0 open=0; G5 review/REVIEW.md; G6 X1..X3; G7 anchor --met X1..X3

## What the run established

on the declared zz box a positive-dimensional maximiser set exists (320 of 864 data, dimension 1 or 2) but the locus has empty interior: it lies in the 351 proper hypersurfaces {F(v)=F(w)}, so (RH)'s density survives the attack
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
