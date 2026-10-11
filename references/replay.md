# Replay — scoring an exploration policy on recorded history

This offline replay evaluates recorded unit histories. It does not launch current work,
prove live throughput, or set campaign stopping/resource policy; those belong in
references/autonomous-execution.md and workflow/parallelism.md. Historical replay winners
are source/range-bound observations, not portable scheduling defaults.

The port of Dream-RSI's replay-simulator loop into this engine. The engine decides
how it explores — which outstanding obligations to execute next, how many at once,
when to stop — and until this landed, a change to that decision could only be
adopted on judgement. Now it can be **scored on the runs the engine has already
recorded**, before it is adopted, at zero execution cost.

Source: `Dream-RSI: Recursive Self-Improvement through Evolving Worlds` (Zheng et
al., arXiv:2609.14858, 14 Sep 2026; code `github.com/zhengkid/Dream-RSI`). The
mechanism is ported; the paper's empirical claims are **not** reproduced, and no
number here is comparable to theirs — see "What this does not establish".

## 1. The mapping

| Dream-RSI | here |
|---|---|
| discovery tree | a run's decision tree, rebuilt from three logs already recorded |
| root = initial workspace | `r0`, from `run.json` |
| a non-root node = one attempt + its recorded outcome | `dispatch.jsonl` rows (decisions), `artifacts/provenance.jsonl` rows (attempts), `claims.jsonl` rows (verdicts) |
| recorded node score `s_ν` | a claim's **number of channels with status PASS**, over eleven named channels |
| policy: observe tree, select a batch from `{root} ∪ leaves`, ≤ `W`, decide stop | the work-allocation decision, as a function over the *revealed* frontier |
| replay: return the **recorded** children, no regeneration | `arlib.replay.evaluate` |
| **selecting the root opens *one* branch** (earliest-created unrevealed child) | `evaluate(root_open="one")`, the default — §4a |
| `V_im = max s_ν − β₁N + β₂·N/max{1,k̄}` | implemented as stated; see §4 for the coefficient |
| the objective its code actually ranks by: `pareto.reward = pareto.auc − λ·parallel_penalty` | `arlib.replay.paper_reward`, printed beside `V` — §4b |
| one `beta` scalar: fixed per episode, swept offline, baked in across cycles | `arlib.replay.beta_schedule` / `default_beta` — §4c |
| mandatory `plan_grid(context) -> GridPlan(branch_count, refine_count, reason)` | `arlib.replay.plan_grid`, with the replay out-of-support rule — §4d |
| success = `error is None and fail_class == "ok"`; four failure classes; a later success reopens | `arlib.replay.classify_branch` / `update_closed` — §4e |
| batch = exploitation + exploration + **at most one** recovery, ≤ `W`, never parent+child | `arlib.replay.portfolio_batch` — §4e |
| selection with the incumbent always in the candidate set | `arlib.replay.compare` |
| policy rewrite by an LLM | a **proposal** path, gated by no-worse-on-pool **and** a ratification record |
| rounds / batch size `k` | **not recorded** — derived; see §6 |

## 2. The tree (`arlib/tree.py`)

