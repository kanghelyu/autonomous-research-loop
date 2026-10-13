# Retrospective: run 2026-10-04-masa-farfield-threshold

- run closed: 2026-10-04T00:20:33+08:00
- terminal state: PARTIAL
- written by: trae (the orchestrator of the run)
- written: 2026-10-04
- material read: `ISSUES.md`, `RECORD.md`, `records/q3-chain-q4/trae-farfield/{START-NOTE.md,CHECKPOINTS.md,REPORT.md,FAR-FIELD.md}`,
  the three bounded-run manifests (`verify-farfield-run/`, `-run2/` failed; `-run3/` completed), `review/ATTACK-FARFIELD.md`.
  Ledger-level practice as in the campaign's recent runs (no `ar` engine directory).

## 1. What the run established

Far-field explicit-threshold theorem (proved, exactly certified, independently audited "proved as written":
793 exact tests, min slack 306.8) plus a five-route review of the odd-n slice (four refuted; the prefix route
refuted only at n=7 and numerically clean for n≥9 — the leading next route) and the control that the accepted
n=13 winner is a near-all-z configuration (D1≈0.0006) far below its own threshold.

**Would the claims answer the criterion as it was written before they existed?** The ledger question was
"continue"; the run's target was the far-field/global-inequality route: yes for the theorem. For Q3/M3: no —
the original question is untouched, and the report says so.

## 2. Where the workflow cost time

- Two producer-script defects cost one extra bounded run each: a list-of-list configuration bug, and a wrong
  expectation (δ=1) in the n=13 control, where the witness's own D1 is ≈0.0006. Both were caught by the runner's
  exit status; both failed artifacts were preserved rather than overwritten.
- The audit's instrument review paid for itself again: it found that `P-FF3` never evaluates `E`/`T` (a weak
  check), supplied its own tight-`k` control, and its T4 supplies the exact-`E` evidence for the theorem.

## 3. What the run got wrong

| defect | what happened | the false verdict it would have produced |
|---|---|---|
| configs passed as list-of-list | P-FF3 aborted (TypeError) on the first run | none — failed loudly, no results written |
| control expected D1 ≥ 1 for the n=13 witness | the witness is near-all-z (D1≈0.0006); the check failed, exposing the correct reading | had it passed silently with a loosened assertion, the control would have "confirmed" a wrong statement about the witness's distance from all-z |
| P-FF3 too weak | it re-checks the algebraic chain at k far above the threshold and never evaluates E/T | the evidence sentence could have been read as "E ≤ B_n k² was tested on sampled configurations"; corrected in FAR-FIELD.md, and the audit's T4 supplies the real test |
| draft claim "prefix route refuted" | only n=7 is refuted (0.293); n=11,15 are clean on the grid | a reader would have discarded a route that may prove the odd slice for n≥9; the claim was split in the certification and recorded as the leading route |

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| list-of-list bug, δ expectation | question (producer discipline) | yes — fixed; failed runs preserved |
| P-FF3 weak evidence wording | question (evidence wording) | yes — FAR-FIELD.md evidence section corrected; caveat recorded; audit supplies the exact-E test |
| prefix-route overgeneralization | question (claim scope) | yes — split check + route status table; prefix recorded as leading next step |

## 5. Would the amendment have been right *before* this run?

- Yes for all three: they restate standing rules (a number/claim must be printed by the instrument that owns it;
  a control must state the datum it actually tests; a refuted route must name the n where it fails).

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| (none — no workflow-layer file amended; corrections are in the run's own documents) | | |

## Deliberately not landed

| finding | why not |
|---|---|
| a workflow rule requiring every control to state its datum's defining quantity | one run's evidence; the existing practice already says it, and the issue ledger collects the pattern |

## For the weekly job

Cluster: (i) the predecessor's ISSUE-1 (SymPy `Poly` symbol trap) with this run's failed-run defects — the
recurring "producer script defect caught by exit status" family; (ii) the parity-twoparam run's scope-bound
issue with this run's prefix-overgeneralization — the recurring "claim scope wider than the data" family.
Cross-run pattern: two consecutive runs found their *evidence wording* (not the mathematics) needed correction
after an audit; the audits are earning their cost.