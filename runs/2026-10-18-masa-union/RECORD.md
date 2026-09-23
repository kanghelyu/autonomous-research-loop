# Run 2026-10-18-masa-union

| | |
|---|---|
| opened | 2026-09-23T10:34:23+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-union` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-23T10:34:23+08:00 |

## The question, verbatim

> The obstruction dim L < dim V is carried as an open item and is contained in the union of the pair kernels L_{x,x'} = ker(E_{C_x} - E_{C_{x'}}) over the family of pairs of product MASAs. Run 23 kernelized the per-pair half and showed by machine check that the naive union bound overshoots. Does stratifying the pair family by the number k of sites where the two product MASAs differ repair the count, or does every stratum give the same overshoot; what is the exact per-pair rank and kernel of the difference of the two projections; and can the union bound certify at all that the union of the pair kernels is proper?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 4 assertion(s) passed every verification channel
- the criterion discharged by: U1,U2,U3,U4
- gates and the evidence cited for each: G0,G1,G2,G3,G4,G5,G6

## What the run established

The counting route to the obstruction dim L < dim V is closed, and the per-pair input is now exact. U1 ker_eq_span_cross (the kernel of the difference of the two projections is exactly the line spanned by the cross product of the two directions, given linear independence), U2 proj_diff_ker_finrank (kernel dimension exactly one), U3 proj_diff_range_finrank (range dimension exactly two, by rank-nullity), U4 union_bound_cannot_certify (the union bound is already at least the ambient dimension once the family has two members of dimension at least two). 4/4 at kernel grade, 0 errors and 0 warnings. The negative result is arithmetic and is declared as such: the stratified union bound over the pair family is 17 at k=1 and 17 at k=2 against dim V = 15, constant across the strata, so no stratification by the number of differing sites repairs the count. dim L < dim V itself is NOT proved and is recorded as ISSUE-1; what is missing is a genericity or transversality input.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
