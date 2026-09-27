# Run 2027-02-18-masa-oprh-density-graph

| | |
|---|---|
| opened | 2026-09-24T21:33:42+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-opRH-density-graph-family` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T21:36:09+08:00 |

## The question, verbatim

> Row (CW) (run `ar-run-masa-opRH-thinness-minimal`) establishes that the only numbered hypothesis of `thm:generic` is `(RH)`, the density of the set of `V` with a finite, fully non-degenerate maximiser set. Decide `(RH)` on the graph family itself: for the rank-one `zz` graph family with arbitrary `N` and edge set, is the set of data with a finite, fully non-degenerate maximiser set dense (give an explicit dense open set and its complement), or is there an exact open set of data whose maximiser set is positive-dimensional? Row (BE) records positive-dimensional maximiser sets for the `zz` family; decide whether the set of such data has empty interior, with the exact certificate either way.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3/3 claims verified at symbolic: the pair-wise linear form, the 351/351 non-vanishing certificates, and the box census with its margin, giving the empty-interior answer and an explicit open set of single-triple maximiser data
- the criterion discharged by: R1, R2, R3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 criteria frozen (R1..R3); G3 artifacts/out/RHD.json (+RHD.probe); G4 ar verify verified=3 failed=0 open=0; G5 review/REVIEW.md; G6 R1..R3; G7 anchor --met R1..R3

## What the run established

on the rank-one zz graph family the positive-dimensional-maximiser locus has empty interior (each pair's difference is a non-zero linear form, 351/351 certified), so (RH)'s finiteness half holds with the explicit open set given by the margin 3 and radius 3/5
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
