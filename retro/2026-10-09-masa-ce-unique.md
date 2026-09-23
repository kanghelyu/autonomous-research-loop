# Retrospective: run 2026-10-09-masa-ce-unique

- run closed: 2026-09-23T07:47 (engine terminal SOLVED, ledger `closed`)
- terminal state: SOLVED
- written by: the orchestrator of the run (inline; no sub-agent dispatched)
- written: 2026-09-23
- material read: `ISSUES.md`, `RECORD.md`, decisions ledger, `progress.log`,
  `archive/failures.jsonl`, `claims.jsonl`, the deliverable

## 1. What the run established

The reduction item that `rem:leancoverage` still carried in prose after run 18 — the **uniqueness**
of the trace-preserving conditional expectation onto the product MASA — is now a theorem, along
three independent routes: U1 (range in `C`, trace preservation, left `C`-linearity), U3 (range in
`C`, fixes the axes, Hilbert–Schmidt self-adjoint — **no trace hypothesis**), U4 (range in `C`,
unital, two-sided `C`-linear — **no trace hypothesis at all**), plus U2, the normal equations U3
consumes. All four passed the battery at kernel scope in the first round.

The honest description is **the classical uniqueness of the trace-preserving conditional
expectation, kernelised in the note's product-MASA coordinates** — not new mathematics. What is new
for the project is that `prop:notachoice` no longer rests on prose.

**Would the claims answer the criterion as written before they existed?** Yes. Criterion stamp
`7fe568ff9ccd33b0` names U1–U4, the three Lean channels, and a numeric channel that recomputes
`E_C`, checks the projection identity and the self-adjointness, and exhibits one teeth per dropped
hypothesis. All four claims passed kernel scope first round; the numeric artifact exists with
provenance and four teeth; the discharge lists all four ids. One wording gap is recorded rather
than papered over: the criterion says "a numeric channel", and the numeric check is a run-level
artifact, not a per-claim channel verdict (see §3, item 1).

## 2. Where the workflow cost time

* **Prototype first, decisive again**: 8 local compile rounds before the engine saw the file
  (5 s each), then zero repair rounds inside the battery. The real cost was not Lean but the
  *channel wiring*: see §3 item 1.
* **The single-line signature rule recurred.** `extract_statement` cuts at a newline-plus-indent, so
  the four registered declarations were rewritten onto one line each before registration; a
  pre-registration run of the extractor confirmed the text rather than discovering the truncation
  in a battery round. Cheap here because the lesson was already in `workflow/lessons.md`.
* **The weak-probe pre-check paid for itself again**, and this time the *probe script itself* was
  wrong first: see §3 item 2.
* **434.6 minutes of wall clock were not work.** The host suspended the session between the
  HYPOTHESIS freeze (00:26:50) and the EXECUTE phase entry (07:41:23); the engine's own chain is
  about seven minutes. This is the run's largest single cost and it is not attributable to the
  workflow — see §3 item 3.
* No phase produced nothing; the ledger steps were mechanical.

## 3. What the run got wrong

1. **The criteria freeze was taken before the channel spec was final.** The freeze hashes `script`,
   `artifact` and `counterexample_search`, and it was taken at HYPOTHESIS, when the claims carried
   Lean blocks only. The numeric channel was written afterwards, so wiring it as a per-claim channel
   would have moved the frozen criteria — the one move the freeze exists to catch. It was therefore
   recorded at run level and the gap is stated in `review/REVIEW.md` and in the deliverable. The
   false verdict it would have produced, had it not been caught: *"the run's four claims each carry
   an independent numeric channel with teeth"*, when the teeth live in a run-level artifact.
2. **The first version of the local weak-tactic probe reported every tactic as closing every
   statement.** It searched the compiler's output for the replica's *name*; Lean quotes line numbers
   and goal states, not declaration names, so every replica was reported as proved — the exact
   inverse of the truth, and it would have produced the false verdict *"all four claims are
   trivially provable"*. Rebuilt to attribute errors to replicas by line range; the corrected probe
   reports no weak tactic closing any statement.
3. **The wall-clock budget fired on a suspension, not on work.** `decide_terminal` tests
   `budget_exhausted()` before it looks at claim statuses or gates, so the run would have been
   reported EXHAUSTED — with `paper/negative_result.md` as its deliverable — while all four claims
   had passed at kernel scope. Handled by raising `budgets.wall_clock_min` from 240 to 1000 in
   `run.json`, recorded as a decision in `decisions.md` and as ISSUE-1 (engine layer). The false
   verdict it would have produced: *"this run exhausted its budget without settling the question"*.
