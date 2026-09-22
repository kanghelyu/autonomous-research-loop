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
| `Function.update_same` / `Function.update_noteq` **do not exist** under those names in this Mathlib; they are `Function.update_self (a) (v) (f) : update f a v a = v` and `Function.update_of_ne (h : a ≠ a') (v) (f) : update f a' v a = f a` | a `∃`-witness built with `Function.update` fails to elaborate, and the error reads as a missing binding | use the two names above; note `update_of_ne` wants `a ≠ a'` in that order (`i ≠ j`, not `j ≠ i`). Cost one compile round in run `2026-10-03-masa-onebody` |
| the `∑ i in s, f i` binder is **not parsed** in some files of this workspace, while `∑ i, f i` and `∑ i ∈ s, f i` are | `unexpected token 'in'; expected ','` at the `in`, which reads like a syntax error in the *body* | write the sum over the whole index type and move the `if` inside the summand (`∑ i, (if i = j then 0 else m i ^ 2)`) instead of using `Finset.sum_erase_add`. Cost one compile round in run `2026-10-03-masa-onebody` |
| `if_pos` / `if_neg` are deprecated (warnings, not errors) in this Mathlib | the compile is noisy and a strict-lint setup would stop | `ite_eq_left` / `ite_eq_right` |

## The engine's conventions

| the engine | consequence if unknown | what to do |
|---|---|---|
| claim statements are cut at the first `\n  ` | a multi-line signature is extracted as its argument list alone, and the anchors and numbers are read off a fragment | every claim signature stays on **one line** |
| anchors are a **literal substring test** against `extract_statement`'s output | a hand-written anchor produces a false FAIL, "the statement was silently weakened" (four instances so far, and two positive controls where anchors were copied verbatim) | copy anchors **verbatim** from `extract_statement`; do not hide a key dimension behind an `abbrev` |
| `ar render` cannot finalise before `ar finish` (the paper is a function of the terminal state), yet G6 wants a rendered paper | a deliverable can still announce `Terminal state: None` when the run reaches SOLVED | order: render (placeholder) -> G6 -> `ar finish` -> render again |
| `ar exec` requires the artifact script to write `$AR_OUT` | the artifact is silently absent (`wrote_output=False`) | write to `os.environ["AR_OUT"]` |
| a driver that `cd`s and then calls `ar` by a relative path | whole stretches of the phase chain silently do not run | call `sh "$WS/scripts/ar"` by absolute path |
| the HYPOTHESIS phase without its `ar lit` pass | G2 refuses | record every phase's `ar lit` before closing its gate |
| `ar finish` **fixes** the terminal state at the moment it runs, and G7 is derived from `anchor.json` | a run whose claims all pass but whose discharge (`ar anchor --met`) is recorded *after* `ar finish` is written down as `PARTIAL` and stays that way until `ar finish` is run again (demonstrated by run `2026-09-30-masa-maxrelation`: PARTIAL -> `--met` -> re-`finish` -> SOLVED) | order: `ar anchor --met` -> `ar finish` -> `ar render`; if the order was already broken, re-run `ar finish` (it recomputes via `decide_terminal`) |
| the Lean channels return **SKIP**, not FAIL, when mathlib is not discovered — and `find_mathlib()` does not look in `~/lean-mathlib4` | a battery run reports every claim `verified` at a *reduced* scope (`finite`), with nothing red; `G7` is the only guard | set `AR_MATHLIB`/`AR_LAKE` explicitly — a non-interactive shell does not source `~/.bashrc`, where this host keeps them (concrete values in `$WS/LOCAL.md`): `export AR_MATHLIB="$HOME/lean-mathlib4" AR_LAKE="$HOME/.elan/bin/lake"`. Re-run `ar verify` and check that `lean_kernel=PASS`, not `SKIP` |
| `ar exec --script` resolves the path against the **caller's** cwd, not the run root | `exit=2`, `wrote_output=False`, and then a `FileNotFoundError` from the provenance layer | pass an absolute script path |
| dispatch lines are keyed to the phase the run is **in** when they are recorded, and a phase's gate checks its own key | roles recorded "early" (while still in the previous phase) leave the gate refusing with "the roles the plan asks for in the X phase were neither dispatched nor declared inline", although they were recorded minutes earlier (cost two gate refusals across runs `2026-09-30-masa-maxrelation` and `2026-10-01-masa-critical-tie`) | record each phase's roles **after** `ar phase --to <that phase>`; if the gate already refused, move back with `ar phase --to <that phase>`, re-record, close the gate, and advance again |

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
- **Pre-run the weak-tactic probe before registering.** The engine's generator targets the **last**
  declaration in the file and replaces its proof with ten weak tactics; it can be reproduced in a
  dozen lines (context + renamed replicas of the declaration + one tactic each) and compiled with
  `lake env lean` in a minute, so a claim that a weak tactic would close never reaches the battery.
  Two details: the engine concatenates stdout+stderr when parsing errors (this Lean prints to
  stdout), and a `/-- ... -/` docstring immediately before the last declaration produces a harmless
  `unexpected token 'set_option'` line *outside* every replica's span.
