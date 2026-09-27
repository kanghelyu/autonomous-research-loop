# Run 2027-08-07-masa-jb-reconcile

| | |
|---|---|
| opened | 2026-09-25T11:16:17+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-four-keys-jb-reconcile` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T11:42:49+08:00 |

## The question, verbatim

> FROZEN QUESTION — four-keys-jb-reconcile
id: 2027-08-07-masa-jb-reconcile
Lane: symbolic (frozen 2026-09-25 15:25, 15H WAVE 17).
Source: open lead from run 2027-07-27-masa-audited-repair (note row (KI)).

WHY: row (KI) noted, and explicitly did NOT decide, that 290 = 2 x 145 -- row (JX)'s corrected real count on
S (7056) is 145 and row (JB)'s cited real count on its own box (7536) is 290. A factor of exactly 2 across two
different boxes is either a coincidence or the orientation defect of row (KI) seen from the other side.

DELIVERABLES:
(1) Decide whether 290 = 2 x 145 reflects the orientation defect, a box difference, or neither -- by computing
    the oriented and unoriented counts on BOTH boxes (7536 and 7056) and tabulating all four numerals.
(2) State definitively whether row (JB)'s 412/290 are an oriented or unoriented reading, or undecidable from
    its record.
(3) MANDATORY CONTROLS: reproduce 218/145 and 166/107 on S; 1204/1204 and 337/328 on the rank-3 sub-box;
    S = 7536 = 7056 + 480; the audited 504 zeroed.

HONEST BOUNDARY: a reconciliation on declared boxes; "undecidable from the record" is an acceptable verdict
for any numeral whose key is not recorded; do NOT edit the note -- report to the orchestrator; report
min_i rho_i <= 0 never as a failure of the drop.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the artifact computes the oriented and unoriented counts of BOTH rows keys on BOTH boxes: row (JX) 145 unoriented / 290 oriented on 7056, row (JB) 206/145 unoriented -> 412/290 oriented, the 480 disc=0 data shown to carry no top-eigenvector line, and every mandatory control reproduced with total deviation 0
- the criterion discharged by: C1,C2,C3,C4,C5,C6,C7 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C7 frozen; G3 artifacts/out/JBR.json; G4 ar verify 7/7; G5 review/REVIEW.md; G6 C1-C7; G7 ar anchor --met

## What the run established

290 = 2 x 145 is the orientation defect on one box (145 unoriented / 290 oriented on 7056), not a box difference; row (JB)'s 412/290 is the ORIENTED reading of the (minpoly of alpha) key, its unoriented counterpart being 206/145
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
