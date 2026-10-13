# Lessons: what this machine's toolchain costs if you do not know it

Every item below cost at least one run a compile cycle or one **false fidelity FAIL**. A run reads
this file before writing Lean (the archive script renders it into the Obsidian vault as
`lessons-and-library-facts.md`). It is the repository's single source of truth for these facts; do not keep a
second copy. These are source-bound library facts and dated incident records, not a second
scheduling authority. Confirm facts against the pinned current toolchain when consumed.
Current admission is `workflow/parallelism.md`; scope/closeout is
`references/autonomous-execution.md`. Old caps, question-count targets, automation recipes,
synthetic `.keep` activity and host-crash workarounds below are historical, inactive instructions.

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
| the Lean channels return **SKIP**, not FAIL, when mathlib is not discovered — and `find_mathlib()` does not look in `~/lean-mathlib4` | a battery run reports every claim `verified` at a *reduced* scope (`finite`), with nothing red; `G7` is the only guard | set `AR_MATHLIB`/`AR_LAKE` explicitly, or invoke the engine through the bundle's `ar-linux`, which now resolves all four and prints each substitution on stderr: `export AR_MATHLIB="$HOME/lean-mathlib4" AR_LAKE="$HOME/.elan/bin/lake"`. **The cause is not merely "a non-interactive shell does not source `~/.bashrc`"** — it is that `~/.bashrc` *returns* at its own head (`case $- in *i*) ... *) return`), so this host's exports at its line 118, and `setup-linux.sh`'s step 5 which writes them below that return, are both unreachable from any shell an agent runs. Re-run `ar verify` and check that `lean_kernel=PASS`, not `SKIP`
| `AR_PYTHON` unset silently disables **every symbolic channel** | the engine takes whichever `python3` is first on `PATH`; here that is `~/.workbuddy/binaries/python/versions/3.13.12/bin/python3`, which has no `sympy`, so `ar` warns once and every identity claim stays `open` — and a run with an `open` claim cannot reach a terminal state, so an end-to-end fixture reads as broken engine code rather than as an unset variable (measured 2026-09-25: `install-check.sh` 13 passed / 4 failed with nothing exported, 20 passed / 1 failed with the four supplied; two of those four failures were this one cause) | export `AR_PYTHON=/usr/bin/python3` (3.14, sympy 1.14.0 and numpy present), or invoke through `ar-linux`, which probes for sympy instead of trusting `PATH` |
| `ar exec --script` resolves the path against the **caller's** cwd, not the run root | `exit=2`, `wrote_output=False`, and then a `FileNotFoundError` from the provenance layer | pass an absolute script path |
| dispatch lines are keyed to the phase the run is **in** when they are recorded, and a phase's gate checks its own key | roles recorded "early" (while still in the previous phase) leave the gate refusing with "the roles the plan asks for in the X phase were neither dispatched nor declared inline", although they were recorded minutes earlier (cost two gate refusals across runs `2026-09-30-masa-maxrelation` and `2026-10-01-masa-critical-tie`) | record each phase's roles **after** `ar phase --to <that phase>`; if the gate already refused, move back with `ar phase --to <that phase>`, re-record, close the gate, and advance again |

## Method

- **Check feasibility without falsifying chronology.** Bounded signature/tool probes may
  precede registration, but freeze the scientific criterion before acceptance evaluation. If a
  main theorem was already obtained in a prototype, disclose that prior knowledge and label
  later auditing as retrospective; never invent an earlier freeze. Pin the exact signature.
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
- **Historical resource interpretation, superseded:** the one-Lean-worker recommendation
  in this entry was corrected by the shared-mmap measurement below. Current admission follows
  `workflow/parallelism.md`; retain these observations as provenance, not scheduling limits.
  **The machine was idle because the budget is memory, not cores.** Measured on the reference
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
  policy built on it left a 20-core host using one core.** The 2026-10-05 policy removes the
  historical fixed MAX=6 below and uses rolling joint admission. Original measurement and
  old settings follow for provenance. Every document of the `parallelism.md`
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

