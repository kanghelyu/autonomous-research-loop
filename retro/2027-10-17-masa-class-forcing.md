# Retrospective: run 2027-10-17-masa-class-forcing

- run closed: 2026-09-25 (timestamp patched from `runs/registry.jsonl` after `close`)
- terminal state: PARTIAL
- written by: the run's sole writer on the formalization side (严守句), on the orchestrator's dispatch
- written: 2026-09-25
- material read: `ISSUES.md`, `RECORD.md`, `OUTPUTS.md`, the run's `decisions.md`,
  `progress.log`, `archive/failures.jsonl`, `claims.jsonl`, the deliverable
  (`paper/REPORT.md`, `paper/paper.tex`, `paper/paper.html`), `review/REVIEW.md`,
  `review/ATTACK-CLASS-FORCING.md`, and the workspace issue ledger

## 1. What the run established

A negative verdict on a closed run's axiom table, kernel-grade in its load-bearing half: read
literally, the calibration axiom F3 excludes every member of the one-parameter family F4 with
`p != 2`, so the two members the closed theorem uses (`t^2`, `t^5`) cannot both lie in the class
and "class-internal non-uniqueness" is void as written. And, on the other side, F1's *stated
reason* does not determine F1's *content*: the pairwise functional satisfies the reason and lies
outside the class, excluded by F3 and not by F1.

**Would the claims the run verified answer the criterion as it was written before those claims
existed? No.** The criterion is a conjunction — (1a)(1b)(1c)(2)(3)(4) plus the F3/F4 edge — and
the run produced (1b), (1c) and the edge; it did **not** produce (1a) (a derived-from edge for
F3), (2) (argmax sets over the whole product-MASA manifold — only the two corners were compared),
(3) (the one printed sentence with the exact `d >= 3` verdict) or (4) (the per-operator identity
on a declared channel family). The criterion's own DECISIVE TEST ties derived-versus-read to *one*
exhibit, and exhibit (iii) is met by C2 — but one exhibit decides *how to judge*, it does not
exhibit the conjunction. The engine therefore reports PARTIAL, and that is the correct report.

## 2. Where the workflow cost time

- **EXECUTE — the C2 recovery round (~1 min of clock, an unbounded cost of trust).** The first
  battery FAILed C2 on `lean_kernel` with `source declares user axiom(s): F3`; the file declares
  no axiom. The docstring was reflowed at 22:09:35 so no line starts with `axiom` and C2 passed.
  The clock cost was one battery re-run; the real cost is that the recovery is invisible to every
  frozen projection, so it had to be reconstructed later from the compile cache (ISSUE-2).
- **VERIFY — one wasted battery pass on a non-mathematical channel.** C2's first verdict was a
  scanner false positive (ISSUE-1); a channel that can FAIL a claim for prose is a channel that
  costs a repair round per affected file.
- **The largest cost was at the brief, not in a phase.** The run's anchor reuses, verbatim, a
  criterion written for a *different* (SCOPE) run and demanding four parts — (1a), (2), (3), (4) —
  that the run's claim set never aimed at. No phase was idle and no gate was closed twice, but a
  substantial fraction of the run's claims answer questions the criterion does not ask, and the
  criterion's own parts are the ones left empty. A brief that names, at SCOPE, which parts of a
  borrowed criterion are and are not targets would have redirected the EXECUTE phase.
- **REVIEW/PAPER — ownership overlap.** The task list assigned G6/G7 to the recorder while the
  engine's closure sequence is single-writer; the resolution (the writer closes G5/G6 and writes
  the deliverable, the orchestrator owns the discharge and the terminal) worked, but it cost two
  coordination messages and it is not written down anywhere in the workflow.
- LITERATURE / HYPOTHESIS / SCOPE produced their artifacts in one pass each; no cost.

## 3. What the run got wrong

1. **The C2 FAIL→PASS recovery left no trace** (ISSUE-1 as the trigger, ISSUE-2 as the
   invisibility). *The false verdict it would have produced*: a reader of the final tree sees
   `lean_kernel = PASS` on C2 and believes it passed from the start — and, symmetrically, a
   **real** undeclared assumption could have been silenced by the same comment rewrite, since the
   scan is comment-blind by construction. This is the most serious defect of the run.
2. **The run's own counterexample artifact contained a false witness** ("`psi_pair` never equals
   `Tr(V^2)` on this box" — false on 17 of 256 rows) **and a float masquerading as exact**
   (`2 ** Fraction(1,2)` printed `2.0000000000000004` for an exact `2`). *The false verdict*: a
   reader believes the equality clause never holds on the box, and believes an inexact number is
   exact. Repaired; pre-repair bytes kept as `CF_CE_*.preaudit.json`. Found by the independent
   auditor's recount, not by any of the run's own channels — the run's teeth did not bite its own
   artifact.
3. **`CF_WIDENED` flags `L1 = sum_s |d_s|` out-of-class although it is the `p = 1` member**
   (ISSUE-3). *The false verdict*: a reader concludes a natural `K`-local functional lies outside
   the class, overstating F1's badness; the genuine outside witness is the non-additive `Psi_pair`.
4. **A `kind: context` claim (C5) carries no channel.** It is a correct structural judgement, and
   the engine excludes `context` claims from the strength count — but a reader who sees six
   registered claims can mistake a judgement for evidence. *The false verdict*: C5 read as a
   verified claim.
5. **`lean/F3Edge.lean`'s doc comment names a helper that does not exist**
   (`cf_box_forces_exp_two`). *The false verdict*: a reader searching for the named lemma finds
   nothing and cannot tell whether the docstring is stale or the file incomplete.
