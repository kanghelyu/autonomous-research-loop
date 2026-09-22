# Retrospective: run 2026-09-30-masa-maxrelation

- run closed: 2026-09-30
- terminal state: SOLVED (4 claims, all `kernel`; 0 refuted, 0 open)
- written by: the orchestrator of the run
- material read: `ISSUES.md`, `RECORD.md`, `decisions.md` (D1), `progress.log`,
  `claims.jsonl`, `lean/round1/C1.lean`, `artifacts/out/MAXRELATION.json`, `paper/paper.tex`

## 1. What the run established

The **maximiser relation** of the MASA reduction, at kernel grade: `x^2 ≤ 1 - z^2` on the
unit sphere with equality iff `y = 0` (M1); the same summed against nonnegative weights
(M2); and at any maximiser of `F z + ∑ c_i x_i^2` over the product of unit spheres, every
site with `c_i > 0` has `y_i = 0` and `x_i^2 = 1 - z_i^2` (M3), instantiated to the note's
`Phi_V / 2^N` with `c_i := h_i^2` at every site with `h_i ≠ 0` (M4).

**Would the claims answer the criterion as it was written before they existed?** Yes.
`anchor.json`'s item (iv) already carried the `h_i ≠ 0` restriction; M1–M4 are items
(i)–(iv) verbatim, no claim was added or dropped, and `ar dispatch --check` reports the
criteria projection unmoved (`added: [], removed: [], anchor_moved: false`). The one
difference is a *correction to the note*, not to the criterion: the note's sentence reads
as if every site were covered, and the formal statement says where it holds (D1, and every
claim's `gaps`). That correction now has to be reflected in `rem:leancoverage`, or the
note and the ledger will disagree — the same discipline D6 got after the A2 correction.

## 2. Where the workflow cost time

Battery and Lean, 23 minutes wall clock in total:

1. **The first battery pass measured all four claims at `finite`.** `find_mathlib()` does
   not look in `~/lean-mathlib4`, the Lean channels returned `SKIP`, and a skipped kernel
   channel is not an error — so the battery reported `verified=4` with the wrong strength.
   Cost: one re-run with `AR_MATHLIB` set. Recorded as ISSUE-1 (engine layer).
2. **`ar finish` before `ar anchor --met`** fixed the terminal state at `PARTIAL`, and it
   stayed `PARTIAL` on a run that had already discharged its anchor. Cost: one re-run of
   `finish` + `render`. Recorded as ISSUE-2 (workflow layer) and landed in
   `workflow/lessons.md`.
3. **Two of the four signatures wrapped onto a second line** and extracted as their
   argument list alone. Caught by looking at `extract_statement`'s output *before*
   registering, so it cost one edit, not a false fidelity FAIL. This is the fifth instance
   of the same defect in this project; the convention (one line per signature) held.
4. **`ar exec --script` resolved the relative path against the caller's cwd**, giving
   `exit=2`, `wrote_output=False` and then a `FileNotFoundError` from the provenance layer.
   Cost: one re-run with an absolute path. Landed in the lessons table.
5. **A mistyped path in my own `ledger.py outputs` call** appended a deliverable with no
   hash to `OUTPUTS.md`. The tool warns and appends anyway; I removed the line from the
   append-only registry and regenerated the view with the tool's own renderer. Operator
   error, not a workflow defect, but the false verdict it would have produced is worth
   naming: the record would have claimed a deliverable that does not exist, with no hash to
   contradict it.

## 3. What the run got wrong

**The first teeth test was wrong.** For the `h_i = 0` counterexample I rotated the
field-free site to the y pole *at the same axes*, which does not preserve the value when
the site sits in an edge (the edge term reads `z_i`). The script said so
(`teeth_pass: false`, `rotation_preserves_value: false`), so the check fired correctly and
the construction was replaced: rotation must be *within the circle at fixed z*, and the
honest witness is a field-free site the objective does not read at all.
**False verdict it would have produced**: a "teeth pass" that did not actually exhibit a
counterexample — i.e. a boundary claimed as load-bearing without evidence. The run's own
negative result (the numeric channel failing) is what caught it; this is the argument for
making the teeth test assert the failure rather than assert a headline.

**A second near-miss, recorded because it is the project's recurring defect.** The
prototype file was written with signatures that wrapped, and the extractor silently cut
them. Had the anchors been written from memory against the intended statement, the
statement-fidelity channel would have reported "the statement was silently weakened" — a
false FAIL against a file that is correct.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| Lean channels `SKIP` (not FAIL) when mathlib is not discovered; `find_mathlib` omits `~/lean-mathlib4` | engine | no — ISSUE-1, weekly job |
| the terminal state is fixed by `ar finish`, so the discharge must be recorded before it | workflow (`workflow/lessons.md`) | yes |
| `ar exec --script` resolves against the caller's cwd | workflow (`workflow/lessons.md`) | yes |
| pre-run the weak-tactic probe before registering | workflow (`workflow/lessons.md`, method) | yes |
| one-line signatures (re-demonstrated, fifth instance) | brief (already in the lessons table) | already landed |
| the teeth construction must be value-preserving within the constraint set | question-specific (this run's artifact) | n/a — artifact fixed in place |

## 5. Would the amendment have been right *before* this run?

* **Discharge before `finish`** — yes. The order is a property of the phase chain, not of
  this question: any run following the documented order (render → G6 → finish → render)
  and recording its discharge when the criterion is met will hit it.
* **`ar exec` path resolution** — yes. The command's own help does not say what the path is
  relative to, and the failure surfaces twice (a silent `exit=2` and then a traceback).
* **Pre-running the weak-tactic probe** — yes. It found nothing this run, which is the
  point: it is cheap (a minute), and the alternative is finding out during the battery,
  after the criteria are frozen.
* **`find_mathlib` patterns** — that is an engine change and a run may not make it; the
  weekly job has it.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `workflow/lessons.md` | three engine-convention rows (discharge-before-finish; SKIP-when-mathlib-missing plus the explicit `AR_MATHLIB`/`AR_LAKE` exports for this machine; `ar exec` path resolution) and one method bullet (pre-run the weak-tactic probe) | working copy (engine v3.2.3) |

## Deliberately not landed

| finding | why not |
|---|---|
| `find_mathlib` should include `~/lean-mathlib4`, and a skipped kernel channel should be distinguishable from a passing one | engine layer (`scripts/arlib/**`): a run may not edit it; ISSUE-1 for the weekly job |
| `ledger.py outputs` could refuse a path that does not exist instead of warning and appending | ledger layer; the warning is deliberate (partially written registries) and the weekly job should decide |

## For the weekly job

Cluster with the other masa runs, and note the two-layer split this run adds:

* **ISSUE-1 (engine)** — a `SKIP`ped kernel channel leaves the claim `verified` at reduced
  scope, silently; the discovery pattern list omits `~/lean-mathlib4`. G7 is the only
  guard, and G7 only fires because the anchor demanded `kernel`.
* **ISSUE-2 (workflow, landed)** — discharge-before-finish ordering, now a row in
  `workflow/lessons.md`.
* **Brief** — the accumulated Lean-hint list gains no new library fact this run (M1–M4
  used `Real.sq_sqrt`, `Finset.sum_eq_zero_iff_of_nonneg`, `sq_eq_zero_iff`; all present,
  all checked by `#check` before use), but the `Nat`/integrality item from the previous run
  was *not* needed here, which is worth noting when the list is trimmed.
* The run also confirms the positive controls: anchors copied verbatim from
  `extract_statement` → no false fidelity FAIL; independent numeric channel with explicit
  matrices → the value route and the geometry agree with the formal statements' domain,
  and the one deliberately false variant (no `h_i ≠ 0`) fails as it must.