## Runs 33–37 (2026-09-23) — the "last gap" was a framing error, and a family name can hide a refutation

**1. Verify that the named "last gap" is a gap before attacking it.** Two rounds recorded the
"semialgebraic dimension statement" as the shared last obstruction of `(RH)` and `dim L < dim V`. What
the genericity argument actually consumes is the *weakest* consequence of it — the complement of the
tie set is dense — and that follows from an elementary multivariate fact (a nonzero real polynomial has
empty-interior zero set and dense complement), which is kernel in one run. **Write the weakest form of
each obstruction down first; the strongest form may be neither needed nor reachable.**

**2. A family name in the prose can be out of step with the Lean file, for rounds.** Run
2026-10-16's `two_body_vertex_bound` is about the **sum-of-squares** functional
`Fval = Σ h²u + Σ J²uu`; three sentences of the paper called it "the general two-body corner
reduction". For a general `J_ij` it is **false** (an explicit witness gives 4 against 1, with the gap
equal to the cross term of the square). **Check, for every kernel attribution, the family the Lean
statement quantifies over** — a word like "general" is where a refutation hides.

**3. An assembly run's conclusion can be weaker than the paper's wording.** Run
`2026-10-23-masa-tie-unique`'s Z4 gives the inclusion of the exceptional set in the tie union **without**
restricting the pairs to the active labels; the theorem needed the restricted form, which is a three-line
argument on top of Z2 and V3, not a kernel claim. The run recorded the gap as its ISSUE-2, which is what
made the paper's proof honest. **An assembly claim that is *slightly* weaker than the target is the norm;
name the difference in the claim's gaps.**

