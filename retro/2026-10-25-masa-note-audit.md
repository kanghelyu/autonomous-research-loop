# Retrospective: run 2026-10-25-masa-note-audit

- run closed: 2026-09-23T13:36+08:00 (terminal state fixed by `ar finish`, record/issue/outputs/retro/close in that order)
- terminal state: SOLVED (3/3 claims verified: A1 and A2 at `finite`, A3 at `symbolic`)
- written by: the orchestrator of the run
- material read: `ISSUES.md`, `RECORD.md`, the decisions ledger, `progress.log`,
  `archive/failures.jsonl`, `claims.jsonl`, the deliverable, and the five cited run records

## 1. What the run established

The note's machine-verification material was audited against the ledger in three tables. Every run
identifier the note cites was resolved (33 distinct runs, 31 resolve, 2 are absent from the ledger, 0
state mismatches); every claim-identifier citation was expanded and looked up (118 pairs, 0 absent,
0 wrong verdicts, 0 wrong verified counts, 15 recorded ids never cited); and the note's
sum-of-squares identification of a general two-body reduced functional was refuted by computation
from the four-by-four matrices (4 against 1 at the witness, with the axis family capped at 1).

**Would the claims answer the criterion as written before they existed?** Yes for the form of the
criterion, and the criterion was in fact *met more strongly than declared*: A3 reaches `symbolic`
while the declared bar was `finite`. But the criterion as written forbade one thing the audit would
have liked to do -- recompile the seven Lean files and re-run a cited run -- and the answer is
therefore a ledger audit and not a reproduction. That boundary is stated in `review/REVIEW.md` §4
and in A1's and A2's `gaps`. The honest reading of `SOLVED` here is "the three tables passed their
channels", not "the note's kernel record was reproduced".

## 2. Where the workflow cost time

* **One wasted EXECUTE round (about 2 minutes).** The claims declared `artifacts/scripts/<name>.py`
  while the scripts were written to `$RUN/scripts/<name>.py`, so `determinism`, `probe_sensitivity`
  and `counterexample_search` all `SKIP`ped as "script missing" and the first battery left 3 claims
  `open`. The fix was `mv` of the scripts; the freeze was not touched, because the frozen path was
  right and the file location was wrong. Cost: one battery run (recorded in `archive/failures.jsonl`
  as the G4 refusal `verified=0 failed=0 open=3`).
* **One wasted REVIEW entry.** The adversary and scope-keeper dispatches were recorded while the
  phase was still `VERIFY`, so G5 refused and the phase had to be re-entered (`REVIEW` attempt 1).
  The engine is right: a role record carries the phase it was recorded in, and the gate asks whether
  the roles *of this phase* were recorded.
* **One real repair inside a script, caught by the script's own output.** A2's first version used a
  420-character window after each citation and attributed the neighbouring run's `claims C1--C3` and
  its `$4/4$ verified` to `k1-multisite`, producing three phantom verified-count mismatches. This is
  the same failure mode the note's own defect list describes (a check whose plumbing is less watched
  than its computation), one level down. Fixed by bounding the window at 260 characters and
  preferring the citation written after the word `claims`; the bound is now documented in the claim's
  `gaps` as measured rather than chosen.

## 3. What the run got wrong

| defect | false verdict it would have produced |
|---|---|
| the scripts lived outside the frozen `script` path | would have been reported as three unverified claims and a `PARTIAL` run, while the artefacts were correct |
| the role dispatches were recorded in the wrong phase | would have been reported as a REVIEW phase that skipped its delegation |
| A2's 420-character window | three phantom verified-count mismatches, i.e. a false claim that the note states counts its runs do not record |
| the ledger fold read the whole registry, which is live | the note's 32 runs would be compared with a count that grows while the audit runs (the recorded table says 35), i.e. the audit appears to refute the note's run count, and the table is not reproducible |
| the audit recorded no revision of the note it read | its line numbers and its 34-identifier citation set are unverifiable once the note's writer revises the file, which happened twice more during the run |