`reconstruct(run_dir)` reads the three logs and returns nodes carrying
`id, parent, kind, ref, phase, ts, passed, failed, skipped, declared, score` (plus
`unscored`, K3, and `frac` as a reader's context). Node ids are a function of the
logs alone and are **collision-free by construction**: every key carries its row
ordinal — `r0` for the root, `d<NNNN>`/`x<NNNN>` for the Nth row of the dispatch and
provenance logs, and `c<NNNN>:<claim id>` for a claim. The claim branch needs the
ordinal because a claim's own `id` is **not unique within a run**: two corpus runs
repeat claim ids (`ar-run-masa-independent-lean-audit` and
`ar-run-masa-pair-locus-finer-axis-grid`, each 6 claim rows over 4 distinct ids), so a
key of the form `c:<id>` would **drop rows while the node count still agreed**. The
number of rows the ordinal disambiguated is printed per run as
`claim_key_collisions_resolved`, with the colliding ids as a member set.

The parent rule is declared, printed and bounded — a reconstruction whose rule lives
only in the implementation cannot be checked by a reader:

> chain by `ts`; a `claim` node's parent is the last `exec` node whose `artifact`
> matches; an `exec` node's parent is the last `dispatch` node preceding it; a
> `dispatch` node's parent is the previous `dispatch` node or the root. Ties in `ts`
> are broken by file order (`dispatch` < `exec` < `claim`) and **counted**. A node
> for which the rule yields no candidate takes the root and is counted as having no
> deterministic parent.

Claims carry no `ts` of their own, so a claim's ordering key is the `ts` of the last
`exec` row whose `artifact` matches (or the last exec row, for a claim citing none).
That ordering is **derived**, and it is stated as derived.

`record_tree(run_dir)` is the *recorded* tree: `tree.jsonl`, written as the run runs —
`ar init` writes the root, and `ar exec`, `ar dispatch --record` and `ar add-claim`
each append the nodes their step produced. It is append-only and idempotent.

**Its agreement with the reconstruction is tautological, and carries nothing.** The
recording path serialises what `reconstruct` returns, so the recorded and the
reconstructed node-id member sets agree *by construction* — a check between them
cannot fail and is therefore not evidence. That is exactly the defect K2 names, and it
is stated here rather than presented as agreement. The only *independent* construction
is the row-count route in `scripts/tests/test_replay.py`, which builds the key set
straight from the raw logs without calling `tree.py`.

## 3. The score (`K3`)

A claim's score is its **number of channels with status PASS**, over the eleven
named channels. It is **not** the fraction `passed/declared`, and nothing in this
package orders nodes by that fraction. The reason is measured, not stylistic:

> `passed/declared` makes `1/1` outrank `4/5`. A loop that improves against the
> fraction is therefore rewarded for **declaring less**.

`declared` counts `PASS` and `FAIL` together. `SKIP` is never a pass: a skipped
channel contributes nothing to the score and is carried in the `skipped` field, so a
claim can be seen to have *declared* little rather than to have *passed* little.
The tooth is `scripts/tests/test_replay.py::tooth_thin_declaration`, which fires on
the fraction and is quiet on the count.

**An unscored claim is not a zero, and the pool rule is one predicate.** A claim with
`declared == 0` declared no channel at all; it was never *scored*, which is a different
thing from a claim that declared five and passed none. Each node therefore carries its
own `unscored` field, and:

- `best` is a max over **scored claims only** — an `unscored` claim is excluded and is
  never counted as a quality a policy achieved;
- if a policy's walk reaches an unscored node, the comparison names it in words
  (`unscored_hits`), rather than reporting it as a zero the policy "chose";
- **a run with no scored claim at all has `best = max ∅` — undefined — and is excluded
  from the pool**, named as a member set and counted, and the tool prints once (with the
  pool-bias line) that a policy is evaluated over the runs that have a scored claim.

The rule is **one predicate**, not two: *"no scored claim"* is true both of a run whose
every claim is unscored (5 corpus runs carry an unscored claim; 3 are all-unscored —
`math-klocal-per-term-charge`, `pair-locus-finer-axis-grid`,
`region-certificate-reimplementation-exact`) and of a run with **no claim at all** (7
corpus runs — the 6 empty-tree runs K1 names, plus `monotonicity-not-claimed`). Both are
dropped the same way. A claim-less run was never scored either, so giving it
`best = 0` while giving an all-unscored run `best = None` would be the very
"unscored-as-zero" defect K3 forbids, in a second costume — and if such a run carried
*attempt* nodes it would enter a comparison with a bogus quality of zero **and** a real
cost term (`N`), so a fan-out policy could be *rewarded* for it. **Measured: 10 runs
have no scored claim, so the pool is 372 of 382.** The teeth are `tooth_unscored_best`
(K3'), `tooth_all_unscored_pool` (K3'', which exercises both faces of the one
predicate), each with its weakened sibling.

## 4. The objective, and its coefficient (`K4`)

    V = best - b1*N + b2*N / max(1, kbar)

`best` is the best **scored claim** revealed (an unscored claim does not count — §3),
`N` the number of recorded `exec` nodes (attempts) revealed, `kbar` the mean attempts
per round.

**The coefficient of `N` is `b2/max(1,kbar) - b1`.** Writing `k = max(1, kbar)`:
`V = best + N·(b2/k − b1)`, so the objective prefers *more* attempts, at equal
`best` and equal `kbar`, exactly when `b2 > b1·k`.

**A defect in the criterion as frozen.** `Q.md` K4 names the coefficient
`b2 − b1/kbar`. That does not follow from the objective it states: the two agree
only at `k = 1`, and **disagree in sign** for every `k > 1`. At `b1 = 1, b2 = 2,
kbar = 4` the named form gives `2 − 1/4 = +7/4` ("more attempts is always better")
while the objective's own `N`-coefficient is `2/4 − 1 = −1/2` ("fewer is better").
Its zero is the **reciprocal** of the objective's: the named form flips at
`kbar = b1/b2`, the objective at `kbar = b2/b1`. Both are printed by
`ar replay sweep`, the true one is the one used, and the false verdict the named
form would produce is *"the sweep's optimum is a declaration of the objective's
bias"* — a sweep read off the named coefficient reports fan-out as optimal while the
objective it implements prefers stopping. The tooth is
`test_replay.py::tooth_crossover`, which requires the coefficient to agree in sign
with `V(N+1) − V(N)` computed from the objective itself.

A **crossover on real data** exists: over the 382 recorded trees, ranking the
reference policies by mean `V` reverses as `b2` grows (`ar replay predicts` prints
the first reversal and the `b2` at which it happens). Its sign is a parameter, so
this is a property of the objective, not a finding about exploration.

## 4a. Opening a branch is a decision: the root transition (`K12`)

The paper's replay transition is *not* "reveal the selected node's children". Section 3
states it in two cases:

> For `v = r`, replay returns the **earliest-created child of `r`** outside the revealed
> subtree, **opening one previously unrevealed branch**. … In either case
> `Child(v) = ∅` when no recorded continuation remains.

So selecting the root **opens exactly one branch**, while selecting a non-root node
extends its own branch. That is what makes branch count a decision a policy can get
right or wrong — under the earlier behaviour ("all unrevealed root children at once")
the branch count was not a decision at all, it was a side effect.

`evaluate(root_open="one")` is the paper's rule and the default; `"all"` preserves the
earlier behaviour, because results scored under it are on record. Every caller prints
the rule in force (`ar replay compare` prints `root_open=…`), so a change of rule cannot
pass unnoticed, and the calibration in `ar replay selftest` asserts both.

**The round count is calibrated, not the objective, and here is why that mattered.** On
the calibration tree (`r0 → {d1→x1→c:A(3), d2→x2→c:B(5)}`) the two rules give `rounds`
**3** and **4** respectively — hand-computed before either was printed — while `V` comes
out **equal** (7) in both, because `2/rounds < 1` and `max(1,kbar)` clamps. A
calibration that watched only `V` would therefore have been blind to this rule
entirely. The tooth `K12` asserts the first round's revealed set instead
(`['d1','d2']` vs `['d1']`).

**Measured effect of adopting the paper's rule on the corpus** (372 trees, W=4, b1=1,
b2=2): the incumbent `serial` moves 1849/186 → **1859/186**, `fanout` 597/62 →
**1805/186**, `open_one`/`root_then_refine` 91/186 → **55/93**. The **outcome does not
move**: `serial` is the winner under both rules and nothing is adopted, which is the
one thing a rule change was allowed *not* to alter.