**4. Path errors produce silent false passes.** Two of them in one round: (a) the weak-tactic probe run
with a **relative** path under `cwd=$AR_MATHLIB` compiled a file that does not exist and reported
"every weak tactic closes every statement" — three FAILs (the fix: absolute paths, and attribute the
compiler's errors by line range); (b) `ar init` was called with a run directory **inside the shared
engine repository** instead of the sibling artifacts tree `$WSW`, which splits a run's state across two
trees. Both are recorded in the ledgers.

**5. A review artifact must freeze the revision it reviewed.** The note was edited three times while the
audit ran (2511 → 2733 lines), so its line numbers describe a revision that no longer exists; the audit
kept them and said which. **Record the sha256 of the reviewed revision in the report.**

## Round 41 (2026-09-23, second wave) — five lessons

**1. A declaration in term mode silently disables the engine's statement-fidelity channel.** Both
`arlib/roundtrip.py` (it splits the target at `:= by`, and reports "target theorem not found" otherwise)
and every `weak_probe.py` derived from the template locate a statement by searching for `:= by`. A
declaration proved as `:= ⟨…⟩` compiles perfectly and passes the kernel channel, while the roundtrip and
the weak-tactic probe report `!! <name> not found`. **Check the form of every registered declaration before
the freeze; the fix (rewrite as `:= by` + `refine`/`exact`) leaves the statement byte-identical.**

**2. A placeholder in a claim template manufactures a false FAIL.** The template value
`roundtrip.informal` was a fixed sentence containing no digits, while `roundtrip_compare` requires every
numeral of `roundtrip.original_nl` to appear in `roundtrip.informal`
(`lost = sorted(_numbers(original) - _numbers(informal))`). Any claim whose statement mentions a site index
(`n1`, `n2`) therefore failed with "back-translation dropped numbers from the original: [2]" while the
kernel had already PASSed. **Record the back-translation with `ar roundtrip` as a real sentence; never
leave the template's placeholder in a claim.**

**3. A tooth whose polarity is wrong can never fire.** In the delivered `cubeproj_check.py` two teeth had
`false` and `refuted` inverted relative to the script's own `all(refuted and not false)`, so
`checks.all_teeth_refuted` could never be true and the artifact reported `pass = false`. The data,
arithmetic and statement texts were all correct — only the two boolean fields were inconsistent. **Either
generate the pair mechanically as `refuted = not false`, or self-check that the conjunction is satisfiable
before the artifact is written.**

**4. A count sentence read by a script is an interface, not prose.** The audit's resolver reads the note's
count with a regular expression over English number words and fails the channel when the parse is `None`;
inserting an explanatory clause between the numbers, or wrapping the line, silently breaks it while the
paper reads better. **Keep sentences that a checker parses in the shape that checker is known to read.**

**5. A packaging rule can silently drop whole files.** `make-supplementary.sh` globbed only `scripts/*.py`
per run, so every channel script kept under `artifacts/scripts/` (the note-audit's two resolvers, and the
`*_recompute.py` of a dozen runs) was missing from the bundle and the repository — while the bundle's own
README claimed the numeric layer "one directory per engine run: the run's numeric script". **A bundle
self-check should assert that every row of the machine-check table has its script inside the bundle.**

## Round 43 (2026-09-23, third wave) — five lessons

**1. `ar exec`'s artifact id *is* the output path, so the runbook's line order can manufacture a false
FAIL.** `ar exec --probe` keeps the artifact id the caller passes and writes
`artifacts/out/<artifact>.json`; following "base exec, then `--probe` with the same id" therefore makes
the probe overwrite the recorded baseline, and `probe_sensitivity` then compares the probe against itself
and reports *"byte-identical under perturbation; suspected hardcoding"* for a script that computes
honestly. **Use `--artifact <NAME>.probe` for the probe run** (ids ending `.probe` / `.rerun_a` /
`.rerun_b` are ephemeral by design). Fixed in the runbook; recorded as ISSUE-3 of
`2026-10-31-masa-two-qubit-coupled`.

**2. The template's `roundtrip.informal` placeholder produces a false FAIL for the second wave in a
row.** `roundtrip_compare` requires every numeral of `roundtrip.original_nl` to appear in
`roundtrip.informal` (`lost = _numbers(original) - _numbers(informal)`); a claim whose prose mentions
`E3` therefore fails on the digit `3` while the kernel had already PASSed. Both runs of this wave hit it
and both recorded it. **Write a genuine back-translation with `ar roundtrip`; the placeholder is a trap.**

**3. A defect fixed once in a delivered script can be reintroduced by copying the script.** The
`weak_probe.py` copied into a run again carried the relative-path defect (compiling a file that is not
there, under a different working directory) and reported "all fourteen weak tactics closed both
statements" — the same false verdict the earlier round had recorded. **A copied checker needs its own
first-run sanity check: if every probe "passes", something is wrong with the probe, not with the
mathematics.**

**4. A hypothesis that *implies* the target but is stronger can be false, and then it is not a gap.**
The literature pass proposed a rank condition (transversality of the 1-jet evaluation map over
`𝒱 × X`) as "the missing lemma", noting that it implies `(RH)`. It is in fact **false**: at `K = 1` a
one-body `V` has a positive-dimensional set of degenerate critical points, so the all-critical-points
statement cannot hold — and a maximiser-only version does not follow from the fixed-manifold
jet-bundle argument, because the maximiser locus depends on `V`. **Before adopting a condition as the
target of a round, check that it is satisfiable — ideally by trying to refute it first.**

**5. When the parameter enters nonlinearly, the transversality route needs a manifold it does not
have.** The mismatch in the cited generic-Morse theorem is not "the manifold" nor "Morse versus strict
maximum": it is that the theorem buys surjectivity from *linearity in the coefficients*, while
`V ↦ Φ_V` is quadratic. That does not make the quadratic case harder in the same way; it makes the
standard route inapplicable, and the paper's own variational route (the open condition `eq:drop` at one
maximiser) the one that is actually being pursued. **Say which mechanism is being used, not just which
theorem is missing.**

