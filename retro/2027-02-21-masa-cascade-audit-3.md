# Retrospective: run 2027-02-21-masa-cascade-audit-3

- run closed: 2026-09-24 (lane K2, launched 20:55, landed 21:01)
- terminal state: SOLVED (4/4 claims verified at symbolic scope)
- written by: the lane runner (lane K2)
- written: 2026-09-24
- material read: `ISSUES.md`, `RECORD.md`, `OUTPUTS.md`, `claims.jsonl`, `review/SCOPE.md`,
  `review/REVIEW.md`, the artifact `AUDIT3.json`, the note's rows (DL)--(DV), each cited run's
  `claims.jsonl` / `REPORT-to-orchestrator.md` / `run.json`

## 1. What the run established

The note's new wave is audited and the audit is reproducible: of the eleven rows (DL)--(DV), **five**
name claim ids their cited run never registered (22 of 44 ids checked; all five in the new wave, while
the fourteen rows repaired after the previous audit are clean), **all 33** numerals of four or more
digits occur verbatim in the cited runs' records, row (DM) quotes a terminal (`PARTIAL`) its run does
not have, and at the snapshot two landed runs of this window have no row.

**Would the claims answer the criterion as written before the claims existed?** Yes, with one
qualifier the run found in itself: P3's coverage is a snapshot at a declared instant, and the frozen
claim text does not say so. That is ISSUE-6, filed rather than fixed.

## 2. Where the workflow cost time

* SCOPE and LITERATURE: 3 minutes.
* **Designing the script cost the most, and it was where the value was.** Two parser over-captures
  (a slug regex that stopped at an uppercase letter, and a non-greedy clause regex that matched empty)
  were producing *false* audit results --- including seven "unmatched numerals" that were entirely
  the truncation's fault. Catching them before the artifact was recorded is the difference between an
  audit and a defamation.
* HYPOTHESIS, EXECUTE, VERIFY: 2 minutes; the battery verified 4/4 in 5 seconds.

## 3. What the run got wrong

1. **P3's coverage is time-dependent and the frozen text does not say so.** A run landed at 20:58:24,
   after the count was taken; a re-execution reports 58 where P3 says 57. Mitigation actually applied:
   the artifact declares the snapshot instant and lists later landings separately. False verdict it
   would otherwise produce: a reader re-running the audit concludes the note is incomplete when only
   the clock moved. Layer: **workflow**. Landed as ISSUE-6.
2. **The first two executions of the script were wrong** and were caught only because the outputs were
   read and questioned ("why would seven of thirty-three numerals be missing?"). False verdict they
   would have produced: five rows reported clean and seven numerals reported mismatched --- both
   inverted. Not landed as an ISSUE: the defect was in this run's own draft, not in the campaign.
3. **The audit reports the note's own mis-statement about layers** (row (DR) says three `text`-layer
   issues; none exists) --- a finding about a *previous* audit's row. False verdict: none for this
   run; for a reader, the three issues appear never to have been filed. Layer: **workflow**, ISSUE-5.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| the claim-id defect recurred in 5 of the 11 new rows (22 ids of 44) | workflow | yes, ISSUE-1 (high) |
| row (DM) quotes `PARTIAL` for a run whose terminal is null | workflow | yes, ISSUE-2 (high) |
| coverage: 2 landed runs have no row; 1 cited run not closed | ledger | yes, ISSUE-3 (medium) |
| `independent-lean-audit` registers `A1`, `A2` twice | ledger | yes, ISSUE-4 (low) |
| row (DR) names a `text` layer the ledger does not have | workflow | yes, ISSUE-5 (medium) |
| P3's count is a snapshot, undeclared in the claim text | workflow | yes, ISSUE-6 (medium, self) |

## 5. Would the amendment have been right *before* this run?

* "**Generate each row's claim-id clause from the cited run's `claims.jsonl`**" --- **yes.** It is the
  fix for the defect the previous audit found, the repair of the fourteen old rows proves it works,
  and this run shows the new wave was written without it. The clause should be generated, not typed.
* "**Quote the terminal from `run.json` at writing time**" --- **yes**, and four of the five checked
  rows already do; (DM) is the exception.
* "**Name the snapshot instant in any coverage claim**" --- **yes**, and it is the reason P3 needed
  an ISSUE-6 at all.
* "**Refile the `text`-layer mismatch**" --- **no.** The previous audit already filed it at layer
  `ledger`; refiling would bury it. This run reports the note's phrasing instead.

## Landed in this retrospective

ISSUE-1 (workflow, high) recurrence of the claim-id defect in the new wave.
ISSUE-2 (workflow, high) a row quoting a terminal its run does not have.
ISSUE-3 (ledger, medium) coverage gaps at the snapshot.
ISSUE-4 (ledger, low) duplicate claim ids inside a cited run.
ISSUE-5 (workflow, medium) the note names a `text` issue layer that does not exist.
ISSUE-6 (workflow, medium) P3's snapshot instant is not named in the claim text.