The third and fourth are the ones worth keeping: an audit's parser and an audit's ledger fold are
instruments, and both produced a false statement about the note before they were repaired. The
fourth was repaired after the tables were recorded, so the provenance's `script_sha` for `AUDIT-A1`
and `AUDIT-A2` is the pre-repair hash -- recorded in `review/REVIEW.md` §7 rather than hidden, since
the frozen criteria were not touched.

## 3a. And what the note did while this ran

The note has one writer and it was writing. Three revisions inside twenty-five minutes (2511, 2547,
2632, 2733 lines; 34, 34, 36, 38 distinct cited run identifiers), the last two of them *after* the
audit's tables were recorded. The 13:38 revision resolves four of this run's five findings, one of
them by adopting the audit's own count arithmetic verbatim in substance (thirty-two runs and one
hundred fifteen claims against the workspace's one hundred eighteen, the `ar-run-k1-uniqueness`
directory, the installation record), corrects the general two-body paragraph to say the
identification is false for a general two-body `V`, drops the dimension-statement paragraph, and
rewrites the closing disclaimer. No channel existed between the two writers. The lesson is not that
the audit was wasted -- it is that a finding about a live document has to carry the revision it was
made against, and that an audit whose subject is being edited needs either a freeze on the subject or
a fingerprint in every table.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| the general two-body reduction asserted closed (ISSUE-1) | question | no -- for the note's writer |
| the count sentence pairs two partitions (ISSUE-2) | workflow | no -- for the note's writer |
| two cited identifiers absent from the ledger; the source run is `PARTIAL` (ISSUE-3) | workflow | no -- for the note's writer and the ledger's maintainer |
| the closing disclaimer contradicts the abstract (ISSUE-4) | workflow | no -- for the note's writer |
| the dimension statement named as the one missing piece (ISSUE-5) | question | no -- for the note's writer |

None of the five is an engine defect. The two workflow findings *about this run* (the script path,
the role phase) are recorded here rather than in the issue ledger, because both were caught by the
engine's own guards within one round and neither would have produced a wrong verdict in the ledger.

## 5. Would the amendment have been right *before* this run?

* "Declare the claim's `script` path exactly where the file will live, and check it before the
  freeze": **yes** -- the path is frozen, so a wrong path is detected only inside the battery, which
  is the most expensive place to detect it.
* "Record a phase's role dispatches only after the phase is entered": **yes** -- it is a one-line
  ordering rule and its violation is invisible until the gate refuses.
* "For any parser-based check, state the window/bound in the claim's `gaps` and report the same
  quantity two ways": **yes** -- A2's teeth (planted ranges past the run's ids) and the corpus
  recovery are what turned the phantom mismatch into a measurement.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `review/EXECUTE.md` | the measured 260-character window, and the first version's 420-character failure, recorded as the reason for the bound | -- |
| `claim-json/A2.json` (before the freeze) | the window bound declared in `gaps`, so the parser's own limits are part of the frozen criterion's prose | -- |
| `review/REVIEW.md` | the six quoted status sentences with line numbers, so the orchestrator can act on them without re-deriving them | -- |

## Deliberately not landed

| finding | why not |
|---|---|
| recompile the note's seven Lean files as part of the audit | not this run's question, and it needs the old project's toolchain; recorded as the audit's boundary in `review/REVIEW.md` §4 |
| record a ledger entry for `ar-run-masa-uniqueness` and `ar-run-k1-uniqueness` | the ledger's `open` events are the search engine's and are not edited by hand; the absence is recorded as ISSUE-3 |

## For the weekly job

Cluster ISSUE-1 and ISSUE-5 with the other status-sentence findings of this round (they are the two
`question`-layer entries and they both concern what a kernel record licenses). Cluster ISSUE-2,
ISSUE-3 and ISSUE-4 with each other (three `workflow` entries about how the note's citations and
counts are assembled). The cross-run cluster to look for is any other note or run that reports a
count over "the ledger" where the count was taken over run directories.