## Round 45 (2026-09-23, fourth wave) — three lessons

**1. A folded signature lets the anchor check pass on a fragment.** The engine's `extract_statement`
truncates a declaration at its first continuation line, so a signature split over two lines is read only
in part — and the anchor check can then "pass" while verifying a fragment of the statement. **One-line
signatures are an interface, not a style.** Filed at layer `engine` by
`2026-11-03-masa-density-pullback` (its ISSUE-5); both runs of the wave were rewritten to single lines.

**2. An "in both directions" claim has an exhaustive leg that needs the uniqueness hypothesis.** For the
graph family the forward leg (a cube maximiser lifts to a projective maximiser) holds unconditionally,
while the reverse *exhaustiveness* holds only under strict uniqueness of the vertex maximiser — otherwise
a tie face lifts to projective maximisers that are not sign-orbits of vertices. The run put that
hypothesis **inside the claim**, not in a comment. **State the hypothesis of the leg that needs it where
the leg is stated.**

**3. A tooth can be structurally unable to fire under the probe branch.** One run's `AR_PROBE=1` branch
swapped a tilted grid vector for another, dropping the off-axis point, which made
`shell_has_off_axis_points` impossible to satisfy under the probe — the check looked like a failure of the
script rather than of the probe design. **Self-check the probe branch: every check that must hold in the
baseline must still be able to hold under `AR_PROBE=1`.**

## Round 59/60 (2026-09-24, ninth wave) — one lesson, and it is about process, not mathematics

**Two firings of the same automation can start in the same minute, and `ar init` is destructive on an
existing run directory: a second session's `ar init --run <dir>` resets an in-flight run to SCOPE.**
`state.Run.create` (`ARL/scripts/arlib/state.py:114`) builds the layout with
`mkdir(parents=True, exist_ok=True)` and then writes `run.json` with `phase: "SCOPE"`, `iteration: 0`,
`terminal: null` — there is no guard on an existing directory, and `ledger.py open` is an append that a
second session can repeat for the same id. So nothing in the engine keeps two concurrent firings apart;
the only protection is that each firing *looks before it writes*.

The ninth wave hit this twice. On R59 (`2026-11-16-masa-assembly-regime-thin`) two sessions drove the same
run directory concurrently and each overwrote the other's `mkclaims.py` and numeric script (that run's
ISSUE-2, severity high). On the next firing, the other session had already opened R60
(`2026-11-17-masa-rh-n3-search`, `open` + `ar init` at 04:11:11, `review/SCOPE.md` 04:11:36,
`review/LITERATURE.md` 04:12:29, phase HYPOTHESIS at 04:12:35) and was writing it, so the later firing
**yielded**: it wrote nothing into that directory, took no lock it did not hold, and reported instead.

**The rule, which the launch recipe should carry:** before a run, `grep <id> runs/registry.jsonl`, read the
run dir's `run.json` phase and the age of the last beat in `progress.log`, and take an exclusive lock on
the run id (`flock -n /tmp/masa-run-<id>.lock -c '<launch recipe>'`, the same device the Lean compiles
already use) — then, if the id is already recorded, or the last beat is younger than ~30 minutes, or the
lock is taken, **move to the next unclaimed run, or yield and report**. Never call `ar init` on a directory
that exists. Never let two firings reach the landing cascade at once: the note has exactly one writer, and
a double cascade means two note rows, two version bumps and a bundle whose counts describe neither.

## Round 63+ (2026-09-24, tenth wave) — five lessons, and they are about the orchestration shape

