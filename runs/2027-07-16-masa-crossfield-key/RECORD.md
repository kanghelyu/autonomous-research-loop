# Run 2027-07-16-masa-crossfield-key

| | |
|---|---|
| opened | 2026-09-25T09:38:49+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-crossfield-key-definition-repair` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T09:44:23+08:00 |

## The question, verbatim

> FROZEN QUESTION — crossfield-key-definition-repair
id: 2027-07-16-masa-crossfield-key
Lane: symbolic (frozen 2026-09-25 12:05, 15H WAVE 14).
Source: lane L2 draft 4.

WHY: ISSUE-1 of 2027-06-27-masa-crossfield-test (question, medium): the cited row (JB) counts -- rank-2
sub-box 412 field-canonical and 290 sigma1-free real -- are NOT reproducible from the recorded definition
("the minimal polynomial of alpha, the largest eigenvalue of M^T M, together with the canonical vector
M w / |first nonzero entry|"), which fixes neither w nor how the top eigenspace enters the key: four
constructible keys give 519/594, 107/166, 49/77 and 49/77. Run 2027-07-02-masa-rank3-cubic (row (JQ)) repaired
the key on the CUBIC half only; the RANK-2 half is untouched, so the two halves must not be confused.

DELIVERABLES:
(1) Fix the key definition explicitly -- which vector spans the top eigenspace, and whether the eigenspace is
    part of the key -- and say which of the four constructible keys it is, if any.
(2) Recount S (rank 2, 7536) and the rational sub-box (5570) under the FIXED definition and reconcile with
    412/290, with 1954/1922/32 and with the numeric 290 at five tolerances.
(3) Say exactly which of the note's numerals must be corrected and which must not; do NOT edit the note --
    report to the orchestrator with the run's own evidence.

HONEST BOUNDARY: a key-convention question on a declared box; if the recorded 412/290 cannot be reproduced
under ANY constructible key, say so as the answer rather than picking the nearest numeral; report
min_i rho_i <= 0 never as a failure of the drop; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the anchored criterion is discharged by K1-K6, all six verified at symbolic scope by the engine battery: the key definition is fixed and counted on the 7056 key box, the two sub-box sizes are recounted, the rational sub-box's two readings are recounted against 1954/1922/32, and the previous canonicalisation is measured
- the criterion discharged by: K1, K2, K3, K4, K5, K6 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 K1-K6 frozen; G3 artifacts/out/CKX.json,CKX_CE.json; G4 ar verify 6/6; G5 review/REVIEW.md; G6 K1-K6; G7 ar anchor --met

## What the run established

The rank-2 key definition fixed (scalar normalisation of the top-eigenvector line): 218 field-canonical vs 145 real classes on the 7056; S=7536=7056+480; rational sub-box 5571 not 5570; its two readings 1955/1923/32 not 1954/1922/32; the previous canonicalisation loses the top-singular direction on 504 data
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
