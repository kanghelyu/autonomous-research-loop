# Retrospective: run 2026-09-22-masa-tracefactor

- run closed: 2026-09-22
- terminal state: SOLVED
- written by: the orchestrator of the run
- written: 2026-09-22
- material read: `ISSUES.md`, `RECORD.md`, decisions ledger, `progress.log`,
  `archive/failures.jsonl`, `claims.jsonl`, the deliverable

## 1. What the run established

The n-site matrix-layer trace factorisation of `prop:matrixcheck(3)`, at kernel grade for
arbitrary site count: with `V` the transverse-field Ising chain and `p_s` the product MASA
projector built as explicit matrices on the product index type `Fin n -> Fin 2`,
`Tr(p_s V) = J sum_bonds s_i s_j n_{i,z} n_{j,z} + sum_i h_i s_i n_{i,x}` (C3), resting on
`kronAll` multiplicativity (C1) and the n-site trace factorisation (C2). All three are
kernel-verified (0 `sorry`, 0 user axiom) and cross-checked by an independent numeric
recompute (24 rows, worst residual 6.66e-16).

**Would the claims answer the criterion as written before they existed?** Yes, and this is
the run's cleanest property: the criterion written at SCOPE named the identity and the
representation (`Tr(p_s V) = ...`, explicit matrices on `Fin n -> Fin 2`, arbitrary `n`), and
C3 *is* that statement, not a neighbouring one. C1 and C2 are the two lemmas C3's proof
needs, registered rather than hidden. The freeze check reports `anchor_moved = false` and
`added = []`, `removed = []`, so no criterion was fitted to what came out.

## 2. Where the workflow cost time

- **HYPOTHESIS (G2 refused once).** The phase was advanced before the gate was closed, and
  `G2` then refused for a missing HYPOTHESIS literature pass. Cost: one extra `ar lit`. This
  is the guard working, not a defect; the ordering in `WORKFLOW.md` step 3.3 (record the lit
  pass *before* the phase's roles) is the thing to follow.
- **EXECUTE (one repair round, self-inflicted).** The first `ar exec` of the numeric script
  wrote nothing (`wrote_output = False`) because the script printed JSON instead of writing
  `$AR_OUT`. Cost: one rerun. The interface is documented; the script was wrong.
- **VERIFY (one false FAIL, then a real fix).** C1/C2 first failed `lean_statement_fidelity`
  on the anchor number `2`. Cost: one re-freeze and one re-verify. See §3.
- **PAPER (one wasted render).** `ar render` before `ar finish` wrote the paper and then
  failed its own post-condition (placeholders present). Cost: one re-render. See §3.

No phase produced nothing; no lemma retrieval failed; the total was ~17 minutes of wall
clock against a 240-minute budget.

## 3. What the run got wrong

1. **The C1/C2 statements used a type abbreviation, hiding the factor dimension from the
   anchor check.** `abbrev M := Matrix (Fin 2) (Fin 2) ℂ`, and the signatures said
   `A B : Fin n → M`. The anchor check extracts the *statement line* only, so the literal `2`
   of the note's "2 by 2" did not appear, and the channel reported "numbers ['2'] from the
   original vanish in the Lean statement".
   **False verdict it would have produced**: a faithful, kernel-checked statement reported as
   a *silently weakened goal* -- exactly the failure the channel exists to catch, fired on a
   statement that was not weakened.
   **What was done**: the factor type was written explicitly in the two signatures
   (`Fin n → Matrix (Fin 2) (Fin 2) ℂ`), making the statement *more* explicit, and the
   original text was **not** edited to hide the number. Both claims then passed.
2. **The run closed `G6` while the paper still contained the unfinalised placeholders.**
   `ar render` cannot finalise before `ar finish` (the deliverable is a function of the
   terminal state), but `ar finish` cannot reach `SOLVED` while `G6` is unmet, and `G6`'s
   evidence is the rendered paper. The working order was therefore render (placeholder) ->
   `G6` -> `finish` -> render (final).
   **False verdict it would have produced**: a run can reach `SOLVED` with a deliverable that
   still announces `Terminal state: None`, if the final render is skipped.
   **What was done**: recorded as a workflow finding (ISSUE-2), not landed in this run -- a
   gate prerequisite is a workflow-layer change and this retrospective is not the place to
   redesign the gate's prerequisite check without a demonstration.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| anchor numeric check vs type abbreviation | engine | no -- ISSUE-1, weekly job |
| G6 closable with a placeholder deliverable | workflow | no -- ISSUE-2, left in the issue ledger |

Both are engine/workflow-layer: neither can be landed by the run that found them
(`WORKFLOW.md`, "What a run may edit, and what is frozen"). No question-layer finding: the
mathematics was not the problem, and no claim needed weakening.

## 5. Would the amendment have been right *before* this run?

- **ISSUE-1 (expand abbreviations before the numeric anchor comparison).** **Yes.** Any run
  whose Lean statements use `abbrev` for a type carrying a number the original text states
  hits this, and the false verdict is identical. It is a property of the check, not of this
  question.
- **ISSUE-2 (make G6's prerequisite the render post-condition).** **Yes**, but the
  demonstration is thin from one run: the ordering rule and the gate prerequisite are in
  tension for *any* run, and this run is a plain instance of it. Left for the weekly job to
  cluster, because a gate prerequisite is engine-adjacent and the retrospective's own rule is
  that one run's evidence is a thin basis for changing a criterion.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| (none) | no workflow-layer amendment landed: both findings are engine/workflow-layer and go to the weekly job | -- |

## Deliberately not landed

| finding | why not |
|---|---|
| ISSUE-1 anchor-vs-abbrev | engine layer: `scripts/arlib/roundtrip.py` is frozen to the run; landed by the weekly job |
| ISSUE-2 G6 placeholder | workflow/gate layer: needs a demonstrated refusal (fault injected, refusal observed) before landing, which is the maintenance contract's bar |

## For the weekly job

- **ISSUE-1**, layer `engine`: `scripts/arlib/roundtrip.py` `anchor_check` / `extract_statement`
  -- resolve `abbrev` bodies in the same file before the numeric comparison, or state the rule
  that the statement must be self-contained.
- **ISSUE-2**, layer `workflow`: the `G6` prerequisite in `Run.check_gate_prerequisites` --
  make it read the deliverable's own post-condition, so an unfinalised paper cannot close the
  gate. Cluster with any other run that closed a deliverable gate before its post-condition.
