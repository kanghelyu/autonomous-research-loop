# Retrospective: run 2026-10-01-masa-critical-tie

- run closed: 2026-10-01
- terminal state: SOLVED (4 claims, all `kernel`; 0 refuted, 0 open; first battery pass)
- written by: the orchestrator of the run
- material read: `ISSUES.md`, `RECORD.md`, `progress.log`, `claims.jsonl`,
  `lean/round1/C1.lean`, `artifacts/scripts/tie_recompute.py`, `artifacts/out/TIETEST.json`

## 1. What the run established

The **critical-ratio tie** of `thm:isingchain`: at `h^2 n = J^2 (n-1)` both extremes attain
the maximum and the maximum is `0` (T1); the maximisers are **exactly** `empty` and `univ`
(T2); the tie condition is equivalent to `|J|/|h| = sqrt(n/(n-1))` (T3); the maximiser set
has cardinality exactly two (T4). With this, **`thm:isingchain` is kernel in every part**,
and `rem:leancoverage`'s "not kernel" list is down to a single item (`W = E_C(V)`).

**Would the claims answer the criterion as written before they existed?** Yes — T1–T4 are
the anchor's items (i)–(iv) verbatim: the anchor was written from the note's sentence
("at both if and only if `|J|/|h| = sqrt(n/(n-1))` ... there are exactly two"), the criteria
projection is unmoved, and no claim was added, dropped or reworded after the freeze.

## 2. Where the workflow cost time

Seven minutes wall clock, of which the Lean work was three iterations:

1. **Two `linarith` failures that needed explicit products.** Cancelling `J^2` requires
   multiplying an equation by `n` and by `|S|`; `linarith` cannot multiply by a *variable*,
   so both steps became explicit `calc` chains and a `mul_left_cancel₀`. The template
   (hypothesis → multiply → cancel) is worth remembering: it is the third time in this
   project that a nonlinear cancellation has cost a compile round.
2. **One `rw` in the wrong direction** (`rw [hcontra]` where `rw [← hcontra]` was meant) in
   the pair-distinctness step of T4.
3. **G5 refused after the roles had been recorded** — they were recorded while the run was
   still in VERIFY, and `unrecorded_roles` filters by the phase field, which is the current
   phase at record time. Cost: re-entering REVIEW and re-recording. ISSUE-1.

## 3. What the run got wrong

**The numeric channel's first version had the ratio inverted.** It used
`|h| = |J| sqrt(n/(n-1))` where the tie is `|J|/|h| = sqrt(n/(n-1))`, i.e.
`|h| = |J| sqrt((n-1)/n)`. **False verdict it would have produced**: none for the Lean
claims (the Lean statement is the correct direction), but had the script been the *only*
evidence for the claim — a `finite`-scope version of this run — the run would have reported
a refutation of a true statement, or worse, a corroboration of the inverted false one had
the expectation been coded to match the bug. The tie-row enumeration caught it (single
maximiser `empty` at every row) and the teeth section caught the reversed regime map.

**A gate-refusal loop that was avoidable.** Recorded as ISSUE-1: it is a property of how
the ledger keys dispatch lines, not of this question, and it now costs every run that
records its roles early.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| dispatch roles are keyed to the phase current at record time | workflow (`workflow/lessons.md`) | yes |
| non-linear cancellation (`multiply by n`, then cancel `J^2`) needs explicit `calc`, not `linarith` | brief (Lean hints) | no — weekly job |
| the numeric channel must be checked against its own units/direction | question-specific | artifact fixed in place; the failure is recorded in `EXECUTE.md` §2 |
| `RW` direction in a pair-distinctness argument | brief (Lean hints) | no — general Lean skill, not a library fact |

## 5. Would the amendment have been right *before* this run?

* **Dispatch roles keyed to the current phase** — yes: it is a property of the ledger, and
  it fired in the immediately preceding run as well.
* **Explicit `calc` chains for nonlinear cancellation** — yes as a hint (it is a tactic
  property, not a fact about this family): "`linarith` cannot multiply by a variable; write
  the multiplication as a `calc` step, or use `mul_left_cancel₀`".
* **Checking the direction of a ratio against an independent enumeration before trusting
  either** — yes, and it is already the run's practice; the lesson is that a *check* can be
  the thing that is wrong, which is why the teeth test is stated as an assertion on the
  failure direction rather than only on the headline.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `workflow/lessons.md` | one engine-convention row: dispatch roles are keyed to the phase current when they are recorded, so record each phase's roles while in that phase | working copy (engine v3.2.3) |
| `workflow/lessons.md` | one method bullet: `linarith` cannot multiply by a variable — write the multiplication as a `calc` step and cancel with `mul_left_cancel₀` | working copy |

## Deliberately not landed

| finding | why not |
|---|---|
| a run may not edit `scripts/arlib/**`, so nothing about `unrecorded_roles` itself is changed | engine layer; ISSUE-1 for the weekly job |

## For the weekly job

* **ISSUE-1 (workflow, landed)** — dispatch-role phase keying, now a row in
  `workflow/lessons.md`; the engine-side question (should the role be matched by phase *or*
  by "recorded at or before the gate"?) belongs to the weekly job.
* **Brief** — the Lean-hint list gains the nonlinear-cancellation item. Note the contrast
  with the previous run, whose `Nat`/integrality item was not needed here: the list should
  keep both, flagged by what each is for (integrality vs. variable multiplication).
* **Positive controls this run adds**: the anchor copied verbatim → no fidelity FAIL; the
  weak-tactic probe pre-run → nothing to discover at the battery; the numeric channel's
  teeth fired on the run's own bug, which is the strongest form of "the check can fail".