**Orchestration shape is chosen by the task's decomposability, not by how many hands are available.**
Same project, same afternoon, same questions: one lead with four parallel delegates (12:28–13:35) landed
**no** run and the IDE host crashed **six** times (`Crash-Log/crash-report-main-*.json`,
`childProcess.name=extensionHost-N`, `exitCode=132`/SIGILL, every 5–16 minutes); three independent agents
each driving a serial queue of pre-frozen questions (13:48–14:14) landed **six** runs (5 SOLVED /
1 PARTIAL, 26 claims) with **zero** crashes. A crash is not a lost step: it destroys the in-flight turn,
and a delegate whose turn died goes silent — its session survives and it does not resume itself.
Containment: commands ≤60 s, no critical path behind a long-lived connection, one file landed per
≤20 minutes per agent, and position reconstructed from disk (`ar status --run`, `ls review/`,
`tail progress.log`, the launch table) rather than from messages.

**Size a package in runs, not in hours.** `--budget-min` is a ceiling, not an estimate. Frozen
verification questions cost **3–16 minutes** each here (median ≈ 9), so "ten hours per agent" bought three
runs and both queues stopped a third of the way in. The real bottleneck is the **frozen-question
inventory**: freeze 30–50 of them before the campaign starts.

**A route table without a stop condition is read as a checklist.** The brief must say, in words, "run N
questions or exhaust the budget, whichever comes first; when one run closes, launch the next; do not stop
to report, and do not wait for me". Both queues in this round stopped early because their brief described a
journey rather than a quota.

**A delegate spawned from a read-only agent type fails at its first action and reports nothing.** The
`code-explorer` type carries no shell and no write tool; four writers were lost for thirty minutes before
the type was replaced with a purpose-built `run-writer`. Spawn delegates only from a type with shell and
file-write access, and verify progress by reading the run directory — never by waiting for a message.

**Never `ar init` a directory that exists, and never write outside the single-writer lock.**
`tooling/launch-run.sh <slug>` plus `tooling/run-lock.sh <slug>` are the reference implementation: the
launcher refuses (rc=3) on an existing directory and holds the lock across `ledger.py open` and
`ar init`. In this round that lock is what let six runs land from three agents with no writer collision —
including a run that had to be re-launched as `-b` after its parked predecessor burned its wall clock
(`EXHAUSTED`, no deliverable, recorded as such rather than silently reused).

## The 8-hour window (2026-09-24, eleventh wave) — the host crash is survivable, not avoidable

Eight hours, one campaign, **98 runs landed**, the note grown by 98 machine-verified rows (115 → 128
pages), the ledger going 76 → 174 runs with all records complete at close. Four SIGILL crashes inside the
window; **zero work lost**. The lessons are about what the crash ledger actually shows, which is not what
the previous wave assumed.

**The crash ledger does not support a process-count theory, and this file's own earlier reading was
too strong.** `tooling/crash-ledger.py` records, per crash, the number of live utility processes at the
moment. Ranked: `exitCode=132` (SIGILL) events occurred at live counts **2, 13, 14, 16, 17, 19, 22, 25** —
including at 2. Inside this window the four crashes (15:51, 16:07, 19:13, 20:04 local) sat at 25, 13, 16,
19. What the data *does* show is **bursting**: seven 132-crashes in 110 minutes (03:46–05:35 UTC), then a
five-hour quiet stretch, then two more, then **3.5 hours with none** while two lanes ran flat out. So:
do not buy throughput with a causal theory of the crash — buy it with disk state. The honest causal
statement is "bursty and unexplained"; the honest engineering statement is the next lesson.

