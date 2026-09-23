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
- **The freeze hashes the channel spec, so freeze last.** `ar dispatch --freeze` hashes
  `CRITERIA_FIELDS` (`scripts/arlib/dispatch.py`), which includes `script`, `artifact`,
  `counterexample_search`, `columns`, `params`, `sympy` and `limits` alongside `kind`, `statement`
  and `latex`. A run that registers its claims with Lean blocks only, freezes, and *then* writes a
  numeric or counterexample channel cannot wire it per claim: adding the field moves the hashed
  criteria, which is the one move the freeze exists to catch. Decide the whole channel spec at
  `HYPOTHESIS`, or record the numeric evidence at run level with `ar exec --artifact ID` and say in
  the review and the deliverable that it is run-level. Cost run `2026-10-09-masa-ce-unique` its
  per-claim numeric channel; the criterion's wording ("a numeric channel") then had to be reported
  as a wording gap rather than quietly reinterpreted.
- **Attribute compiler errors to generated replicas by line range, not by searching the message for
  the declaration name.** A local weak-tactic probe that decides "did replica `foo__w3` compile" by
  testing `"foo__w3" not in compiler_output` reports *every* tactic as having closed *every*
  statement, because Lean's messages quote line numbers and goal states, not declaration names. That
  is the exact inverse of the truth and it would have produced the verdict "all four claims are
  trivially provable". Record each replica's line span when the file is generated and attribute
  errors by range; the corrected probe in run `2026-10-09-masa-ce-unique` reports no weak tactic
  closing any statement.
- **Check the *shape* of a Mathlib lemma, not just its existence.** A predicate being present does
  not mean the corollary you need is reachable. Run `2026-10-11-masa-forest` needed "an acyclic graph
  on `k` vertices spans at most `k-1` edges, on every vertex subset". Mathlib carries
  `SimpleGraph.IsAcyclic`, `IsAcyclic.induce`, `IsAcyclic.isTree_connectedComponent` and
  `IsTree.card_edgeFinset` (each *component* of an acyclic graph is a tree with `#V-1` edges), but
  nothing sums edge counts across connected components, so the induced-subgraph bound is not a
  few-liner and the `IsAcyclic` route is a formalisation dead end even though it is the "right"
  mathematics. The fix was to state the hypothesis in an *equivalent* form whose shape matches the
  proof — here the leaf condition (every nonempty vertex set carries a vertex of degree at most one),
  which is exactly what the induction consumes — and to record the equivalence with `IsAcyclic` as a
  gap. Cost: the largest single block of that run's Lean time. The check to run before writing any
  Lean is: does Mathlib have the *conclusion*, or only the *predicate*?
- **`ar add-claim --json <path>` resolves `<path>` against the shell's working directory, not against
  `--run`.** Passing `claim-json/F1.json` from anywhere but the run root fails with `FileNotFoundError`
  while `--run` is correct and everything else about the command looks right. The failure is silent
  in the worst way: the registrations fail, the *next* command (`ar dispatch --freeze`) succeeds on an
  **empty** claim set, and `ar dispatch --check` later reports every claim as "added after the freeze"
  — i.e. the run carries a criterion that does not mention any of its claims, and no gate in the chain
  notices. Recovery is to re-register with absolute paths and re-freeze *before* `ar verify`. Always
  pass absolute paths to `--json`, and always run `ar dispatch --check` immediately after the freeze.
  Found in run `2026-10-11-masa-forest`; the same ordering trap as the channel-spec lesson above.
- **`if_pos`/`if_neg` are deprecated in this Mathlib; use `ite_eq_left`/`ite_eq_right`.** A file that
  splits `if` conditions by hand (which the edge-count and vertex-functional manipulations do a lot)
  collects one deprecation warning per use — twenty of them in run `2026-10-11-masa-forest`'s first
  draft — and the run's standard is zero warnings. Also place `omit` per declaration by inspecting
  what that declaration actually uses: `ecount` needs `DecidableEq ι` but not `Fintype ι`, `gfun` the
  reverse, and a lemma with no `ι` at all needs all three omitted, or the unused-section-variable
  linter fires.
