# Retrospective: run 2026-10-03-masa-onebody

- run closed: 2026-09-22T18:15 (engine terminal SOLVED, ledger `closed`)
- terminal state: SOLVED
- written by: the orchestrator of the run (inline; no sub-agent dispatched)
- written: 2026-09-22
- material read: `ISSUES.md`, `RECORD.md`, decisions ledger, `progress.log`,
  `archive/failures.jsonl`, `claims.jsonl`, the deliverable

## 1. What the run established

The `K = 1` one-body family is closed **in the shape of the final goal**, at the reduced level and
at kernel grade: O1 the bound by `sum_i ||h_i||^2` for sub-unit axes, O2 the classification of the
maximiser set on the all-fields-nonzero locus as exactly the `2^n` sign points (one product MASA
modulo the per-site sign), O3 the exceptional set as **exactly** the zero-field locus (every unit
vector occurs at a free site), O4 the quantitative drop with modulus `2c`. Four claims, verified
4/4 at kernel scope in the first battery pass, plus an independent numeric channel with four teeth.

**Would the claims answer the criterion as written before they existed?** Yes, and the criterion
was written at SCOPE (anchor stamp `61080b48cca3586b`) before any claim was registered: it names
the four declarations, the three Lean channels, and the independent numeric artifact with teeth —
all four elements are what was delivered, and the discharge records the four ids. One qualification
is worth stating rather than burying: the criterion's third element ("teeth that fail if the check
cannot see the strict drop, the flatness, or the sharpness") was *itself* the thing that had to be
repaired, not the claims — see §3.

## 2. Where the workflow cost time

* **Prototype before registering** (the lesson of §51 and of `workflow/lessons.md`) paid off
  exactly as intended: the file was written, compiled and weak-probed **before** `ar init`, so the
  whole engine chain from init to SOLVED took 6.3 minutes with **no** compile round in the battery
  and no re-registration. Two compile rounds total, both in the prototype (a bracket/`mul_pow`
  orientation error, and the deprecated `if_pos`/`if_neg`), each caught locally in seconds.
* **The weak-tactic probe was pre-run on all four declarations**, not on the last one only. The
  engine presses only the file's last declaration, so had the file's order been different the
  engine's fidelity check would have been vacuous for three claims. Cost: one extra script run.
* The numeric artifact needed **two rounds** and both were substantive (§3); in between there was a
  division-by-zero (a `hat` at a zero field) that a first run caught immediately because the script
  is executed locally before `ar exec`.
* No phase produced nothing; no gate was closed twice; no repair round was needed in VERIFY.

## 3. What the run got wrong

* **The first numeric artifact would have produced a false PASS.** Its check E asked
  `not is_sign_family(h, v)` about a construction whose free site is *skipped* by `is_sign_family`
  (the predicate is defined only at nonzero fields), so the count was structurally `0` and the
  "hypothesis is load-bearing" tooth could never fire. False verdict: "the teeth are green" for a
  check that could not see the phenomenon it was there to detect. Repaired by replacing the
  predicate test with a *contrast*: with a zero field, two maximisers with non-parallel axes at the
  free site (50 pairs, `min |cos| = 1.9e-3`); with a small nonzero field there, the same
  construction is strictly below the maximum (50/50).
* **The first artifact's check B had a vacuous sub-count.** "Near-max but not a sign family" was
  counted from random sampling, which in dimension three never lands within `1e-9` of the maximum —
  so the sub-count was `0` and looked like a passing classification test. Repaired by *constructing*
  near-max points (a single-site rotation by `t`), which both makes the count non-vacuous
  (`14` within `1e-6`, `7` of them not sign families) and yields the strongest tooth in the run:
  the drop equals `||h_i||^2 sin^2 t` to `1e-12` in `300/300` trials.
* **Two library facts cost a round each** and are recorded in `workflow/lessons.md` rather than
  rediscovered next run: `Function.update_same` / `Function.update_noteq` do not exist under those
  names in this Mathlib (`update_self` / `update_of_ne`), and the `sum i in s, ...` binder notation
  is not accepted in this file's context, so a sum over `univ.erase j` had to be written as a sum
  of an `if` instead.

In each case the defect was in the *check*, not in the claims — which is the pattern the ledger's
issue registry keeps finding, and the reason the artifact is executed locally before `ar exec`.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| check E's predicate could never fire (a tooth that cannot bite) | workflow (artifact discipline: a tooth must be shown to fire on a case where the phenomenon is absent) | recorded here; pattern already in `review/EXECUTE.md` §"teeth" |
| check B's near-max sub-count vacuous under random sampling | workflow (same discipline: construct the near-miss, do not sample for it) | recorded here |
| `Function.update_same`/`update_noteq` renamed in this Mathlib | engine (library fact) | `workflow/lessons.md` |
| `sum i in s,` binder not accepted here | engine (library fact) | `workflow/lessons.md` |

Default is *question*, and here the question itself was in good shape: no claim had to be weakened,
no criterion moved after the freeze, and the anchor was discharged by the four claims.

## 5. Would the amendment have been right *before* this run?

* "A teeth check must be shown to fire where the phenomenon is absent" — **yes**: it is the same
  standard the run 13 retrospective used for its numeric channel (the tie detection), and it is
  independent of this run's subject matter. It is recorded in the artifact's docstring and in
  `review/EXECUTE.md`.
* "Pre-run the weak probe on every claim, not only the last" — **yes**: the engine's generator
  targets the last declaration by construction, so the check's coverage is a property of the file's
  order, which a run controls. Cheap (one script), and it makes the fidelity claim honest.
* "Use `Function.update_self` / `update_of_ne`" and "avoid the `sum i in` binder here" — **yes**,
  both are facts about the pinned toolchain, not about this question.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `workflow/lessons.md` | two library-fact rows (`Function.update_*` names; the `sum i in` binder in this context) and one method row (a tooth must be shown to fire on the absent case) | ARL v3.2 |
| `review/EXECUTE.md` | the artifact's teeth table, with the two v1 defects and their repairs stated | this run |
| `review/REVIEW.md` | the fidelity audit records the all-four probe and the non-SKIP `lean_kernel` | this run |

## Deliberately not landed

| finding | why not |
|---|---|
| an engine change to probe *every* declaration instead of the last | the engine's coverage limit is documented and the cheap fix is on the run's side (pre-run the probe); no engine defect to report |
| an issue entry for the two numeric-artifact defects | they are artifact-quality findings of this run, repaired before `ar exec`; the ledger's issue registry is for defects that reach a verdict, and neither did |
| a claim-level statement of "the maximiser set is exactly the product of spheres at free sites" | it would need the converse direction at zero fields, which is O2's content under a different hypothesis; leaving it out is the honest boundary, recorded in O3's `gaps` |

## For the weekly job

Cluster with the two earlier `K = 1` runs (`2026-09-21-masa-k1-multisite`, and the unregistered
`ar-run-k1-uniqueness`, whose ledger record is still missing — that omission is a *ledger* finding:
a run that reached SOLVED in the engine with no ledger record is exactly the drift the weekly job
looks for). The artifact-teeth discipline should cluster with run `2026-10-02-masa-thin-exception`,
which found the same class of defect (a numeric check whose "teeth" section could not see the
phenomenon) one run earlier; both are `workflow` layer.