**Crash immunity is three layers, and only the first two are outside the agent.** (1) `setsid nohup sh
tooling/watchdog.sh &` — a detached heartbeat that keeps writing when the extension host dies (it is not
in that process tree), one line every 300 s plus an alert when `claimed>0 & 25 min no writes`. (2) A
scheduled tick (IDE automation, `FREQ=HOURLY;INTERVAL=1` with `validUntil`) that re-derives its
recommendation from disk and re-spawns only when the claimed markers say nothing is in flight — **one
working directory per schedule entry**, or the trigger fires once per registered directory and you get a
sixth writer (the ninth wave's accident). (3) A **stateless orchestrator** whose every command is ≤60 s:
a crash then costs one poll, not the window. Across four crashes this window lost zero runs, and the
difference from the tenth wave is entirely this and the fleet size.

**Never put the schedule inside one long command.** The window's first stoppage had a single cause: the
orchestrator drove it with `sleep 880` inside one tool call, so the whole 8-hour schedule lived in one
crash-exposed turn. The engine was fine — five runs were advancing at that moment. Long command = one
crash destroys the command; short command = one crash costs one step.

**`ledger.py check` FAILs while an open run has no outputs yet — that is the normal in-flight state, not
a problem.** The window's own monitoring first reported it as a fault and nearly triggered a false alarm.
Read "in flight" from `tooling/queue/CLAIMED/`, which is authoritative, and treat the check's exit status
as advisory only.

**`ar status --run` dies on a non-JSON line in `progress.log`.** A lane appending human-readable step
lines to `progress.log` makes the engine's own status command raise. Per-step prose belongs in
`progress-lane.log`; the JSON file stays machine-only. Also `touch $RUN/review/.keep` after each step so
the staleness detector sees activity.

**`ar verify` exits 0 even when the battery reports failures.** Read the battery's `verified=N failed=M`
line, never the exit code — this file said so before, and the window re-confirmed it at cost: a run
reported green by exit status while its battery had failed.

**A stale `OPEN` marker is worse than an empty queue.** Slugs already in `DONE/` that still sit in
`OPEN/` make a lane claim them, then `launch-run.sh` refuses (the run directory exists) and the lane
stalls instead of taking the next question. Three such markers had to be cleared by hand before the last
two lanes were spawned. **Reconcile `OPEN` against `DONE` before every spawn wave.**

**The cascade's self-check is a single invariant: `rows == DONE`.** Every machine-verified row in the
note corresponds to exactly one landed run. It held at 98/98 for the whole window, was checked after
every insertion, and caught two mistakes immediately (a row inserted without its run, and a run landed
without its row). Cheaper and stronger than any audit for this class of error.

**Two LaTeX costs that arrive only when the table grows.** Past ~70 rows the machine-verification table
spills off the page: it must be a `longtable`, not a `longtable`-less `table`/`tabular`. And an
identifier written in backticks with an underscore (`eTerm_mono`) inside text mode produces a
`Missing $ inserted` cascade — 100+ errors from one phrase; wrap it in `\texttt{}` and escape the
underscores. Compile **twice** and require `!` count 0 *and* `undefined` count 0: a single compile's
"undefined references" are the previous aux file, not a defect.

**Any number in the prose must be regenerated from the ledger, never carried by hand.** The note's
count sentence ("one hundred fifty-four runs, five hundred thirty-one registered claims…") drifted for
six hours with no attributable event, and by close it was wrong in all four numbers. It is now produced
by a script that reads `runs/registry.jsonl` and the per-run `claims.jsonl` and writes the English words
itself. A hand-maintained count is a claim with no evidence behind it.

**Cascade packaging has three traps, all of which fired.** (1) Rebuilding `supplementary/` must not
begin with `rm -rf` of the old tree: the host's delete guard stops at 500 files per batch, so `mv` the
old tree aside and rebuild. (2) `cp -a supplementary/. verification-repo/` **overwrites the repository's
`README.md`** with the bundle's copy — restore the header, re-pin the sha256, bump `CITATION.cff`, then
confirm `git status -sb` reads `## main...origin/main` with no ahead/behind. (3) The bundle's sha is the
paper's pin, so it must be taken *after* the last note edit, not before.

**A lane can burn a run by declaring the wrong anchor scope, and the anchor is hash-frozen.** One run
closed `PARTIAL` with 3/3 claims verified because its lane wrote `ar anchor --scope kernel` on a
finite-census question — a census can only ever reach `symbolic`, so the criterion was unreachable from
declaration. The claims were fine; the *declaration* was not, and the engine rightly refused to repair
it after the fact. Freeze the scope at the same moment as the question, and pick the scope the channels
can actually reach.


## What the loop was missing: the question "is it worth being true?"

Recorded 2026-09-25 by an orchestrator session, on the direct instruction of the project's author, after
`scripts/check_docs.py` failed on the contract itself: *`WORKFLOW.md` is 839 lines, over its 820-line
budget: move rationale into `references/` or `workflow/` rather than extending the contract.* The
overrun was entirely process. Searching those 839 lines for a criterion on the **result** returned five
hits, all of them the phrase "the core non-trivial proof or computation" -- a pointer to *which part of
the work is hard*, never a question about whether the answer was worth having. `workflow/` held zero
occurrences of *non-trivial*, *novel*, *significant*, *depth* or *referee*.

**What the omission cost, measured.** One campaign ended at 377 run directories, 1447 registered
claims and 341 machine-checked rows -- with its headline theorem still conditional on a single unproved
hypothesis and the class in its central *negative* claim never defined. Every row was `verified`. The
engine could not distinguish 341 results from 341 verifications of eleven results, because the only
question it asked was whether each claim held.

**Why it is structural.** The battery's gradient points at the cheap thing: a declared `sympy` identity
is easy to make true, a general theorem is expensive, and `SOLVED` counts claims. Left alone the loop
maximises verifications per unit budget -- a textbook Goodhart failure in which *verified* became the
target. The queue compounded it: an empty `CLAIMED/` reads as failure, so a fast lane stays busy by
freezing cheap questions, every one of them individually honest.

**Landed, in three places.**

| where | what |
|---|---|
| `WORKFLOW.md`, **The substance test** (read first) | four sentences -- `S1` non-triviality, `S2` depth, `S3` completeness, `S4` consequence -- recorded in `anchor.json` at `SCOPE`, hashed with the freeze, printed beside the result; the `SOLVED` row of the terminal table now requires them; four substance rows added to the laziness audit |
| `workflow/campaigns.md` §10 | the campaign-level half: aim at a *named sentence of the target*; "it closes a residue of an earlier table" is a reason to stop, not to freeze |
| this entry | the record, and the provenance of the contract text compressed to make room inside the 820-line budget |

**The enforcement is engine work and is deliberately not patched here.** `arlib/state.py`
`decide_terminal` and the `G7` discharge would have to require the four sentences; that goes to the
issue ledger with `--layer engine`, per the layer boundary in `WORKFLOW.md`.

**Provenance of the text removed from the contract.** Each paragraph below was compressed to one line in
`WORKFLOW.md` because it is an incident rather than contract; the detail lives here.

- *The `PARTIAL` divergence.* `Run.decide_terminal` returns `None` while *any* claim is `open`, so the
  "some verified and some open" half of the `PARTIAL` row is unreachable from the CLI; a run with an
  unrepairable open claim stays in flight until the wall clock forces `EXHAUSTED`. A run that reaches
  that state says which of the two it is in and files it (`--layer engine`) -- do not let a positive
  result be rendered as a negative one. Demonstrated by run `2027-10-11-masa-exception-orbit` (ISSUE-1).
- *The weak-tactic probe.* `roundtrip.too_weak_probe` replicates the **last** declaration in the file,
  so every other registered statement gets no probe and its "no weak tactic closes it" is unbacked.
  Build one replica per weak tactic per registered name locally, and attribute compiler errors to
  replicas by line range rather than by searching the message for the declaration name -- run 20's first
  probe reported every tactic as having closed every statement.
- *The unbounded script.* Two scripts of a closed run held 2 cores and 6.3 GB for another hour and the
  kernel's `earlyoom` killed one of them with the host at 8.46 % memory free.
- *The first literature sweep.* `ar gate --ok true` refuses (exit 2) without a recorded pass for the
  phase, because the initial LITERATURE sweep was broad and did not yet know the concrete sub-questions
  the proof would raise.
