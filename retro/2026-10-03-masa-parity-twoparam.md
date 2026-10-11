# Retrospective: run 2026-10-03-masa-parity-twoparam

- run closed: 2026-10-03T23:59:28+08:00
- terminal state: PARTIAL
- written by: trae (the orchestrator of the run)
- written: 2026-10-03
- material read: `ISSUES.md`, `RECORD.md`, `records/q3-chain-q4/trae-twoparam/{START-NOTE.md,CHECKPOINTS.md,REPORT.md,TWO-PARAM.md}`,
  the bounded-run manifest/results, `review/ATTACK-TWOPARAM.md`.
  Ledger-level practice as in the campaign's recent runs (no `ar` engine directory; checkpoints in `CHECKPOINTS.md`).

## 1. What the run established

Proposition C (even-n mean-domination identity, three explicit components), Corollary C′ (the whole
two-parameter parity family is excluded for every even n≥6 and all k), the odd-n reduction of the k≥w_n
range to the single slice k=w_n, and a corrected scope with exact witnesses at n=2,3,4,5 — all
certified (20/20) and independently audited ("proved as written" for C, C′ and the reduction).

**Would the claims answer the criterion as it was written before they existed?** The ledger question
was "continue", sharpened in the START-NOTE to the two-parameter family: yes for that target. For the
original Q3/M3 question: no — the odd-n slice and the general n≥14 problem remain OPEN, and the run's
report says so.

## 2. Where the workflow cost time

- Two candidate reduction routes (edge-dominance and four-way max) were closed by quick numeric scans —
  cheap and worth recording, but they were never likely to hold (the all-x corner exceeds single-class
  comparators); a one-line sanity check at the corner would have skipped one of them.
- The independent audit was again the expensive piece (single large sub-agent job) and paid for itself:
  it found the n=2 scope gap that the producer had not tested and re-derived every identity.

## 3. What the run got wrong

| defect | what happened | the false verdict it would have produced |
|---|---|---|
| draft witness values in `TWO-PARAM.md` | the illustrative n=3 witness `(u,v)=(3/20,0)` does not violate (it is family-B odd-tilted, below the envelope); the run's exact grid found different witnesses | a reader would cite a non-violating datum as a counterexample; fixed post-certification to the values the run printed |
| scope enumeration bounded below by an unstated convention | the run tested n=3,4,5 and wrote "violated exactly at n=3,4,5"; the audit found n=2 also violates (exact witness, producer-reproduced) | "exactly at n=3,4,5" would be believed; the true set is {2,3,4,5} (campaign convention starts at n≥3) |

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| illustrative witness not produced by the run | question (documentation) | yes — document corrected to instrument-printed values (the campaign's oldest rule already covers this) |
| scope enumeration lower bound | question | yes — document corrected and the n≥3 convention stated; filed as an issue for clustering |

## 5. Would the amendment have been right *before* this run?

- Both corrections restate the project's standing rules ("a number in a record must be printed by the
  instrument that owns it"; "a scope enumeration is a claim like any other and needs its bound stated").
  Yes, both would have been right before the run.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| (none — no workflow-layer file amended; corrections are in the run's own documents and the issue ledger) | | |

## Deliberately not landed

| finding | why not |
|---|---|
| a workflow rule requiring a lower-bound sweep in every scope enumeration | one run's evidence is thin; the existing ruling ("state the set, not the count") already covers it; the issue is filed for the weekly job to cluster |

## For the weekly job

Cluster: the new issue for this run (scope enumeration lower bound, layer question) together with the
predecessor run's ISSUE-1 (SymPy `Poly` symbol trap, layer workflow). Cross-run pattern worth watching:
"numbers in a claim document that the run did not print" — this run's second occurrence of that family
(after the predecessor's witness-value drift), both caught internally.