## 4b. The objective the paper's code ranks by, beside the one its prose states

Eq. (1) is what the paper's text states. Appendix B.2 — the prompt given to the
policy-development agent — states a **different** function, and that is the one its
implementation ranks with:

> `pareto.reward = pareto.auc - lambda * parallel_penalty`
> `pareto.auc` rewards reaching high per-trace attainment with few **total probes**.
> `parallel_penalty` is the mean of `effective_sequential_rounds / total_probes` over the
> sweep. For a batch of size `k` with `W = question.max_parallelism` workers, it costs
> one decision round and **`ceil(k/W)`** effective sequential rounds. A serial policy has
> penalty near 1; useful full batches approach `1/W`.

`arlib.replay.paper_reward` / `sweep_paper_reward` implement it; `compare_both` prints it
beside Eq. (1), and `ar replay compare` names both argmaxes and says whether they agree.

Three things about this port are stated rather than left to be found:

1. **What is the paper's and what is this module's.** `effective_sequential_rounds` and
   `parallel_penalty` are the paper's, verbatim. The **quadrature and the normalisation**
   in `attainment_curve` / `pareto_auc` are this module's: the paper names `pareto.auc`
   and its intent, not the integral. The normalisation is `area / (final × probes)`, so
   the ideal trajectory (final attainment reached on the first probe) is exactly 1 and
   `Fraction` arithmetic holds throughout. `lambda` is a caller's parameter — the paper
   never fixes it.