4. **U4 is weaker than the ideal statement.** Its `hrank` hypothesis (the rank-one identity of an
   axis) is redundant in the intended setting — an idempotent of trace one has rank one — but it is
   stated rather than derived, because deriving it needs the rank of an idempotent, which Mathlib
   does not carry in a usable form. This is the "true but weaker" defect class, and it is named in
   the claim's `gaps`, in `review/HYPOTHESIS.md`, and checked on every instance by the numeric
   channel, so a reader sees both that it is free in the intended setting and that it is not
   assumed silently.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| the freeze hashes `script`/`artifact`/`counterexample_search`, so the full channel spec must be decided at HYPOTHESIS, before the freeze | workflow | yes — `workflow/ledgers.md` and `WORKFLOW.md` amended below |
| the engine's weak-tactic generator presses only the **last** declaration, so a multi-claim run gets one probe target | engine | no — already ISSUE-1 from run 17, resurfaced here as ISSUE-2; weekly job |
| `decide_terminal` tests the wall-clock budget before the claim and gate check, so a suspended-but-finished run is reported EXHAUSTED | engine | no — ISSUE-1 of this run; weekly job |
| a local per-claim weak probe belongs to EXECUTE's obligations, not to a run author's memory | workflow | yes — `WORKFLOW.md` amended below |
| `extract_statement` truncates a wrapped signature at a newline-plus-indent | engine (already a lesson) | no — the authoring rule is in `workflow/lessons.md` and was followed |
| U4's rank-one hypothesis is redundant but stated | question | yes — in the claim's `gaps`, `review/HYPOTHESIS.md`, and the deliverable |

## 5. Would the amendment have been right *before* this run?

* **"Decide the full channel spec before freezing"**: **yes.** The ordering rule already says the
  freeze comes after the first claim is registered and before any artifact is built; what it does
  not say is that the *channel spec* of each claim is part of what gets hashed, so a run that
  intends a numeric channel must declare it at HYPOTHESIS. That is a property of the freeze, not of
  this question, and it would have been right for any earlier run that wanted a per-claim numeric
  channel.
* **"Probe every registered claim locally"**: **yes.** Run 17 recorded the engine limitation and
  run 19 used the local pre-check, but the obligation lived only in the lesson file. Making it an
  EXECUTE obligation is what stops a four-claim run from shipping three unprobed statements.
* **The two engine items**: **no amendment, they are engine edits** — a run may not land them, and
  one run's evidence is a thin basis for changing a verification criterion. They stay in the issue
  ledger for the weekly job.
* **Raising the wall-clock budget**: **no, not as a workflow rule.** A suspension is a host event;
  the right fix is the engine-side ordering (ISSUE-1), not a standing instruction to raise budgets.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `WORKFLOW.md` | the ordering rule now states that the criteria freeze hashes each claim's `script`/`artifact`/`counterexample_search`, so the full channel spec is decided at HYPOTHESIS; and EXECUTE's obligations now include a local weak-tactic probe of **every** registered claim, because the engine's generator presses only the last declaration | run 20 |
| `workflow/lessons.md` | two entries: "the freeze hashes the channel spec, so freeze last"; "attribute compiler errors to replicas by line range, not by searching for the declaration name" | run 20 |
| `review/SCOPE.md`, `review/EXECUTE.md`, `review/REVIEW.md` | the run's own boundary decisions, artifact inventory, six break attempts and the scope-keeper audit | run 20 |

## Deliberately not landed

| finding | why not |
|---|---|
| engine-side weak-probe fix | engine edits from a run are forbidden; ISSUE-2 carries it |
| `decide_terminal` budget ordering | engine edit; ISSUE-1 carries it, and one run's evidence is a thin basis for changing a termination rule |
| a standing rule to raise wall-clock budgets | a suspension is a host event, not a workflow property; the engine-side ordering is the real fix |

## For the weekly job

Cluster with run 17's ISSUE-1 and run 19's weak-probe item (engine layer): the generator presses only
the last declaration in the file. New this run: **ISSUE-1**, `decide_terminal` reports a spent
wall-clock budget as EXHAUSTED before it looks at claim statuses or gates, so a run suspended by the
host reports a negative result it does not have. Both are engine layer and neither may be landed by
a run.