6. **The anchor discharge was nearly executed.** Had C1..C6 been offered as the discharge, the
   engine would have reported **SOLVED** on a conjunction three of whose parts are empty: G7
   checks claim existence, `verified` status and measured strength, and never implication. *The
   false verdict*: SOLVED. Nothing caught this except the writer's refusal; no channel can.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| ISSUE-1: axiom scan reads raw source, line-anchored (doc comment starting with `axiom` fires) | engine | no — weekly job |
| ISSUE-2: criteria freeze hashes the Lean file PATH, not its BODY | engine | no — weekly job |
| ISSUE-3: hand-set `in_fcc_class` flag contradicts the neighbouring row | engine | no — weekly job |
| false witness gloss and float tooth in the run's own counterexample table | workflow | yes — artifact repaired, pre-repair bytes kept, recorded |
| a `context` claim beside verified claims without a visible exclusion | workflow | yes — recorded; `RECORD.md` prints the measured strength per claim |
| doc comment naming a non-existent declaration | workflow | no — recorded in `ISSUES.md`; the file was not edited again (that would be a second post-freeze body edit) |
| a run anchored to a criterion borrowed from another run, aimed at none of its four parts | brief | yes — recorded here and in `RECORD.md`; a SCOPE-time "which parts are not targets" line is proposed below |
| the anchor-discharge overclaim (SOLVED on an empty conjunction) | question | yes — not landed as an engine rule (see §5); recorded as a reporting requirement |

## 5. Would the amendment have been right *before* this run?

- **Strip comments before scanning / drop the `re.M` line anchor (ISSUE-1).** **Yes.** It would
  have prevented the false FAIL on C2, and on every run whose Lean prose happens to contain the
  word `axiom` or `sorry`. It is a precision fix; the pattern itself must not be loosened.
- **Include the Lean file body in the criteria projection (ISSUE-2).** **Yes**, and more strongly:
  it would have made the 22:09:35 edit *visible*, i.e. it would have refused the silent recovery.
  A freeze that pins a path pins nothing about content.
- **Derive the in-class flag from the functional's definition (ISSUE-3).** **Yes** — local, cheap,
  and it removes a self-contradiction the same table already contains.
- **A self-consistency check on printed counts versus witness prose.** **Yes** — the auditor's
  recount is exactly that rule, and it is generic to every artifact table.
- **Refuse an anchor discharge whenever any part of the criterion is absent.** **No.** The engine
  deliberately cannot check implication, and the criterion is hash-frozen; a blanket refusal would
  mislabel a run whose criterion is genuinely met by a subset of its parts. The amendment that is
  right before this run is a **reporting** one, and it is the one landed here: the record must
  name the parts that are absent (done in `RECORD.md` and `paper/REPORT.md`). The stronger rule
  stays in the issue ledger.
- **Require, at SCOPE, a line naming which parts of a borrowed criterion are not targets.** **Yes**
  — it is answerable before any claim exists, so it cannot be fitted to what was proved.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `ISSUES.md` (engine run dir) | ISSUE-3 recorded; the recovery round recorded with before/after sha256 and the method that checked "comment-only"; the doc-comment defect recorded | run record |
| `decisions.md` (engine run dir) | a `RECOVERY ROUND` entry with the two sha256, the verification method, the `helper` attribution and the false verdicts | run record |
| `RECORD.md` (engine run dir) | verbatim criterion, empty discharge, measured-strength grades, Lean coverage 2/5 with file and theorem names, open problems, assumption ledger, gaps verbatim | run record |
| `RECORD.md` (workspace ledger) | the anchored criterion and the assumption ledger filled from `anchor.json` / `decisions.md` | ledger |
| `OUTPUTS.md` (engine run dir) | four deliverables with taken sha256; the attack-side namespace marked as an independent instance's; the stated absence of the four unproduced criterion parts | run record |
| `review/REVIEW.md` §3 | defect table incl. the two engine defects, the `CF_WIDENED` flag and the doc-comment defect | run record |
| `artifacts/scripts/cf_ce.py` | witness gloss made true; float tooth made exact | artifact body (not in the frozen projection) |
| `artifacts/scripts/cf_recovery_round.py` | re-runnable evidence that the 22:09:35 edit was comment-only | new artifact, `CF_RECOVERY` |

## Deliberately not landed

| finding | why not |
|---|---|
| ISSUE-1, ISSUE-2, ISSUE-3 engine fixes | the engine is frozen during a run; landing is the weekly job's, and a run that edits its own scanner invalidates every verdict it has |
| rewriting `lean/F3Edge.lean`'s doc comment | a second post-freeze body edit would be a second instance of the blind spot ISSUE-2 names; the statements are unaffected |
| editing `cf_widened.py`'s class flag | it is C4's evidence view, the ratios reproduce, and the flag does not enter C4's statement; the engine (not the run) owns the fix |
| a blanket "no discharge if any criterion part is absent" rule | fitted to this run; see §5 |

## For the weekly job

- **engine**: ISSUE-1 (comment-blind, line-anchored `axiom`/`sorry` scan — precision, not recall),
  ISSUE-2 (freeze hashes a path, not a body), ISSUE-3 (hand-set class flag contradicting a
  neighbouring row).
- **workflow**: a self-consistency check on artifact tables (printed counts must cohere with the
  witness prose); make the exclusion of `kind: context` claims from strength accounting visible to
  a reader; require, at SCOPE, a line naming which parts of a borrowed criterion the run does not
  aim at.
- **cluster with**: the two closed runs holding the same axiom table
  (`2027-09-30-masa-functional-class`, `2027-10-01-masa-class-dependence`), and any run whose
  `anchor.json` was copied from another run's SCOPE — that class shares the §2 brief cost.
