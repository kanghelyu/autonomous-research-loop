# Retrospective: run 2026-09-29-masa-maxclass

- run closed: 2026-09-29
- terminal state: SOLVED
- written by: the orchestrator of the run

## 1. What the run established

The **strict classification** of the uniform-chain maximisers, at kernel grade: every nonempty
proper subset is strictly below the maximum (F1), and away from the critical ratio the maximiser is
unique -- the full set when `h^2 n < J^2(n-1)` (F2), the empty set when `J^2(n-1) < h^2 n` (F3).
First battery pass, 3/3. This is the critical-ratio content of `thm:isingchain` that the companion
collapse run did not cover.

Together with the collapse (`max = max(h^2 n, J^2(n-1))`), `thm:isingchain`'s vertex level is now
kernel *including* its maximiser set away from the critical ratio.

## 2. Where the workflow cost time

Five compile cycles, all Lean-level:

1. `linarith` cannot derive `|S| <= n-1` from `|S| < n` over the reals (integrality is not linear
   arithmetic). Fixed by doing the inequality in `Nat` with `omega` and casting once.
2. The `Nat.cast_sub` identity `↑(n-1) = ↑n - 1` had to be applied to the *hypotheses* as well as
   the goal; the first attempt rewrote only the goal, so `linarith` saw two forms.
3. `ne_of_lt` (not `not_le.mpr`) is what turns `W < max` into `W != max`.
4. A redundant `ring` after a `rw` that already closed the goal ("No goals to be solved").
5. The base file needed the run's own directory (copy of the companion run's file) before appending.

## 3. What the run got wrong

**A real-analytic fact was assumed to be linarith-able.** "If `a < n` then `a <= n - 1`" is false
over the reals in general; it is true here only because `a` and `n` are naturals.
**False verdict it could have produced**: none directly (a compile failure), but had the run instead
*weakened* the statement to `|S| <= n` (which linarith can prove), F1 would have become unprovable in
the `h^2 >= J^2` regime and the run would have spent time on a phantom difficulty. The lesson:
when an inequality is only true by integrality, prove it in `Nat` and cast.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| "integrality-真"不等式要在 `Nat` 里证再 cast | brief (Lean hints) | no -- belongs with the accumulated Lean-hints list |

## 5. Would the amendment have been right *before* this run?

**Yes** -- the Lean-hints list now has a sixth item: "inequalities that hold only by integrality must
be proved in `Nat` (`omega`) and cast; `linarith` sees only the reals". It is a property of the
library and the tactic, not of this question.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| (none) | no workflow-layer amendment | -- |

## Deliberately not landed

| finding | why not |
|---|---|
| Lean hints (sixth item) | `brief/` is not editable by a run; the weekly job assembles the list |

## For the weekly job

- **Brief maintenance (layer `brief`), now six items.** The new one: integrality-only inequalities
  go through `Nat` + `omega` + one cast. The list is also mirrored in the Obsidian archive
  (`lessons-and-library-facts.md`) so runs can read it before starting.