- **`ext y` on an equality of `LinearMap`s chains extensionality and binds the wrong variable type.**
  On a goal `P x = P x'` of linear maps, `ext y` does not stop after one step: it applies
  extensionality repeatedly, so `y` ends up with the *codomain's* index type (`Fin 3`) rather than the
  domain type (`Fin 3 → ℝ`), and the failure surfaces far away as "function expected at y but this
  term has type Fin 3" — pointing at the first use of `y i`, not at the `ext`. Use
  `refine LinearMap.ext fun y => ?_` when the goal is an equality of linear maps. Cost run
  `2026-10-12-masa-dim` several compiles; the misleading error is what makes it expensive.
- **A `where`-defined `LinearMap`'s structure literal is not unfolded by `simp only [P]`.** After
  `refine LinearMap.ext fun y => ?_` the goal is `{ toFun := fun y => ... } y = { toFun := ... } y`,
  and neither `simp only [P]` nor `simp only [P, LinearMap.coe_mk, AddHom.coe_mk]` reduces it (the
  `coe_mk` arguments are reported unused in this Mathlib). Use `change` with the beta-reduced form
  instead: `change (∑ i, ...) • x = ...`. The same applies to any structure-literal definition whose
  projection lemmas have been renamed.
- **When `rw` rewrites a subterm that is itself an instance of the same pattern, change the argument
  rather than fighting the rewrite.** Proving `∑ i, x i * (K * x i) = K * ∑ i, x i * x i` by
  `rw [Finset.mul_sum]` also rewrites the occurrence of `K` *inside the left-hand sum*, because `K` is
  itself a product with a sum; the goal then silently becomes something else and the subsequent
  `Finset.sum_congr` fails with a type mismatch that does not mention the rewrite. The fix is not
  `nth_rewrite` or `conv` but a different proof: `Finset.exists_ne_zero_of_sum_ne_zero` on the squared
  length gives a coordinate where the vector is nonzero, and cancelling there is shorter and immune to
  the scope problem. Found in run `2026-10-12-masa-dim`.
- **`mul_le_mul`'s third argument is the nonnegativity of the *left* factor of the product bound, and
  elementary scalar facts an arithmetic prover will not find must be named.** Three separate stumbles
  in run `2026-10-13-masa-composite`, all of the same shape: (i) `nlinarith` does not discover the
  square-of-a-sum splitting `(A+B)^2 <= 2A^2 + 2B^2` from nothing — supplying `sq_nonneg (A - B)`
  makes it immediate; (ii) `mul_le_mul a b c d : a * c <= b * d` requires `c` and `b` nonnegative in
  that order, and the first draft had the two nonnegativity proofs swapped, which fails with an
  "expected `0 ≤ ...`" that names the wrong factor unless you read the signature; (iii) `t_a * t_b <=
  (t_a + t_b)/2` needs `t <= 1`, which is *not* a consequence of `t >= 0` — it comes from the
  unit-length hypothesis and had to be proved explicitly as `tang <= 1`. The habit: when a scalar
  inequality is used more than once, state it as a named `have` with the exact form the prover needs,
  rather than expecting the prover to assemble it from the hypotheses.
- **A numeric-channel check that never fires is not a check, and random sampling is not a way to
  reach a measure-zero family.** The C2 check of run `2026-10-13-masa-composite` was written as a
  sample over random coupling directions, testing the transverse case `c . u = 0` — which random
  pairs essentially never satisfy. The first run reported a sentinel `-1e9` with a count of zero, i.e.
  a green light from a check that examined nothing. This is the *third* occurrence of the same defect
  (runs 17, 21, 24) and the second time it was caught before the run closed, because the rule from run
  22 ("construct the instances the hypothesis needs") is now standing practice. The fix: build the
  transverse pairs explicitly by projecting a random vector perpendicular to the field direction, and
  make `pass` require a positive count. Any check whose family is defined by an equality constraint
  must be *constructed*.
- **A reused numeric script carries the *previous* run's epistemic state in its prose.** Run
  `2026-10-16-masa-reduction` closed the very reduction whose conclusion run `2026-10-14-masa-rh-general`
  had checked only numerically, and it first reused that run's `rh_general_check.py` unchanged — whose
  `boundary` field still said "the reduction is NOT kernelized in this run". That sentence was true of
  the earlier run and false of this one, so the artifact would have *disclaimed* the claim the run
  registers: a green artifact arguing against its own claim set. The fix is a rule, not a patch:
  whenever a numeric script is copied between runs, re-read its `boundary` and `scope` prose against
  the new claim set before recording the artifact. The same script is reused across a whole family of
  runs, so this will recur.
