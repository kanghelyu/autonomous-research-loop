# Retrospective: run 2026-10-23-masa-tie-unique

- run closed: (filled by `close`)
- terminal state: SOLVED
- written by: the run's agent
- written: 2026-09-23
- material read: `ISSUES.md`, `RECORD.md`, `review/{SCOPE,LITERATURE,HYPOTHESIS,EXECUTE,REVIEW}.md`,
  `claims.jsonl`, `artifacts/out/TIE.json`, `progress.log`, the deliverable

## 1. What the run established

Run `2026-10-23-masa-tie-unique` assembled four already-kernel layers into the axis model's
genericity statement at kernel grade: Z1 `Fval_eq_interp`, Z2 `active_label_domination`,
Z3 `unique_maximiser_off_tie`, Z4 `exceptional_subset_tie`, Z5 `tie_union_meager`, all five
`verified` with the three structural channels PASS and all three Lean channels PASS
(`lean/round1/C1.lean`, 1075 lines, 0 errors, 0 warnings), plus a run-level numeric channel
`artifacts/out/TIE.json` with three teeth, wired into all five claims.

**Would the claims answer the criterion as it was written before they existed?** Yes for the five
statements and for the numeric channel; **no** for the paper's *exact* containment, and the
criterion's own text said so in advance. The criterion names Z1–Z5 and the numeric channel, and
those are what is met. But the paper's Theorem says `E ⊆ ⋃_{A≠A' ∈ Λ}` — the union over the **active**
pairs — and the registered Z4 proves only the unconstrained existential, so what is kernel licenses
the *larger* union over all pairs. The SCOPE and the anchor named that restriction before any claim
existed (ISSUE-2), so it is a declared boundary rather than a discovery, but it is the one sentence
the paper's writer must not get wrong.

## 2. Where the workflow cost time

* The Lean channel was effectively the whole run. The five statements are short; the cost was in two
  *mechanics* of the toolchain, both worth writing down once:
  **`rw` with a pattern containing a metavariable rewrites only the occurrences matching the first
  match, and does not descend into a `Finset.sum` body** — so `rw [ite_eq_left h]` silently rewrote
  one branch of a goal with two `if`s, and `rw [ite_eq_right h]` failed inside a `∑`. The fix used
  throughout the new section is `simp [h]` (which iterates and uses congruence lemmas) or an explicit
  `Finset.sum_congr` with a fully typed summand equality.
  **`if_pos`/`if_neg`/`if_true`/`if_false` are deprecated** and every use is a warning, which the
  run's rule forbids; `ite_eq_left`/`ite_eq_right`/`ite_true`/`ite_false` are the replacements, and
  `simp only [...]` risks the `unusedSimpArgs` linter firing as a warning.
* The `Decidable (act …)` instance failed to synthesise because `act` was a `def`; making it an
  `abbrev` (reducible) fixed it at once. A `def` hides the `∃ k` from instance search.
* One phase produced nothing this time: no repair round, no failed gate, no stalled iteration. The
  runbook was followed literally and all seven gates closed on the first attempt.

## 3. What the run got wrong

Nothing was wrong in the mathematics of the registered statements; the five defects are boundaries,
listed with their false verdicts in `ISSUES.md`. The two that would have produced a *false belief* if
left unstated:

* **ISSUE-2** — believing the exceptional set is contained in the union over the **active** pairs.
  The proof of Z4 exhibits active maximisers and then forgets the activeness; the active form is the
  unregistered helper `maximiser_eq_vertex`.
* **ISSUE-6** — believing the tie set **is** the union of all the tie hyperplanes. Part A of the
  numeric channel measures the containment to be strict (2 of 81 grid points have the maximum twice;
  81 of 81 lie on some hyperplane), and the 2 are exactly the critical hyperplane.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| Z5's density is in the squared-data coordinates; the pullback is not formalised | question | no (declared, not landed) |
| Z4's conclusion is the unconstrained existential; the union is over all pairs | brief | no (named in SCOPE/anchor before any claim) |
| no codimension | question | no (nothing consumes it) |
| the axis model, not a general two-local `V` | question | no (other workstream) |
| `a k ≠ b k` carried explicitly by Z1 | brief | yes (in the signature) |
| the numeric channel's strict containment | question | yes (measured and printed) |
| the engine probes only the last declaration | engine | no (this run may not land it) |

## 5. Would the amendment have been right *before* this run?

* *"Say in Z5's gaps that the density is in the trace-factorised coordinates and that the pullback is
  elementary but not formalised"* — **yes**: the brief asked for exactly that sentence, so it is
  learned from the round's plan, not fitted to this run.
* *"Say in Z4's gaps that the proof exhibits active maximisers and the statement forgets them"* —
  **yes**: the same reason; the paper's step four is explicit about activeness.
* *"Have the engine generate one fidelity probe per registered `lean.theorem` instead of per file"* —
  **yes**, but it is engine-layer and this run cannot land it; recorded as ISSUE-7.
* *"Forbid `if_pos`/`if_neg` in the authoring rules and name the replacements"* — **yes**: it is a
  mechanic that cost two compile cycles here and would cost them in every future Lean run.

## Landed in this retrospective

The three amendments above (Z5's gaps, Z4's gaps, the two mechanics written into section 2) are
inside this run's own deliverables. The engine amendment is ISSUE-7.