2. **The denominator is *cells*, not attempts, and the difference is large here.** A
   *probe* is a revealed **cell** (B.2: "Each revealed cell costs one probe"); the
   ledger's `N` is the revealed **attempts** (`exec` nodes). In the paper's world every
   cell is an attempt; in this engine a `dispatch` node is a decision record and a
   `claim` node is a verdict. Measured with the penalty taken over `N`: mean **4.465**
   (3770 decision rounds against 1747 attempts) and above 1 on **335 of 372** trees —
   outside the paper's stated `[1/W, 1]`. Over cells it is rounds/probes and is at most
   1 **by construction**, since every counted round reveals at least one new cell. Both
   the auc's x-axis and the penalty's denominator use cells, so the two are the same
   quantity rather than two numbers that happen to look alike.
3. **`ceil(k/W)` is inert under the paper's own cap, and is kept anyway.** The feasible
   batch set is `|C| ≤ W`, so `ceil(k/W) = 1` for every legal batch and
   `effective_sequential_rounds` equals the number of nonempty rounds. The `ceil` bites
   only if a batch may exceed `W`. This is asserted in the tests in both directions (it
   is inert under the cap; it is not inert for `k = 8, W = 4`), because a formula that
   looks load-bearing and does nothing is exactly what a reader would misread.

**A hazard, measured, not hypothetical.** `stop` (the null policy) scores **0** — no
probe, no penalty — while any policy that spends probes pays `λ · penalty` out of an
attainment area this module normalises into `[0, 1]`. On the recorded corpus at `λ = 1`:

| policy | mean auc | mean penalty | reward (λ=1) | beats `stop` only for |
|---|---|---|---|---|
| `stop` | 0.0000 | 0.0000 | **0.0000** | — |
| `fanout` | 0.5013 | 0.5592 | −0.0579 | λ < 0.8965 |
| `serial` | 0.3306 | 0.6248 | −0.2943 | λ < 1274159427579930765/2408334288495404171 ≈ 0.5291 |

So **the paper's implemented objective, ported literally with `λ = 1`, prefers doing
nothing on this corpus**, and `serial` — the Eq(1) winner — only beats the null policy
for `λ < 0.5291`. That is a property of the objective (an unnormalised λ against a
normalised area), not a finding about exploration, and it is printed by
`ar replay compare` as a `lambda note` rather than left for a reader to trip over. The
consequence for this skill: **`λ` must be calibrated, never defaulted**, and the
adoption rule keeps using Eq. (1); the paper objective is reported beside it.

**One defect this caught in its own wiring**, kept because the class recurs: `compare`
applies the pool rule to a copy of the name, so the first version of the CLI handed the
paper sweep the *unexcluded* pool — 382 runs against the other table's 372. Two means
from two populations, presented as a comparison; the incumbent's λ crossing moved from
0.1943 to 0.1918 between the two readings. `compare_both` now applies the exclusion once
and hands both tables the same list, and `K20` is the tooth that fires on the two-pool
version.

## 4c. The `beta` knob: three roles, one scalar (`K15`, `K16`)

B.2 is explicit that `beta` has **three roles and they must not be conflated**:

1. **within one episode it is fixed** — every behavioural threshold is routed through
   one `_schedule(beta)`; high beta means more width, deeper patience, weaker pruning,
   low beta means fewer probes, earlier stagnation stops, stronger pruning;
