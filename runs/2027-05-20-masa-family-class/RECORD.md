# Run 2027-05-20-masa-family-class

| | |
|---|---|
| opened | 2026-09-25T06:39:50+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-maximiser-family-classification` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T06:52:49+08:00 |

## The question, verbatim

> FROZEN QUESTION — maximiser-family-classification
id: 2027-05-20-masa-family-class
Lane: symbolic.

WHY: Row (HO) proved the maximiser family at a coupling M is exactly {(Mb,b) : b in rowspace(M)} and that
the true invariant is the pair (rowspace, colspace) with the isometry — the singular frames — and it
censused the D2 box (19683 matrices in 40 singular-value multisets). It did NOT decide the CLASSIFICATION of
families by frames; that classification is what turns the invariant into a usable criterion.

DELIVERABLES:
(1) On the declared D2 box, decide the exact classification: how many DISTINCT maximiser families occur, and
    prove (or refute) that the classification is exactly by the singular frames.
(2) Give the exact count per frame class, name the extremal classes, and exhibit two couplings with the same
    frames and the same family as a positive control.
(3) MANDATORY CONTROLS: (HO)'s D1 census reproduced (72 matrices, 72 distinct families); the separating pair
    diag(1,1,0) -> {(a,a)} against M0 -> {(a,sigma_x a)} at (e1,e1); the 19683 / 40-multiset census.
HONEST BOUNDARY: a census on a declared box is not a theorem for all M; if two families coincide on the box
that is not a proof that the frames fail in general, and the run must say which side it has.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the D2 classification is decided exactly: the maximiser family is determined by the top-block frames together with the top singular value and by nothing below, and the box carries 10032 distinct families against 40 spectra
- the criterion discharged by: M1, M2, M3, M4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 M1,M2,M3,M4 frozen; G3 artifacts/out/MFC.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 M1,M2,M3,M4; G7 ar anchor --met

## What the run established

on D2 = {-1,0,1}^{3x3} the maximiser family (row (HO) form {(Mb,b)} over the top eigenspace of M^T M) is classified exactly by the top-block frames with sigma_1 and by nothing below; the box has 10032 distinct families (class sizes 1:6747, 2:2880, ..., 384:6) against 40 singular-value multisets and 19683 matrices, with the D1 control reproduced 72/72 and a positive control of two distinct matrices sharing one family
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
