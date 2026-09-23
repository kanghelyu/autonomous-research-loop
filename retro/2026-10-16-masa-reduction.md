# Retrospective: run 2026-10-16-masa-reduction

- run closed: 2026-09-23T09:38+08:00
- terminal state: SOLVED
- written by: unknown (the orchestrator of the run, unless stated otherwise)
- written: 2026-09-23
- material read: `ISSUES.md`, `RECORD.md`, decisions ledger, `progress.log`,
  `archive/failures.jsonl`, `claims.jsonl`, the deliverable

## 1. What the run established

The general two-body corner reduction is kernel. P1 `two_body_vertex_bound`: every admissible point
of the reduced functional in the squared components is dominated by some axis assignment, proved by
`Finset.induction_on` over the set of sites already placed at a vertex, carrying the intermediate
admissible point and the accumulated bound. P2 `vertex_max_attained`: one assignment's vertex value
dominates every admissible point, so the maximum lies in the finite family of assignments. 2/2 at
kernel grade, 0 errors, 0 warnings.

**Would the claims answer the criterion as written before those claims existed?** Yes, and unusually
directly: the criterion named exactly P1 and P2, both were stated before the Lean work was written,
and both verified on the first compile of the file. No narrowing was needed this time — the
criterion was written at SCOPE, the reformulation was already decided from the earlier run's own
retro, and the claim set did not move. What remains outside is the equality case, which the
criterion never asked for and which is recorded as ISSUE-1.

## 2. Where the workflow cost time

* **SCOPE → DONE was 3.7 minutes**, the cheapest run of the round, because the mathematics was
  authored *before* the run was opened. The engine's phases, gates and dispatches cost about 40
  seconds of that; the Lean verification battery about 15. This is the payoff of the batch
  discipline: authoring several prototypes first and only then opening runs.
* **No repair round.** The file compiled on the first attempt and the weak probe was clean on the
  first run, so no EXECUTE iteration was spent.
* **The only real cost was the one the plan named**: the cold `lake env lean` compile for evidence
  (`parallel_lean.sh`, 3.4 s) and the weak probe (two files, ~10 s). Both are memory-bound and
  serialised; everything else in the run was concurrent.

## 3. What the run got wrong

* **The numeric channel's first version reused the earlier run's script unchanged.** That script's
  `boundary` field said the reduction's conclusion was *not* kernel — which was true for that run
  and false for this one. It would have produced the false verdict that the artifact still
  disclaims the very claim the run registers. Caught before the artifact was recorded: the field
  now says the conclusion *is* kernel and that checks D and E are corroboration, not substitutes.
* **No other defect.** The claim generator, the anchors and the freeze check all passed first time.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| the equality case of the reduction is open (maximiser set not unique) | question | no — ISSUE-1, next round's target |
| reusing another run's numeric script without re-reading its `boundary` prose | workflow | yes — `workflow/lessons.md` |

Default is *question* -- most findings are a hard question, not a wrong workflow. This run's two
findings split one each.

## 5. Would the amendment have been right *before* this run?

* **"Re-read a reused script's `boundary`/`scope` prose against the new run's claim set"** — yes.
  The rule is not fitted to this run: the same script is reused across the whole general-`V` family,
  and its prose describes the *previous* run's epistemic state. It would have caught this defect
  without knowing anything about this run's outcome.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `workflow/lessons.md` | a reused numeric script's `boundary` prose must be re-read against the new claim set, not inherited | — |

## Deliberately not landed

| finding | why not |
|---|---|
| the equality case as a new run | it is a *question*, not a workflow defect; it belongs in the issue ledger and in the next round's plan |
| widening the reduction to couplings with `a k = b k` | the model never produces them (the trace factorisation is between distinct sites); the hypothesis is part of "two-body", not a gap |

## For the weekly job

Cluster with the earlier general-`V` runs: ISSUE-1 of `2026-10-14-masa-rh-general` (the obstruction
this run removed) and ISSUE-1 here (the equality case it leaves). Layer: *question*. No engine or
ledger issue is filed from this run.
