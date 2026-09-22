# Lessons: what this machine's toolchain costs if you do not know it

Every item below cost at least one run a compile cycle or one **false fidelity FAIL**. A run reads
this file before writing Lean (the archive script renders it into the Obsidian vault as
`教训与库事实.md`). It is the repository's single source of truth for these facts; do not keep a
second copy.

## The library (Mathlib, pinned by the workspace)

| fact | consequence if unknown | what to do |
|---|---|---|
| `SignType` has **three** constructors here (`pos`, `neg`, `zero`); it is not a two-element sign type | a sign vector typed `Fin n -> SignType` makes every orthogonality statement a different, larger sum - the claim is *silently weakened* | sign vectors are `Fin n -> Bool` with `sval s i = if s i then 1 else -1` (the C39 convention) |
| there is no `Complex.I_sq` (the `I` lemmas come from `RCLike`), and `ring_nf` does **not** normalise `I^2` | `simp [Complex.I_sq]` fails; entrywise goals stall with `I^2` intact | `norm_num` knows `I^2 = -1`; close entrywise proofs with `ring_nf <;> norm_num` |
| `Finset.prod_subset`'s conclusion runs opposite to the intuition | `rw` reports "did not find an occurrence" | take `.symm`, or pass explicit `s₁`/`s₂`/`f` |
| `rw` does **not** rewrite under a binder (`∑`, `∏`, `funext`) | `rw [if_pos h]` silently does nothing inside a sum | use `simp only [if_pos h]`, which descends into binders |
| `rw` cannot unfold a `noncomputable def` that appears inside an `if` branch | "Failed to rewrite using equation theorems" | state an explicit equation lemma (`have hP : ∀ u, f u = ... := fun u => rfl`) and rewrite with it |
| `Matrix.trace_sum` does not fire under a `∑` with `rw` | the goal stays stuck at "trace of a sum" | `simp only [Matrix.trace_sum]` |
| `simp` returns the **un-normalised goal without an error** when it hits its step limit | looks exactly like "a missing lemma" | trim the simp set; isolate the identity in a scratch file first (two minutes there beat several blind recompiles) |
| an inequality that holds **only by integrality** (`|S| < n ⟹ |S| ≤ n-1`) is unreachable for `linarith` over ℝ | `linarith` fails, or the statement gets weakened into something provable but wrong | prove it in `Nat` (`omega`) and cast once with `exact_mod_cast`; `Nat.cast_sub` must be rewritten in the **hypotheses** as well as the goal, or the arithmetic sees two forms |

## The engine's conventions

| the engine | consequence if unknown | what to do |
|---|---|---|
| claim statements are cut at the first `\n  ` | a multi-line signature is extracted as its argument list alone, and the anchors and numbers are read off a fragment | every claim signature stays on **one line** |
| anchors are a **literal substring test** against `extract_statement`'s output | a hand-written anchor produces a false FAIL, "the statement was silently weakened" (four instances so far, and two positive controls where anchors were copied verbatim) | copy anchors **verbatim** from `extract_statement`; do not hide a key dimension behind an `abbrev` |
| `ar render` cannot finalise before `ar finish` (the paper is a function of the terminal state), yet G6 wants a rendered paper | a deliverable can still announce `Terminal state: None` when the run reaches SOLVED | order: render (placeholder) -> G6 -> `ar finish` -> render again |
| `ar exec` requires the artifact script to write `$AR_OUT` | the artifact is silently absent (`wrote_output=False`) | write to `os.environ["AR_OUT"]` |
| a driver that `cd`s and then calls `ar` by a relative path | whole stretches of the phase chain silently do not run | call `sh "$WS/scripts/ar"` by absolute path |
| the HYPOTHESIS phase without its `ar lit` pass | G2 refuses | record every phase's `ar lit` before closing its gate |

## Method

- **Prototype before registering.** Get the main theorem compiling in `lean/round1/proto*.lean`
  first; only then register the claim and freeze the criterion. An unverified signature must never
  enter `claims.jsonl`.
- **Cross-check numerically with an independent implementation** (explicit matrices, exhaustive
  enumeration); never share a code path with the Lean proof.
- **State the boundary.** Every claim's `gaps` says what was *not* proved: range restrictions,
  degenerate cases, the outer inputs that belong to another run.
- **Check a name before designing around it.** `Finset.sum_image` does not exist under that name;
  assuming it existed cost a design change.