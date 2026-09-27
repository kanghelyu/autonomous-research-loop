# Run 2027-02-23-masa-assembly-tie-dim

| | |
|---|---|
| opened | 2026-09-24T22:09:51+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-assembly-tie-dimension` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T22:12:20+08:00 |

## The question, verbatim

> Row (EG) (run `ar-run-masa-assembly-tie-degenerate`) proves that at the tie `m_1 = m_2` of the off-product class the modulus vanishes while the maximiser set has dimension 0 -- a finite set of eight sign-vector points. Decide whether that is a coincidence of the tie or a general phenomenon: on a declared family of classes where the modulus degenerates, classify the data into those whose maximiser set is finite and those whose is positive-dimensional, give the exact criterion, and either prove that degeneracy forces dimension 0 on a named class or exhibit the exact datum where degeneracy coexists with a positive-dimensional maximiser set. Report the box, the counts and the criterion.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3/3 claims verified at symbolic scope; the anchored criterion is discharged with both complete outcomes
- the criterion discharged by: D1,D2,D3 (the disk tie, the vertex class and the criterion)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 D1..D3 frozen; G3 artifacts/out/TIEDIM.json; G4 ar verify 3/3 verified; G5 review/REVIEW.md; G6 D1..D3; G7 ar anchor --met

## What the run established

Degeneracy does NOT force dimension zero: at the disk tie the maximiser set is exactly eight isolated points (dimension 0) from the equality conditions, while on the multi-affine polytope box every degenerate datum has a positive-dimensional maximiser set by linearity on the segment; the criterion is the feasible-segment test.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