- **`Finset.strongInductionOn` is the induction principle for a "peel until nothing is removable"
  recursion, and the empty case is usually not free.** In run `2026-10-17-masa-cycle` the core of a
  set is reached by repeatedly deleting a site of degree at most one, and the motive is an inequality
  between surpluses. The induction must be on the *cardinality* (`Finset.erase_ssubset` gives
  strictness, `Finset.card_erase_of_mem` with `Nat.cast_sub` moves the cardinality drop to `ℝ`), not
  on a well-founded order on graphs. The trap: the vacuous case `T = ∅` looks like a free escape hatch
  — the core condition `∀ i ∈ T, 1 < degin i T` holds vacuously — but the surplus inequality does not,
  because `surplus ∅ = 1` by the definition. An existential whose witness could be empty must be
  checked against the *other* conjunct before the claim is registered; here the empty witness would
  have asserted a false statement about any graph with several independent cycles.
- **Two identifiers that look standard and do not exist, or point the other way.** `Subset.refl` is
  not a name (the `⊆` on `Finset` has no `.refl` projection) — write the reflexivity as
  `fun x hx => hx`. And `le_of_not_lt` does not exist; from `h : ¬ 1 < a` to `a ≤ 1` the move is
  `not_lt.mp h`. Both cost a compile each in run `2026-10-17-masa-cycle`, and both were caught in the
  first `parallel_lean.sh` pass because the failure report prints the two errors directly.
- **On `Fin n → ℝ` the inner-product instances do not resolve, so `Submodule.orthogonal` and the
  `⟪·,·⟫` notation are unavailable on the coefficient space; reach for the cross product instead.**
  `EuclideanSpace ℝ (Fin 3)` is `WithLp 2 (Fin 3 → ℝ)` in this Mathlib, not `Fin 3 → ℝ`, so
  `InnerProductSpace ℝ (Fin 3 → ℝ)` fails to synthesize and the orthogonal-complement route to a
  dimension statement about a three-dimensional coefficient space does not typecheck at all. The route
  that does is `LinearAlgebra/CrossProduct.lean`: `dot_self_cross` and `dot_cross_self` put the cross
  product in the kernel, `cross_cross_eq_smul_sub_smul` plus `crossProduct_ne_zero_iff_linearIndependent`
  put everything else in the line. Found in run `2026-10-18-masa-union`, where the orthogonal route
  cost two compiles before it was abandoned. The general rule: when a statement is about a concrete
  `Fin n`-indexed space, check which instances are registered before choosing the abstract route —
  the abstract one may not exist on the type you have.
- **The dot product's name is `dotProduct`, unqualified, and `v ⬝ᵥ w = ∑ i, v i * w i` by `rfl`.**
  `Matrix.dotProduct` is not a name (the constant is not in the `Matrix` namespace), and the notation
  `⬝ᵥ` is `dotProduct`. So a lemma bridging the dot product to the coefficient sum is `rfl`, not a
  `simp` with a namespace-qualified name — the first attempt in run `2026-10-18-masa-union` used
  `simp [Matrix.dotProduct]` and got "unknown constant" plus "`simp` made no progress".
- **Compute an artifact's hash in the same command that writes the ledger's `outputs` line.** Run
  `2026-10-17-masa-cycle` and then run `2026-10-18-masa-union` each mistyped a sha256 into
  `ledger.py outputs`; the rendered `OUTPUTS.md` deduplicates by path and is correct, but
  `issues/registry.jsonl` keeps the superseded value with no marker. Two consecutive occurrences make
  this a workflow defect rather than one mistyping: the fix is to pipe `sha256sum` into the same
  invocation, never to retype the digest. The engine-side half (deduplicate the output event by
  `(id, path, artifact)`) is filed at layer `ledger`.
