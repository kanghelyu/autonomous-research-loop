# Run 2027-04-10-masa-offlocus-maximiser

| | |
|---|---|
| opened | 2026-09-25T01:58:45+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-offlocus-maximiser-structure` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T02:01:10+08:00 |

## The question, verbatim

> The campaign's drop half is a theorem on the rank-one locus of the two-site coupling matrix and its whole maximiser theory (stationarity, the per-site tangential gap, the uniqueness of the maximising product MASA) was built there; off the locus only one datum has been examined (row (FG), run ar-run-masa-oprh-drop-conjunct-named). Question: describe the MAXIMISER STRUCTURE off the locus. For a declared box of rank-two coupling matrices with declared field data, compute for every datum the exact maximiser set of the reduced functional (as a set of axis tuples up to per-site signs), classify each maximiser by (whether it is a strict local maximum, whether the per-site tangential gap is positive, whether the stationarity condition of the certification route holds), and report whether the off-locus maximisers are degenerate or isolated more often than on the locus. The campaign's own structural fact is relevant and must be respected: row (CQ) proves a strictly increasing displacement is impossible, so any off-locus maximiser failure is non-strict. State the box, the tie rule and the exact counts; a single exact datum whose maximiser is degenerate but whose drop still holds (or fails) is a complete delivery if it is reported with its exact data. Deliverable: the per-datum maximiser classification, the exact counts per class, the comparison against the rank-one control, and any degenerate maximiser with its exact coordinates.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the off-locus maximiser structure is described exactly: the pure-coupling maximiser set has dimension 2 on the rank-one locus, 1 on the bisector sigma_1 = sigma_2 > 0 and 0 (isolated) iff sigma_1 > sigma_2; the box counts are 6 degenerate against 4 isolated; the exact degenerate data are M0 (exchange family with the members ((3/5,4/5,0),(4/5,3/5,0)) and ((1,0,0),(0,1,0))) and the off-locus diag(c,c,0) with (e0,e0),(e1,e1); row (CQ) non-strictness respected; 3/3 claims verified
- the criterion discharged by: S1, S2, S3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 S1,S2,S3 frozen; G3 artifacts/out/MAXSTRUCT.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 S1,S2,S3; G7 ar anchor --met

## What the run established

off-locus maximiser dimension law with exact counts, the rank-one two-way comparison, and degenerate maximisers with exact coordinates
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