2. **during offline evaluation it is swept** over a fixed grid, to measure whether the
   policy exposes a real attainment/work/parallelism trade-off at all;
3. **when the next version is proposed a default beta is baked in**, from the evidence of
   earlier *live* cycles and their sweeps.

`beta_schedule(beta, W)` is role 1 as a pure function: `fanout_target`, `stagnation_rounds`,
`prune_floor`, `prune_hold_attempts`, `recovery_allowed`, `reserve_patience`, all monotone
in `beta` and all **relative to the prefix** (`absolute_cutoffs: False`, which is the
paper's *"never use absolute score cutoffs"*). The directions are the paper's; the
constants are this module's, and labelled as such.

`default_beta(history)` is role 3, the paper's four rules in its own order, with the rule
that fired named in the result:

| rule | condition | action |
|---|---|---|
| 1 | live best still improving | keep the baked-in beta, unless that cycle's own sweep shows a better nearby point |
| 2 | plateaued, and a higher beta reaches higher attainment at a reasonable work/parallelism cost | raise by a small step (0.1–0.2, clamped to `[0,1]`) |
| 3 | a high default beta already carried through a plateau, and high-beta sweep points add work without higher attainment | lower by a small step |
| 4 | history insufficient or evidence conflicting | a moderately exploratory **0.6**, stated as such |

What is **not** implemented, deliberately: role 2 as an *online adaptive loop*. Adapting
`beta` from observations inside `solve()` is the thing the paper forbids ("never change
beta from observations inside `solve()`"), so nothing here reads an observation to move
`beta` mid-episode. And the paper's own refusal is enforced as one: the default may not
be the smallest beta that reaches a frozen trace's known ceiling — that is replay's
ceiling, not live evidence.

## 4d. Grid planning is mandatory, and replay refuses what the trace cannot support (`K17`)

> Every proposed policy **must** implement `plan_grid(self, context: GridPlanningContext) -> GridPlan`.

`plan_grid(context)` returns `{branch_count, refine_count, rule, reason}` on **every**
path — an empty history returns an explicit conservative bootstrap plan from the
caller's fallback, never `None` and never an inherited stub. The five evidence cases are
the paper's, in its order (§`GRID_RULES`), and the width/depth choice is made from
prefix-safe facts only: there is **no parameter** through which a current episode's
outcome could reach it, which is how "never inspect a current episode's outcomes" is
enforced structurally rather than by a promise.

`replay_support(plan, context)` is the paper's out-of-support rule: *"a requested plan
beyond the frozen trace's `trace_branch_count` or `trace_refine_count` is out of support
and **cannot earn replay reward**"*. A plan is never credited for a grid the world does
not contain, which is the same class of defect as crediting a policy for a branch the
incumbent never reached. When no trace shape is given, `in_support` is `None` —
**"undetermined", not "in support"**.

**Measured, and it is a limitation rather than a detail:** over the 376 non-empty
trees, the widest replay support the corpus can offer is `(branch_count, refine_count) =
(34, 1)` and **368 of 376 fork below the root** (`ar replay corpus` prints both). A
`refine_count` of **1** is not a property of the runs — it is the coordinate system
failing to fit. This engine's reconstruction is a **dispatch spine** (`d0000 → d0001 → …`,
with the parent rule of §2) with `exec` attempts and their `claim` verdicts hanging off
it; a "branch" in the paper's sense is a *workspace lineage* — a chain of refinements of
one direction — and the logs do not record which workspace an attempt continued. So
`branches()` fragments the spine at each fork, and the numbers it returns describe the
fragmentation, not the exploration. **Consequence:** `plan_grid`'s `refine_count` plans
something this corpus cannot yet express, and a faithful grid needs the run to record a
per-attempt lineage (a `parent` workspace in `tree.jsonl`, which live recording can carry
from now on but the historical corpus does not have). Stated here rather than papered
over, because a grid that silently means "fragment of a spine" would make every
`in_support` verdict meaningless while looking exact.

`arlib.tree.branches(tree)` reads a reconstructed tree in the paper's coordinates
(branch × attempt), because that is the shape `plan_grid` plans in. A run's parent chain
is derived from timestamps and can fork, so `splits` is reported and the branch count is
called a **lower bound** when it is non-empty. The root branching many ways is the grid
itself, not a split — omitting that exception had every correctly-shaped world reported
as inexact.

## 4e. Failure classes, reopening, and the batch (`K18`, `K19`)

The paper's success semantics are not "it worked":

> an evaluated observation with `error is None` and `fail_class == "ok"` is a successful
> evaluation, **even when `valid == False`** … Never label it repairable solely because
> `valid` is false.

`classify_branch` implements that plus the four classes and the rules around them: output/
correctness mismatch, shared-memory/resource limits, variable/code and mask/layout/shape
errors are **normally repairable**; `compile_other` alone is **not permanently hard**;
`n_valid == 0` is a **signal, not an unconditional closure**; an environment/dependency
failure is a different thing from a repairable zero-valid failure. `update_closed` closes
only `hard_unrecoverable` and `repeatedly_unpromising`, and **a later success reopens the
branch** — `reopened` is returned as a member set, because "nothing reopened" and
"reopening was not evaluated" are different statements.

`portfolio_batch(exploitation, exploration, recovery, …)` builds one batch the way the
prompt requires: at most **one** recovery, exploitation and exploration **get
representation before** the remaining slots are filled by priority, never random
sampling, never a singleton by default, ≤ `W`, no duplicates, and **never a parent and
its child together**. The refusals are returned and printed rather than silently dropped:
a batch that quietly lost a cell looks identical to one that never wanted it.

## 4f. The live cycle's sidecars: what makes the cross-cycle half run (`K21`–`K24`)

Roles 1 and 3 of `beta` are only meaningful if something **records** a cycle and something
**reads** it back. Measured before this landed: the paper's sidecars
(`live_cycle_manifest.json`, `beta_sweep.json`, `policy_execution_traces.jsonl`,
`trace_pool/*/iter*`) numbered **0** anywhere, and `default_beta` / `plan_grid` had **no
caller** outside their own tests -- so the cross-cycle half of the port was callable and
inert. A cycle in this engine is one `ar run`, so:

| when | what | where |
|---|---|---|
| `ar init` | both sidecars, `"stage": "bootstrap"`, **every measurement absent and named** (`evidence_absent`), the sweep's grid listed but empty and `non_degenerate: null` | the run dir |
| `ar finish` | both replaced: `"stage": "measured"`, the cycle's own numbers, the beta **in force** with the rule that derived it, and the compact sweep inside the manifest | the run dir |

**The beta recorded is the loop's own decision, not a caller's.** At `ar finish` the
manifests that already exist (this run's excluded by construction) are fed to
`default_beta`, and the value it returns -- with its rule number and reason -- is written
as the beta that was in force. So cycle *t+1*'s manifest names the beta that cycles ≤ *t*
justified, which is the paper's *"a default beta is baked in from earlier live cycles"*
made mechanical. `ar finish` then prints the plan and the beta for the **next** cycle,
from the same input set (`next_cycle_plan`), so the loop's output is visible at the moment
it is decided rather than only on inspection later.

**Role 2 exists now too**: `beta_sweep(trees, grid=…)` evaluates a
**beta-parameterised** reference family (`policy_beta`) over the recorded pool and records
per-beta `auc`, `parallel_penalty`, reward, attainment and work, plus the paper's own check
-- *"the beta sweep is non-degenerate only if beta changes the attainment/work
trade-off"* -- as `non_degenerate`, computed from the distinct `(attainment, work)` pairs.
A flat sweep says `degenerate_reading` in words instead of being left to read as "beta does
not matter". The family's mechanism is stated in `policy_beta`: `fanout_target` caps the
batch, `prune_floor` is a **ratio of the prefix's own best**, and `recovery_allowed` keeps
workers from idling when pruning emptied the batch. It does **not** implement the paper's
explicit stagnation-round bound, and says so, because a caller comparing probe counts
should know which mechanism produced them.

**Three things are deliberately absent, and named as absent rather than zeroed**:

- the evidence fields `plan_grid` consumes (`roots_that_improved_early`,
  `directions_with_late_gains`, `all_directions_plateaued`, `uncovered_direction_classes`,
  `hard_unrecoverable_count`, `redundant_direction_count`). A run's logs do not separate
  early from late gains per direction without a baseline, so they are `null` and listed in
  `evidence_absent`; `plan_grid` therefore falls back to its bootstrap rule **and says why
  in its reason**. A manifest that guessed them would make those reasons read as evidence.
- `decision_rounds` is the derived count and `rounds_recorded` is `false` beside it (§6):
  the batch dimension is still reconstructed, not recorded.
- the trace pool. `plan_context` takes its caps from the caller and its **replay support**
  from `corpus_support`, measured over every reconstructed tree -- supplying that by hand
  is how a plan silently becomes out of support.

## 5. Replay is prefix-only (`K5`), and the pool has a boundary (`K8`)

A policy is handed an observation holding **only the revealed nodes**, and the id it
returns is intersected with the extensible set `{root} ∪ leaves` before anything is
revealed. An id that was never recorded — or that was recorded but not yet revealed —
is **ignored, not fetched**, and is reported in the trace's `ignored` list. A policy
that names an unrecorded id therefore scores *exactly* the same `V`, over the same
revealed node set, as one that does not.

**Every comparison prints the pool-bias line.** The pool contains only outcomes the
incumbent's trajectories reached: a challenger is never credited for a branch the
incumbent never visited, and *no worse on the recorded pool* is **not** *no worse in
the future*. A replay score can rank policies on what was tried; it cannot, by
construction, reward reaching a region nobody recorded.

## 6. Rounds are derived, disclosed (`K6`)

`review/rounds.jsonl` is empty in **0 of 382** runs. There is therefore no recorded
round counter, and the batch dimension is **reconstructed, not recorded**:

> a round is the maximal group of nodes sharing a `phase` value, in `ts` order.

The ambiguity the rule carries is counted and printed: a `phase` that re-enters makes
the boundary between two groups ambiguous, and the count of such phases is reported.
`ar replay rounds --run DIR` prints the rule, the round sizes and the ambiguity count.
`SKIP` in the source is not a pass, and the emptiness of `rounds.jsonl` is printed in
words (`rounds_recorded: False`) rather than as a zero.

## 7. Selection, with the incumbent protected (`K7`)

`compare(candidates, pool, …)` scores every candidate over the pool, requires the
incumbent to be present, adopts on *no worse* mean replay score, and **refuses a
strictly worse challenger**. Both means are printed as exact rationals, and the
pool-bias line is printed with them. `ar replay compare --corpus` runs it on the
measured pool — 382 run directories of which **10** are excluded by the one-predicate
pool rule (§3), so **372 trees**.

Node ids are collision-free within a run: the row ordinal is in every key (§2), and
`reconstruct` prints the number of collisions the ordinal resolved, per run, with the
colliding ids as a member set. `tooth` / check: `test_replay.py`'s key tooth shows the
naive `c:<id>` form collapsing three repeated ids to one key while the ordinaled form
keeps them distinct.

## 8. The policy-improvement path is landed but gated (`K10`)

A proposal may be produced from the replay traces (`ar replay propose`), but adoption
requires **(a) no-worse on the recorded pool** and **(b) a ratification record**
(`ar replay ratify`). A proposal writes no engine behaviour by existing. `ar replay
adopt` refuses with a non-zero status when either condition is missing, and prints
the refusal. The reason it is gated: the paper's own loop lets a machine rewrite the
code that decides how it explores; here the exploration rules are a contract with a
human, so the machine proposes and the ratification is recorded.

## 9. What this does not establish

- **No policy is shown better in general.** The comparison orders policies on
  recorded history; that is a statement about a pool, not about the future.
- **The pool cannot reward reaching a region the incumbent never reached.** A
  challenger that would visit an unrecorded branch scores identically to one that
  would not (§5). The pool is the incumbent's reachable set by construction.
- **The engine's numbers are not the paper's.** The pool here is **372** trees of **≤ 43**
  nodes (seven runs exceed 31; the largest is `ar-run-masa-certificate-attack` at 43 —
  printed by `ar replay corpus`); the paper reports hundreds of thousands of
  propose–evaluate cycles. No comparison of magnitudes is made, and none is meaningful.
- **The round/batch dimension is derived, not recorded** (§6).
- **The criterion's named volume coefficient is wrong** (§4), and the implementation
  prints both rather than silently repairing the criterion.
- **The paper has two objectives and this ports both.** Eq. (1) is its prose, and
  `pareto.reward = auc − λ·parallel_penalty` is what its prompt ranks by (§4b). They
  **disagree on this corpus**: Eq. (1) wins with `serial`, the paper's reward with `stop`.
  That is a fact about the objectives, not a claim that doing nothing is good.
- **The paper's implemented objective, ported with `λ = 1`, prefers the null policy
  here** — `serial` only beats `stop` for `λ < 0.5291` (§4b, exact fraction printed
  there). λ therefore has to be calibrated against a live cycle before this objective
  can be used to adopt anything, and **it never was** — the adoption path still uses
  Eq. (1).
- **The auc is this module's, not the paper's.** `pareto.auc`'s intent is the paper's;
  the quadrature and the normalisation into `[0,1]` are chosen here and labelled so.
  A different normalisation would move the λ table in §4b.
- **The root transition changed and the recorded numbers moved with it** (§4a): the
  paper's rule is now the default, results scored under the earlier rule are still
  reproducible via `--root-open all`, and the *outcome* (incumbent retained, nothing
  adopted) is unchanged.
- **The sidecars now exist, so the cross-cycle half runs — but on evidence that is
  mostly absent.** `ar init` writes both files as an explicit bootstrap and `ar finish`
  replaces them with the measured cycle (§4f), so `default_beta` and `plan_grid` are fed
  by the engine rather than by hand. What is still missing is the *content*: the six
  evidence fields those functions would use are `null` and named in `evidence_absent`,
  because a run's logs do not separate early from late gains per direction. So in practice
  `plan_grid` returns its bootstrap rule and `default_beta` returns rule 4 — correct
  answers to "history is insufficient", not measurements. **And no campaign run has been
  finished under this build**, so the corpus contains no manifest yet: the loop is wired
  end to end (verified by running a probe cycle through `init`/`run`/`finish`), not yet
  exercised on real work.
- **The paper's policy-development agent is not ported as an autonomous actor** (§8):
  the mechanism that *evaluates* a policy is here; the machine that rewrites policy code
  without a human is not, deliberately.

## 10. Commands

    ar replay corpus                      # the measured corpus, with empty-tree member set
    ar replay tree --run DIR              # reconstruct one run's tree, with the rule's counters
    ar replay tree --run DIR --record     # append nodes to the run's tree.jsonl (live record)
    ar replay tree --run DIR --check      # recorded vs reconstructed node-id member set
    ar replay rounds --run DIR            # the derived batch structure and its ambiguity
    ar replay sweep --b1 1 --b2 2         # the volume coefficient over a kbar grid, and the crossover
    ar replay pair --run DIR              # the prefix-only tooth on a real run
    ar replay compare --corpus            # the candidate set on the real pool, incumbent protected
    ar replay predicts                    # resolves P1-P3 on the corpus
    ar replay propose|ratify|adopt        # the gated proposal path
    ar replay selftest                    # calibrates the instrument on a tree with a hand answer
    ar finish --run DIR                   # closes the cycle AND writes both sidecars, then prints the next cycle's plan + beta
    ar replay compare --corpus --root-open one|all   # the paper's root rule, or the earlier one
    ar replay compare --corpus --lam 0.5        # lambda in the paper's implemented objective
    ar replay sweep --b1 1 --b2 2 --run DIR     # Eq(1) coefficients AND the paper's auc/penalty/reward
    ar replay corpus                            # also prints the branch x attempt grid and its support

Both objectives are printed by `compare`, with both argmaxes and a `lambda note` when the
null policy is ahead of the incumbent; `--json` carries the exact rationals.