- **A numeric channel's `pass` must assert its own sample count.** Run `2026-10-19-masa-generic`'s
  channel reported `pass: false` because its check D failed, which is the good outcome; but its
  `pass` condition never mentioned `TRIALS`, so a version of the same channel that silently sampled
  nothing would have been indistinguishable from one that sampled 200 instances. This is the general
  form of the defect that has now fired four times (runs 17, 21, 24, 30): a check whose family is
  defined by an equality constraint must be *constructed*, and a check whose family could be empty
  must *say* how many members it had. Add `trials > 0` to every `pass`.
- **One instance generator per model, not one per run.** The same generator defect — allowing a
  single site with a positive coupling count, so that the "repair" `b[k] = (b[k] + 1) % ns` becomes
  the identity and produces a *self-coupling*, on which the reduced functional is quadratic and the
  multilinear/affineness property genuinely fails — has now occurred in runs 17, 21, 24 and 30. Each
  run patched its own copy of the script and the next run copied the script without the patch. Four
  occurrences is evidence about the workflow rather than about any one run: the durable fix is a
  single shared generator for the model, and until it exists, the `ns >= 2` guard must be re-checked
  whenever a channel is copied between runs.
- **Three API facts that cost compiles in run `2026-10-19-masa-generic`.** `Fintype (ι → Fin 3)` is
  not synthesized from `[Fintype ι]` alone — `DecidableEq ι` is required (it comes from `Pi.fintype`).
  The lemma is `Fintype.piFinset_univ`, not `Finset.piFinset_univ`. And `Finset.sum_sub_distrib` does
  not see through a product: `∑ x, a x * (b x - c x)` must first be rewritten by
  `Finset.sum_congr`/`mul_sub`, or the whole thing done by `simp only [mul_sub,
  Finset.sum_sub_distrib, ...]`.
- **A check whose claim is that a set is SMALL must report the size it found, not only an upper bound
  it satisfied.** Run `2026-10-20-masa-thin`'s numeric channel asked that the grid tie count be at
  most two, and on 200 random instances the count is *always zero* — so the check was a statement
  about the empty set and its `pass` was `true`. The claim it was supposed to corroborate is that the
  tie set is *finite*, and "finite" is satisfied by the empty set; the check therefore had to exhibit
  a tie. The fix is a **constructed sweep**: place the parameter exactly at the root `sqrt(C2 - C1)`
  and require the count to be positive and exact (`135` of `135` here), plus a perturbation of the
  root that breaks the tie (`135` of `135`). This is the fifth occurrence of the same family of defect
  (runs 17, 21, 24, 30, 31) and the sharpest form of the rule: **an upper bound is satisfied by the
  empty set, so a check must report a member.**
- **Two API facts that cost compiles in run `2026-10-20-masa-thin`.** `Finset.mem_ne_of_mem_erase` does
  not exist — the lemma giving `a ≠ b` from `a ∈ s.erase b` is `Finset.ne_of_mem_erase`. And
  `Set.Finite.biUnion` takes the indexed family *implicitly*: write `h.biUnion (fun i hi => hfin i hi)`
  rather than `h.biUnion T hfin`, which fails with "`T` has type `σ → Set ℝ` but is expected to have
  type `∀ i ∈ s, Set.Finite ...`".
