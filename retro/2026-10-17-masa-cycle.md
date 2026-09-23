# Retrospective: run 2026-10-17-masa-cycle

- run closed: 2026-09-23T09:49+08:00
- terminal state: SOLVED
- written by: unknown (the orchestrator of the run, unless stated otherwise)
- written: 2026-09-23
- material read: `ISSUES.md`, `RECORD.md`, decisions ledger, `progress.log`,
  `archive/failures.jsonl`, `claims.jsonl`, the deliverable

## 1. What the run established

Run 22's forest bound `ecount S ≤ |S| − 1` is false as soon as the graph has a cycle, and this run
replaces it by the cycle-corrected bound, kernelizing the peel step (C1 `surplus_peel`), the core (C3
`surplus_core`) and the vertex collapse with the cycle term (C2 `cycle_vertex_collapse`, whose
zero-surplus branch is exactly run 22's forest collapse). 3/3 at kernel grade, 0 errors, 0 warnings.

**Would the claims answer the criterion as written before those claims existed?** Yes. The criterion
named C1–C3 and the numeric channel; the claim set did not move between SCOPE and the freeze. The one
thing the criterion deliberately does *not* require — the identification of `c` with the cyclomatic
number — is the graph-theoretic input the three claims consume as a hypothesis, and it is named as
the boundary in SCOPE, HYPOTHESIS, EXECUTE and REVIEW.

## 2. Where the workflow cost time

* **SCOPE → DONE was 2.2 minutes**, the cheapest run of the round after run 27, again because the
  mathematics was authored before the run was opened.
* **One repair round, two errors, both identifier-level**: `Subset.refl` does not exist and
  `le_of_not_lt` does not exist (the correct move is `not_lt.mp`). Both were reported by the first
  `parallel_lean.sh` pass in 3.9 s, so the cost was one compile, not one phase attempt.
* **The numeric channel was authored and run before the run was opened**, so EXECUTE cost three `ar
  exec` calls of 0.07 s each. Everything non-Lean ran concurrently; the only serialized work was the
  two Lean compiles (3.9 s each) and the local weak probe (three files).

## 3. What the run got wrong

* **The claim statement of C2 was written with a wrong closed form at first.** The first draft
  bounded the vertex expression by `max 0 (J²m − h²(m+1−c))` alone, which is false: with `c = 5`,
  `m = 10`, `J² = h²/2` the feasible region allows `b = 6` at `k = 2`, giving value `h²` while the
  single-branch form gives `0`. The two-branch form `max 0 (max (J²c − h²) (J²m − h²(m+1−c)))` is
  the correct one. Caught by checking the maximisation over the feasible region by hand before the
  claim was registered — it would have produced a false kernel statement, i.e. an unprovable claim,
  and the failure would have surfaced as a compile error in the phase rather than as a wrong result.
* **A stale artifact hash was written into the ledger.** The first `ledger.py outputs` call carried a
  mistyped sha; the corrected call appended a second event and the rendered `OUTPUTS.md` deduplicates
  by path, so the *view* is right and the *registry* keeps the superseded value. Filed as ISSUE-2,
  layer `ledger`.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| `c` is a hypothesis, not the cyclomatic number | question | no — ISSUE-1, next round's target |
| `ledger.py outputs` does not deduplicate by (id, path) | ledger | no — ISSUE-2, needs an engine change |
| the peel recursion wants `Finset.strongInductionOn`, and the empty witness is not free | workflow | yes — `workflow/lessons.md` |
| `Subset.refl` and `le_of_not_lt` do not exist | workflow | yes — `workflow/lessons.md` |

## 5. Would the amendment have been right *before* this run?

* **"Check an existential witness against every conjunct before registering the claim"** — yes. The
  empty core `T = ∅` satisfies the core condition vacuously but violates the surplus inequality
  (`surplus ∅ = 1`), so the claim would have asserted a false statement about any graph with several
  independent cycles. The rule is general: an existential with a cheap witness needs the *other*
  conjuncts checked against that witness, and it is not fitted to this run.
* **"The ledger must not carry a superseded value"** — yes, and it is a property of the tool rather
  than of this run's data.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `workflow/lessons.md` | the peel induction and the non-free empty witness; the two missing identifiers | — |

## Deliberately not landed

| finding | why not |
|---|---|
| a graph model carrying the cycle space, to kernelize the identification of `c` | it is a *question* (ISSUE-1), not a workflow defect, and it is a substantial modelling decision for the next round |
| a fix to `ledger.py` | it is an engine change; the issue is filed at layer `ledger` for the weekly job |

## For the weekly job

Cluster with run `2026-10-11-masa-forest` (whose leaf condition this run replaces) and with
ISSUE-2, layer `ledger`, which is the only engine/ledger defect filed from this round.
