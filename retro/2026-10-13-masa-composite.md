# Retrospective: run 2026-10-13-masa-composite

- run closed: 2026-09-23T09:02 (engine terminal SOLVED, ledger `closed`)
- terminal state: SOLVED
- written by: the orchestrator of the run (inline; no sub-agent dispatched)
- written: 2026-09-23
- material read: `ISSUES.md`, `RECORD.md`, decisions ledger, `progress.log`,
  `archive/failures.jsonl`, `claims.jsonl`, the deliverable, run 17's `ar-run-masa-assembly`

## 1. What the run established

Run 17 assembled the per-site drop into a global one for the transverse family and carried the
domination hypothesis for everything else. This run removes the restriction and prices it. C1
`site_charge`: for a unit direction `u` and any coupling direction `c` bounded by `K`, the squared
form at `y` is at most `2(c·u)² + 2K²t`, with `t` the tangential squared length. C2
`site_charge_transverse`: if `c ⊥ u` the constant vanishes and the charge is purely tangential,
`(c·y)² ≤ K²t` — run 17's family, isolated as exactly the case where the constant disappears. C3
`composite_drop`: a charge with a constant `A` and a linear coefficient `B`, plus field dominance with
margin `c`, gives the global drop `cT − A` at the field tuple. C4 `square_sum_charge`: for the general
square-of-sums two-local coupling the charge holds with the explicit constants `A = 4K⁴#κ` and
`B = 12K⁴#κ`.

**The run's content is a dichotomy.** The linear-in-displacement modulus at the field tuple survives
the general coupling exactly when the coupling part vanishes there — i.e. exactly in the transverse
family — and otherwise one pays a constant, which is now a formula rather than a hypothesis. That is
sharper than run 17's "the domination is assumed".

**Would the claims answer the criterion as written before they existed?** Yes. Criterion stamp
`...` names C1–C4 and a numeric channel with teeth; all four passed at kernel scope with `lean_kernel`
and `lean_statement_fidelity` PASS, the artifact exists with three teeth that fire, and the discharge
lists all four ids.

## 2. Where the workflow cost time

* **The Lean friction was three `nlinarith`/API details, not mathematics.** (i) `nlinarith` does not
  find the square-of-a-sum splitting `(A+B)² ≤ 2A² + 2B²` on its own; supplying
  `sq_nonneg (A - B)` makes it immediate. (ii) `mul_le_mul`'s third argument is the nonnegativity of
  the *left* factor of the product bound, which is easy to get backwards — the run's first draft had
  the two nonnegativity proofs swapped. (iii) `t_a t_b ≤ (t_a + t_b)/2` needs `t ≤ 1`, which is *not*
  automatic from `t ≥ 0`; it comes from the unit-length hypothesis, and the first draft's `nlinarith`
  failed until `tang ≤ 1` was proved explicitly. All three are the same lesson as earlier runs: state
  the elementary scalar facts as named hypotheses instead of hoping the arithmetic prover finds them.
* **The numeric channel repeated a known defect and was caught by the standing rule.** The first
  version checked C2 by sampling random coupling directions — random pairs are essentially never
  transverse, so the count was zero and the reported excess was a sentinel. The run-22 lesson
  ("numeric-channel teeth must be constructed, not sampled") was applied and the check now runs on
  fifty *constructed* transverse instances, with the pass condition requiring a positive count. This
  is the third time this defect has appeared (runs 17, 21, now 24) and the second time it was caught
  before the run closed; the rule is in `lessons.md` and it is clearly still needed.
* **The freeze ordering trap of run 22 did not recur**: claims registered with absolute paths before
  the freeze, `--check` immediately after reporting "criteria unchanged since the freeze".
* Engine chain ~1 minute of wall clock for the phases; 4/4 first round; local per-claim weak probe run
  as required, no weak tactic closing any of the four statements.

## 3. What was deliberately not claimed

* **Uniqueness for a non-transverse coupling.** The drop is at the field tuple, and for a
  non-transverse coupling the field tuple is *not* a maximiser — the coupling part does not vanish
  there. So C3 is a statement about the shape of the functional away from the field tuple, with the
  threshold `T ≥ A/c` explicit, and the uniqueness statement of run 17 is not claimed for the general
  coupling. Recorded as ISSUE-1 (question layer).
* **Optimality of C4's constants.** They are what C1's crude splitting produces.
* **Couplings that are not products of two squared linear forms.** C4 covers the square-of-sums shape
  the note's trace factorisation produces.

## 4. What this buys the program

The assembly step is now available for the general two-local coupling with a formula for its cost, and
the *obstruction* to a uniform linear modulus is named precisely: it is the non-vanishing of the
coupling part at the field tuple. The next honest step is a composite stated at a **maximiser** rather
than at the field tuple, which requires locating the maximiser for a non-transverse coupling — that is
the general two-body `(RH)` problem, run 25's target.