- **`linarith` cannot multiply by a variable.** A step like "multiply `J^2 adj(S) = h^2 |S|` by
  `n`, then use `h^2 n = J^2 (n-1)`" must be written as a `calc` chain of `ring`/`rw` steps, and
  the resulting equality `J^2 * X = J^2 * Y` is cancelled with `mul_left_cancel₀ (ne_of_gt hJ2)`.
  Cost a compile round in run `2026-10-01-masa-critical-tie` (and is the third nonlinear
  cancellation to cost one in this project).
- **A `≠` goal cannot be rewritten like an equation.** `rw [hlin] at hcon` fails when `hcon` is a
  `≠` hypothesis or the goal is `a ≠ b`; the difference form is what the lemmas match. Go through
  `sub_eq_zero` (`have hsub : a - b = 0 := sub_eq_zero.mpr hcon`, rewrite in `hsub`, and close with
  `sub_eq_zero.mp`), or `rw [ne_eq, sub_eq_zero]`. Cost three rounds in run
  `2026-10-02-masa-thin-exception`.
- **"Avoid finitely many values" has a one-line proof.** For a finite `F : Finset ℝ` and `δ > 0`,
  `∃ s, 0 < s ∧ s < δ ∧ s ∉ F` follows from `Set.Ioo_infinite` plus `Set.Finite.subset` by
  contradiction. Prefer it to `Finset.min'` over the positive elements: `min'`'s nonemptiness
  argument is not interchangeable with a membership witness, and the avoidance form is what a
  generic-perturbation argument actually needs (it is `exists_pos_lt_notMem` in the run
  `2026-10-02-masa-thin-exception`'s file).
- **A numeric check's teeth must be shown to fire on the case where the phenomenon is absent.**
  Three runs in a row now (`2026-10-02-masa-thin-exception`, `2026-10-03-masa-onebody`,
  `2026-10-04-masa-rh-skeleton`) the first version of the numeric channel passed while one of its
  "teeth" was structurally unable to bite: a predicate that skipped the very site it was asked
  about, a sub-count that relied on random sampling landing within `1e-9` of a maximum in dimension
  three (it never does), and an inflated-constant test whose violating direction was *sampled* —
  which finds it only on nearly degenerate instances (`75/300`). The rule, sharpened: for every
  teeth condition exhibit the configuration on which it *fails* if the phenomenon is absent, and
  **construct that configuration exactly** (the eigenvector, not a sample near it) — after which
  the detection is `300/300`. Related discipline, from the same run: the counts a check prints must
  be *mutually consistent* — a report of "60 starts at the maximum" next to "0 of the expected
  shape" is a defect in the check, and it is what exposed a functional/gradient sign mismatch that
  would otherwise have certified the wrong locus.
- **`linarith` cannot cancel a positive factor either.** `c * rho <= 0` with `c > 0` does not give
  `rho <= 0` by `linarith` alone (the cancellation is a multiplication); use
  `le_of_mul_le_mul_left h (by positivity)` — same wall as the "`linarith` cannot multiply by a
  variable" entry above, cost one round in `2026-10-04-masa-rh-skeleton`.
- **Registered declarations must be self-contained: no section variables.** The statement extractor
  reads the *source text* of a declaration, so binders that come from a `variable` command never
  reach the claim's statement, and the claim is registered with a statement that is not the
  declaration's type. Write `{ι : Type*} [Fintype ι]` in each declaration's own binder list, and add
  `[DecidableEq ι]` only where the statement mentions `1` (the matrix `One` instance needs it); a
  helper that does not mention the class then needs `omit [DecidableEq ι] in`, which must come
  *before* the docstring, not after it. Two more toolchain details from the same file: the adjoint
  notation `ᴴ` is `scoped`, so `open scoped Matrix` comes first, and a `trans` step's sub-proofs go
  in the order (target = left, right = target), not the reverse. Cost four compile rounds in run
  `2026-10-07-masa-ecv`; the false verdict of the old habit is a claim whose registered statement
  silently lacks the ambient binders of its declaration.
- **A teeth family must actually violate its hypothesis.** Two copies of one idempotent are not a
  non-orthogonal pair in any way the map can feel: `p_1 = p_2 = E_11` makes the map `2·(projection)`,
  which is still bimodular, so the "teeth" residual is exactly zero. Check each teeth family by
  reading its residual before shipping it — here `p_1 = E_11`, `p_2 = E_11 + E_12` (idempotent, of
  trace one, `p_1 p_2 ≠ 0`) gives `0.86`. Third application of the teeth discipline in this project
  and the first where the teeth themselves were the defect: run `2026-10-07-masa-ecv`.- **An ambient space that only *looks* compact.** In a drop/genericity proof one reaches for
  `isCompact_univ` + `IsCompact.of_isClosed_subset`; that is wrong the moment the ambient space is
  `ι → ℝ × ℝ` (a function space over a non-compact codomain — `ℝ` is not compact). Compactness has
  to come from the *admissible set*: here `isCompact_pi_infinite` with the disk
  `Icc(-1,1) × Icc(-1,1)` per site, so the product of disks is compact by Tychonoff on a finite
  index set and the closed admissible subset inherits it. The false verdict of the habit is a
  "minimum on a compact set" for a set that is not compact — the minimum may not exist at all.
  Cost one compile-failing draft and a rewritten compactness paragraph in run `2026-10-08-masa-rh-graph`.
- **Derive the margins from strictness; never assume them on top of it.** When an anchored question
  asks for a strictly positive per-site margin *and* a unique strict maximiser, the two are not
  independent: the single-flip identities (`V(S+{i}) - V(S) = A_i(S) - b_i` and the erase form) turn
  strictness into the positivity of every margin. Carrying the margins as a separate hypothesis
  silently narrows the claim to a smaller coefficient class than the question's, while still passing
  every channel — the defect is invisible to the battery because the claim is *true*, just weaker.
  Two lines of Mathlib (`Finset.sum_insert` + `Finset.mem_erase`) materialise the identities; do it
  before registering, and let the teeth show what a vanishing margin costs. Caught in the claim's
  `gaps` in run `2026-10-08-masa-rh-graph`, at the cost of one prototype rebuild.
- **Self-contained registered declarations have a lower bound: user definitions that call each
  other.** The rule "no section variables in a registered declaration" is about the statement text
  the extractor reads. Applying it to *every* declaration in the file breaks on a different wall:
  a definition whose body contains a bare `∑ i, f i` with a user-defined `f` that itself carries
  instance binders reports `typeclass instance problem is stuck  Fintype (?m i)` — the sum's domain
  is a metavariable when the instance is resolved, because the instance arguments of `f` precede its
  explicit arguments. The workable shape: keep the helper definitions and lemmas in one `section`
  with the `variable` line (silencing the unused-variable linter with `omit [...] in` *before* the
  docstring), close the section, and write only the registered claims with their own binders. If the
  claims must stay inside the section, record in the claim text that the ambient binders come from
  the section — otherwise a reader of `claims.jsonl` sees free `ι, κ`. Cost two full attempts in run
  `2026-10-08-masa-rh-graph`; the engine's own channels pass either way, which is why it is a
  *recording* defect rather than a verification one (issue ISSUE-1 of that run, engine layer).
- **The machine was idle because the budget is memory, not cores.** Measured on the reference
  host (20 cores / 14 GiB): one Mathlib-loaded `lake env lean` costs 5.7 s and **6.6 GB peak**;
  four at once cost 17 s of wall clock *and* 2m11 s of CPU (the difference is swap thrash); one
  warm Lean LSP session holds 7.8 GB but answers the first query in 16.6 s and **every later
  query in 0.0 s**. So "run more in parallel" splits in two: Lean work gets *one warm session*
  (and, at milestones, one batch compile at a time — two on a quiet machine), while everything
  that is not Lean (numeric sweeps, ledger, archive, docs, non-Lean sub-agents) runs at
  `cores - 2`. The habit this replaces is the 5.7-s-per-edit compile loop, which is not slow
  because the machine is slow but because it re-imports Mathlib for every question. Policy and
  the measurement commands: `workflow/parallelism.md`; helpers: `scripts/lean_mcp_query.py`
  (headless goal/diagnostics/multi-attempt against the Lean LSP server) and
  `scripts/parallel_lean.sh` (bounded batch compiles). Cost: the first version of this run spent
  ~30 serial compiles where a single warm session answers the same questions in seconds.
