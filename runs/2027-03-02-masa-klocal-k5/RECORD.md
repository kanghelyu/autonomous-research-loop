# Run 2027-03-02-masa-klocal-k5

| | |
|---|---|
| opened | 2026-09-24T22:14:09+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-klocal-k5` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T22:16:15+08:00 |

## The question, verbatim

> Extend rows (CK), (CP) and (DC) one rung further: on a declared box with a FIVE-site traceless Hermitian term (entries in `{0,1}`, plus the axis-aligned uniform field `m e_sigma`, `m in {1,2}`), decide exactly at the 243 axis tuples (the five-term's square is a product of the five sites' squared components and the functional is multi-affine): how many data admit NO positive modulus at all, how many have a non-positive declared margin, and the exact cross-tabulation. State whether the `K`-dependence of those counts is monotone on the sequence `K = 2, 3, 4, 5` by comparing with rows (BU)/(CK)/(DC), and give the exact counts for each `K` side by side; a non-monotone sequence is a result and must be reported as one.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3/3 claims verified at symbolic scope; the anchored ladder criterion is discharged, with one disagreement filed
- the criterion discharged by: H1,H2,H3 (the K=5 rung, the K-dependence, the K=3 cross-check)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 H1..H3 frozen; G3 artifacts/out/KLOCAL5.json; G4 ar verify 3/3 verified; G5 review/REVIEW.md; G6 H1..H3; G7 ar anchor --met

## What the run established

The K=5 rung is 2916 data with 30 admitting no positive modulus and 729 with a non-positive margin; the counts are monotone on K=2..5 with the closed forms 6K and 27*3^(K-2); and the K=3 no-positive-modulus count reproduces row (CK) exactly while the unique non-positive-margin cell disagrees (63 against 3).
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