- **A resource budget measured as *peak RSS* overcharged a shared working set sevenfold, and the
  policy built on it left a 20-core host using one core.** Every document of the `parallelism.md`
  family said "one Mathlib-loaded `lake env lean` costs 6.6 GB, so Lean is memory-bound: N = 1",
  and `parallel_lean.sh` computed `(avail − 2) // 7` — which returns 1 on this machine by
  construction. Re-measured 2026-09-23 on real run files: a single compile moved `MemAvailable` by
  **under 0.1 GB**, because the 6.6 GB is memory-mapped Mathlib oleans that every worker *shares*;
  and the throughput curve is 3.84, 2.07, 1.33, 0.94–1.02, 0.83–0.98 s/file at N = 1, 2, 4, 6, 8 —
  five clean measurements, with **no knee up to 8**. (An earlier reading of the same curve claimed
  N = 6 was the knee and N = 8 degraded to 2.38 s/file; that point was taken while the zram resize
  was churning the same host and is not reproduced, which is why `parallel_lean.sh`'s `MAX=6` is
  documented as a conservative default rather than as an optimum.) The host was never the constraint
  — the *model of the host* was, and it
  had been copied into a script, a workflow file, a skill pointer and every run's EXECUTE.md, so
  each new run re-derived the same idle machine. The rule: **budget a resource by a machine-level
  delta (`MemAvailable`, PSI, cgroup peak), never by per-process RSS, when the processes share
  mmapped inputs** — "we measured it" is worth nothing if the wrong quantity was measured, and a
  measurement that is copied onward must be re-derived at least once. Second-order trap in the
  same measurement: the first batch after the oleans leave page cache costs **5–30 s/file**
  (32.5 s cold vs 4.5 s warm), which reads like a concurrency penalty and is a cache refill — do
  not "fix" it by lowering N. Applied here: `N_lean = min(6, max(1, avail_GB − 3))`, and zram was
  raised from 50% to 75% of RAM (`/etc/default/zramswap`) because at 6-way the 7.4 GB device was
  80% full and the next spill would have gone to disk swap (the pages compress ~4.3x: 5.9 GB
  logical → 1.4 GB).
- **Before blaming the CPU for being "cool", check whether anything is being asked of it.** The
  2026-09-23 review that produced the lesson above started from "the machine is always cool":
  the answer was that the scheduling stack was already at maximum aggressiveness
  (PPD/`platform_profile` = performance, `energy_performance_preference` = performance on all 20
  policies, turbo on, ASUS `throttle_thermal_policy=1`, PL1/PL2 indices at 5) — a 12 s 20-thread
  load test ramped to 4.0–4.1 GHz on P-cores and 72 → 93 °C in six seconds. `uptime`, `vmstat`
  and `/proc/pressure/cpu` said the same thing from the other side: load 1.2 of 20, 84–95 %
  idle, CPU PSI 0.00. A "cool machine" complaint is a workload observation until `idle` and the
  governor state say otherwise.
- **A representation that cannot express the object's ZERO makes every vanishing claim untestable.**
  Run `2026-10-21-masa-poly`'s numeric channel represented a polynomial as a dictionary from monomials
  to coefficients and *kept* the entries whose coefficient had cancelled, so the zero polynomial was
  reported as non-zero and the check "with equal assignments the polynomial is zero" could not fire.
  The fix is to drop the cancelled monomials before returning, and the tooth that caught it is the
  algebraic counterpart of the rule landed after run 31: **an upper bound is satisfied by the empty
  set, and a container that keeps its trivial elements makes the zero element unrepresentable.** This
  is the fifth occurrence of the check-vacuity family (runs 17, 21, 24, 30, 31, 32).
- **`∑ i, f i - g` does not extend the binder past the minus.** In `tiePoly` (run
  `2026-10-21-masa-poly`) the field part was written `∑ i, (X ..)^2 - (X ..)^2` and the second term
  fell *outside* the sum, giving "unknown identifier `i`" at the second occurrence. The sum's body must
  be parenthesized: `∑ i, ((X ..)^2 - (X ..)^2)`.
- **`omit [Foo] in` goes BEFORE the docstring, not between the docstring and the declaration.** Written
  the other way it fails with "unexpected token 'omit'; expected 'lemma'", because the docstring must
  immediately precede the declaration it documents. Also: an unused-section-variable warning on a
  typeclass argument is a warning, and the kernel channel requires zero warnings, so it must be fixed
  rather than tolerated.
- **`obtain ⟨i, hi⟩ : ∃ i, P i` does not name the witness.** The type ascription attaches to the
  pattern and the bound variable is not introduced under that name (the following lines then report
  "unknown identifier `i`"). Write `have hex : ∃ i : ι, P i := ...` and `obtain ⟨i, hi⟩ := hex`.
- **`rw [MvPolynomial.eval_zero]` does not match through the implicit argument of `eval`** — it looks
  for `MvPolynomial.eval 0` and the occurrence is `(MvPolynomial.eval f) 0`. `simp only
  [MvPolynomial.eval_zero]` handles it. And a sum of zeros is `Finset.sum_eq_zero (fun k _ => by simp)`
  rather than `by simp`, which reports "`simp` made no progress" when nothing in the goal is a `simp`
  lemma's shape.
