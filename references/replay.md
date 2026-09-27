# Replay — scoring an exploration policy on recorded history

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
| `V_im = max s_ν − β₁N + β₂·N/max{1,k̄}` | implemented as stated; see §4 for the coefficient |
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
