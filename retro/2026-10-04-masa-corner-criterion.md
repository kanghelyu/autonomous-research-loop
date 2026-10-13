# Retrospective: run 2026-10-04-masa-corner-criterion

- run closed: 2026-10-04
- terminal state: PARTIAL
- written by: trae (the orchestrator of the run)
- written: 2026-10-04
- material read: `ISSUES.md`, `RECORD.md`, `OUTPUTS.md`, the deliverable, the audit

## 1. What the run established

The **exact** per-term criterion for the corner reduction of the axis model: a single two-body term
satisfies it **iff** `σ_max(J) = max_{a,b}|J_ab|` (decided exactly by the rational PSD test
`(max entry²)I − JᵀJ ⪰ 0`); a single one-body term iff `h` is single-axis; disjoint-support sums iff every
term's criterion holds. This refines the predecessor's "sufficient, not iff" into an exact iff for these
cases. **Would the claims answer the criterion as written before they existed?** Yes — the predecessor's
own scope section named this exact question ("which multi-string terms have interior maximisers") as
open.

## 2. Where the workflow cost time

One record-correction round: `START-NOTE.md` proposed the wrong test (`charpoly_{JᵀJ}(c)=0`), which
misclassifies when `c` is a non-largest eigenvalue; the audit measured 66/3000. The instrument and REPORT
had already used the correct PSD test (I switched during the run), so only the note needed fixing — but
the note is part of the record and had to be corrected.

## 3. What the run got wrong

1. **A wrong test in the plan/START-NOTE.** `charpoly_{JᵀJ}(max entry²)=0` is necessary but not
   sufficient (it also holds when `max entry²` is a non-largest eigenvalue). False verdict it would have
   produced: an obstruction misclassified as a corner reduction. Caught during the run (switched to the
   PSD test) and flagged by the audit; the note now records the correction.
2. **A tautological calibration check** in the first S6 (`... or True`, always passes) — the campaign's
   recurring shape; rewritten to a real assertion.
3. **Dead/placeholder code** in the first S3 (unused variables) — removed before the first run.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| a plan/START-NOTE stating a test that is sufficient but not necessary | brief | yes (note corrected; PSD test) |
| a calibration check ending `or True` | workflow | yes (S6 rewritten) |
| dead placeholder code in a check body | workflow | yes (S3 cleaned) |

## 5. Would the amendment have been right *before* this run?

- "For a numerical criterion, state it as an exact *iff* and test the edge cases (here: `max entry²` equal
  to a non-largest eigenvalue)": **yes** — the edge case is generic.
- "No check may contain a branch that makes it pass unconditionally": **yes** — recurring.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `records/corner-criterion/START-NOTE.md` | wrong charpoly test replaced by the PSD test, with the correction recorded | run artifact |
| `records/corner-criterion/REPORT.md` | §4 gains the audit's overlapping-sum counterexample (disjoint hypothesis necessary); §9 audit outcome | run artifact |

## Deliberately not landed

| finding | why not |
|---|---|
| a skill rule "numerical criteria must be stated as exact iffs with edge cases tested" | a skill change; weekly job batches it with the session's other scope findings |

## For the weekly job

Add to the session's scope/novelty cluster: **brief** — a plan/START-NOTE must not state a criterion that
is only sufficient; and **workflow** — no check may pass unconditionally (`or True`).
