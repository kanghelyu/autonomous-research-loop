# Retrospective: run 2026-09-28-masa-projalg

- run closed: 2026-09-28
- terminal state: SOLVED
- written by: the orchestrator of the run

## 1. What the run established

The **projector algebra** behind `prop:matrixcheck(2)`, at kernel grade for arbitrary `n`: the
Pauli square law `(n.sigma)^2 = |n|^2 * 1` (E1) and its unit case (E2), the single-site
orthogonality `p_s p_t = delta p_s` (E3), the n-site orthogonality (E4), and the trace-of-square
identity `Tr(W^2) = sum_s a_s^2` for `W = sum_s a_s p_s` (E5). First battery pass, 5/5.

With the trace runs (`Tr(p_s V) = L(s)`) and the sign run (`sum_s L(s)^2 = 2^n sum A^2`), the
reduction now has all four of its algebraic layers in the kernel; what remains for
`Phi_V = 2^n g(u)` is the maximiser relation and the identification `W = E_C(V)`.

## 2. Where the workflow cost time

- **Nine compile cycles**, all Lean-level, none mathematical: `rw` does not unfold a
  `noncomputable def` inside an `if` (needed an explicit equation lemma `hP`); `rw` does not rewrite
  under binders (needed `simp only`); `Matrix.trace_sum` must be applied under the sum binder;
  `Complex.I_sq` does not exist under that name in this Mathlib and `ring_nf` does not normalize
  `I^2` (a scratch test showed `norm_num` does, so the entrywise closers became
  `ring_nf <;> norm_num`); one `simp` step-limit stall (the goal returned un-normalised, with `I^2`
  intact, without an error).
- The scratch test (`/tmp/vtest.lean`) that isolated `I^2` was the turning point: two minutes of
  testing saved several blind recompiles.

## 3. What the run got wrong

1. **A `simp` step-limit stall was mistaken for a missing lemma.** The first `vec_sq` attempt
   returned the goal with `Complex.I ^ 2` intact; the diagnosis was "simp lacks an `I^2` lemma",
   which is wrong -- the default simp set handles `I^2`, and my *explicit* argument list plus a large
   unfolding set had stalled the simplifier.
   **False verdict it could have produced**: none (a compile error), but the misdiagnosis could have
   led to a workaround lemma inside the run rather than fixing the simp set. Worth naming: when a
   tactic returns a goal "unchanged", that is not always evidence that the tactic lacks the rule.
2. **`Complex.I_sq` was assumed to exist.** In this Mathlib the `I` lemmas come from `RCLike`
   (`I_mul_I_of_nonzero`); there is no `Complex.I_sq`. Caught by the compiler.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| `Complex.I_sq` absent; `norm_num` knows `I^2 = -1`; `ring_nf` does not | brief (library facts) | no -- belongs in the brief's Lean-hints list |
| a stalled `simp` looks like a missing lemma | none (a tactic-diagnosis habit) | -- |

## 5. Would the amendment have been right *before* this run?

The library facts: **yes** -- the brief should carry a short "Lean hints" list for this project
(`Bool` signs, `norm_num` for `I^2`, `simp only` for rewriting under binders, single-line claim
signatures, anchors copied from `extract_statement`). Every one of those five items has now cost at
least one run a compile cycle or a false FAIL. That is a brief-maintenance item for the weekly job.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| (none) | no workflow-layer amendment | -- |

## Deliberately not landed

| finding | why not |
|---|---|
| Lean-hints list for the brief | `brief/` is not editable by a run; the weekly job assembles it from the accumulated retro items |

## For the weekly job

- **Brief maintenance (layer `brief`), now with five accumulated items:** `Bool` sign vectors
  (SignType has `zero`); `norm_num` for `Complex.I^2` (no `Complex.I_sq`; `ring_nf` does not
  normalise it); `simp only` to rewrite under binders; single-line claim signatures; anchors copied
  verbatim from `extract_statement` (with the four false-FAIL instances and two positive controls to
  support it).