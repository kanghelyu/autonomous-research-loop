# Retrospective: run 2026-10-05-masa-drop-char

- run closed: 2026-09-22T19:35 (engine terminal SOLVED, ledger `closed`)
- terminal state: SOLVED
- written by: the orchestrator of the run (inline; no sub-agent dispatched)
- written: 2026-09-22
- material read: `ISSUES.md`, `RECORD.md`, decisions ledger, `progress.log`,
  `archive/failures.jsonl`, `claims.jsonl`, the deliverable

## 1. What the run established

The global quadratic drop at a single site is **completely characterised** at kernel grade: the drop
with a positive modulus implies maximality and a tangential gap at least as large (Q1), forces the
site's maximiser to be unique up to sign (Q2), is refuted above the gap whenever the gap is attained
(Q4), and therefore holds for some positive modulus exactly when the point maximises the form and
carries a positive tangent gap (Q3). With `2026-10-04-masa-rh-skeleton`, the hypothesis of the
program's open input `(RH)` is now *optimal* rather than merely sufficient, and the admissible
moduli are exactly the interval below the gap.

**Would the claims answer the criterion as written before they existed?** Yes — criterion stamp
`629c590a9f40a5f3` names the four declarations, the three Lean channels, and an artifact with the
sharpness and degeneracy checks; all delivered, and the discharge lists the four ids. This is the
first run in the sequence where the criterion's third element (the teeth) needed **no** repair.

## 2. Where the workflow cost time

* Prototype first again: three local compile rounds (a `le_of_mul_le_mul_left` state, an
  unused-hypothesis linter warning in Q4, and feeding run 15's conjunction-valued stationarity lemma
  into the drop lemma), then zero rounds inside the battery. Engine chain: 2.2 minutes from init to
  a 4/4 first pass.
* The numeric artifact passed on its **first** execution (`pass: true`, both teeth green). The two
  teeth were *constructed* — the sharpness direction is the second eigenvector, the degenerate
  instance is built from two coordinate vectors — which is exactly the discipline that took three
  rounds to learn in the previous runs.
* One API difference from run 15 cost nothing but is worth noting: `strict_gap_global_drop` takes
  the *stationarity* as a hypothesis, while `sphere_max_critical` returns a conjunction, so Q3's
  backward direction needs `fun ξ hξ => (hstat ξ hξ).1`. A one-line projection, not a redesign.

## 3. What the run got wrong

Nothing that reached a verdict, and that is the finding: the previous three runs each had a defect
in the check; this one had none, because the teeth were constructed instead of sampled and the
counts were mutually consistent by construction. The only rework was cosmetic: an unused
hypothesis (`\|\|x\|\| = 1` in Q4) removed during prototyping rather than carried — the same
cosmetic-hypothesis class the note records for C5/C7, caught here by the linter before registration.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| a conjunction-valued helper must be projected before feeding an equality-valued hypothesis | workflow (small; already implied by the "check the helper's type" habit) | recorded here only |
| an unused hypothesis in a statement is a defect to remove, not to tolerate | workflow (REVIEW/statement hygiene) | practised; no new row needed (the note already flags the class) |
| `le_of_mul_le_mul_left` for positive-factor cancellation | engine (library fact) | already in `workflow/lessons.md` from the previous run; reconfirmed |

Default is *question*; the question here was well posed (three named questions left open by run 15),
and no amendment to the workflow is proposed.

## 5. Would the amendment have been right *before* this run?

No amendment proposed. The one candidate — "construct teeth exactly" — is already in
`workflow/lessons.md` and this run is its first clean confirmation.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| — | nothing (no new lesson; this run confirms the two recorded in the previous one) | — |

## Deliberately not landed

| finding | why not |
|---|---|
| a claim turning the spectral dictionary into a formal statement | it needs the attainment of the tangential maximum (the variational principle) and the spectral theorem for self-adjoint operators; the run's abstract form is stronger in scope and the dictionary is checked numerically. The plumbing, if wanted, is its own run |
| an engine change for the `sphere_max_critical`/`strict_gap_global_drop` interface | the projection `(hstat ξ hξ).1` is a one-liner; making the helper return only the stationarity would break run 15's file, which is a frozen artifact |

## For the weekly job

Cluster with `2026-10-03-masa-onebody` and `2026-10-04-masa-rh-skeleton` (workflow layer: the teeth
discipline — here for the first time with no defect to report, which is the evidence that the
discipline works). The `le_of_mul_le_mul_left` fact clusters with `2026-10-01-masa-critical-tie`
(engine layer). No ledger or engine defect surfaced; the missing ledger record for
`ar-run-k1-uniqueness` (recorded on `2026-10-03-masa-onebody`) is still open for the weekly job.