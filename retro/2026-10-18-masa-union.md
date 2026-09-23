# Retrospective: run 2026-10-18-masa-union

- run closed: 2026-09-23T10:35+08:00
- terminal state: SOLVED
- written by: unknown (the orchestrator of the run, unless stated otherwise)
- written: 2026-09-23
- material read: `ISSUES.md`, `RECORD.md`, decisions ledger, `progress.log`,
  `archive/failures.jsonl`, `claims.jsonl`, the deliverable

## 1. What the run established

The counting route to the obstruction `dim L < dim V` is closed, and the per-pair input is now exact.
U1 `ker_eq_span_cross`: the kernel of the difference of the two projections is exactly the line
spanned by the cross product of the two directions, given linear independence. U2 and U3 give the
exact kernel dimension one and range dimension two. U4 `union_bound_cannot_certify` is the negative
result in kernel form: the union bound is already at least the ambient dimension once the family has
two members of dimension at least two. 4/4 at kernel grade, 0 errors, 0 warnings.

**Would the claims answer the criterion as written before those claims existed?** Yes, with one
declared narrowing. The question asks whether stratifying the pair family by the number of differing
sites repairs the count — and that was answered **before any Lean was written**, arithmetically: the
stratified bound `19 − 3k + k²` is `17` at `k = 1` and `17` at `k = 2` against `dim V = 15`, constant
and above the ambient dimension at each. So the criterion was written around the two things that
remain answerable: the exact per-pair input, and the negative result about the bound. The narrowing is
declared in SCOPE and HYPOTHESIS and the obstruction is filed as ISSUE-1.

## 2. Where the workflow cost time

* **SCOPE → DONE was 2.4 minutes**, again because the mathematics and the numeric channel were
  authored before the run was opened.
* **The authoring cost was four repair rounds on the Lean file**, all reported by the compiler in
  full and all fixed in place. Three of the four were the same kind of cost: API facts that are not
  guessable. The fourth was a real design correction (see §3).
* **Everything non-Lean ran concurrently.** The only serialised work was the four compiles (~3.5 s
  each) and the weak probe over four names.

## 3. What the run got wrong

* **The first design used `Submodule.orthogonal`, and it does not typecheck here.** `EuclideanSpace ℝ
  (Fin 3)` is `WithLp 2 (Fin 3 → ℝ)` in this Mathlib, not `Fin 3 → ℝ`, so `InnerProductSpace ℝ (Fin 3
  → ℝ)` does not resolve and neither `Submodule.orthogonal` nor the inner-product notation is
  available on the coefficient space. The orthogonal-complement route to the same statement is the
  obvious one and it costs a compile to rule out. **The false verdict it would have produced**: none —
  this failed at compile time. Its cost is the two compiles it took to notice, and the *recorded*
  value is that the next run should reach for the cross product first.
* **`Subset.refl` and `le_of_not_lt` do not exist**, and `Submodule.mem_orthogonal`'s pattern does not
  match through a coercion. Three identifier-level errors, one compile.
* **The artifact hash was mistyped into the ledger for the second consecutive run.** Filed as
  ISSUE-2, and this time with the recurrence named, because two consecutive occurrences make it a
  workflow defect (the step is "hash the file, then write the outputs line", and the hash is being
  typed) as well as a ledger one (the registry keeps the superseded value with no marker).

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| `dim L < dim V` is open and needs a genericity input | question | no — ISSUE-1, next round's target |
| the registry keeps a superseded hash; second consecutive run | ledger + workflow | no — ISSUE-2; the workflow half is landed in `lessons.md` |
| `EuclideanSpace ℝ (Fin 3)` is not `Fin 3 → ℝ`, so the orthogonal route does not typecheck | workflow | yes — `workflow/lessons.md` |
| `dotProduct` is unqualified and `⬝ᵥ` is `rfl` to the coefficient sum | workflow | yes — `workflow/lessons.md` |

## 5. Would the amendment have been right *before* this run?

* **"Reach for the cross product, not the orthogonal complement, when the statement is about `Fin 3`"**
  — yes, and it is not fitted to this run: the two-local model is `Fin 3` throughout, and every
  statement about a three-dimensional coefficient space will hit the same instance-resolution wall.
* **"Compute the hash in the same command that writes the outputs line"** — yes. It is a property of
  the step, not of this run's data, and it has now failed twice.
* **"Do the arithmetic before writing the criterion"** — this is what the run did right, and it is
  worth naming as a positive: the stratified count was computed and found constant *before* the
  criterion existed, which is why the narrowing is declared rather than discovered.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `workflow/lessons.md` | the `WithLp` instance-resolution wall and the cross-product route; `dotProduct` unqualified | — |

## Deliberately not landed

| finding | why not |
|---|---|
| a genericity hypothesis for the union | it is a *question* (ISSUE-1), not a workflow defect |
| a fix to `ledger.py` | engine change; ISSUE-2 is filed at layer `ledger` for the weekly job |
| a rule "never use `Submodule.orthogonal` on `Fin n → ℝ`" | too narrow — the general rule (check the instance, prefer the concrete route) is what landed |

## For the weekly job

Cluster with run `2026-10-12-masa-dim` (whose per-pair half this run sharpens) and with ISSUE-2,
layer `ledger`, which is now a recurrence across two runs and is the only engine/ledger defect filed
from this round.
