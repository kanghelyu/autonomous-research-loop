# Retrospective: run 2026-10-19-masa-generic

- run closed: 2026-09-23T11:15+08:00
- terminal state: SOLVED
- written by: unknown (the orchestrator of the run, unless stated otherwise)
- written: 2026-09-23
- material read: `ISSUES.md`, `RECORD.md`, decisions ledger, `progress.log`,
  `archive/failures.jsonl`, `claims.jsonl`, the deliverable

## 1. What the run established

The equality case of the corner reduction — the non-degeneracy half of `(RH)` for a general `V` — is
kernel. V1 `simplex_maximiser_support`: the support of a maximiser of an affine function on the
simplex is contained in the set of maximising vertices. V2 `simplex_maximiser_vertex`: a tie-free
vertex spectrum forces the maximiser to be a vertex, so a tie between vertex values is the *whole* of
the failure of non-degeneracy. V3 `multilinear_maximiser_support`: the same equality case for the
product of simplices, which is where the maximiser set actually lives, given the multilinear
expansion over the axis assignments. 3/3 at kernel grade, 0 errors, 0 warnings.

**Would the claims answer the criterion as written before those claims existed?** Yes, with one
declared narrowing. The question asks when a maximiser is a vertex; the answer given is *where
non-degeneracy can fail*, not *that it fails rarely*. The rarity half is the note's soft argument and
needs a semialgebraic dimension statement that is not available. The narrowing is declared in SCOPE,
HYPOTHESIS and the artifact's boundary, and filed as ISSUE-1.

## 2. Where the workflow cost time

* **SCOPE → DONE was 2.1 minutes.** The mathematics and the numeric channel were authored before the
  run was opened, so EXECUTE cost three `ar exec` calls of 0.08 s each.
* **Four repair rounds on the Lean file**, all reported by the compiler in full. Three were API
  facts (`Fintype (ι → Fin 3)` needs `DecidableEq ι`; `Finset.piFinset_univ` is
  `Fintype.piFinset_univ`; `Finset.sum_sub_distrib` does not see through `mul_sub`) and one was an
  unannotated binder over the product index type.
* **The numeric channel failed its own check D on the first version** — see §3. That is the run's
  most valuable single event, and it cost one re-run.

## 3. What the run got wrong

* **The instance generator allowed a single site with a positive coupling count**, and the "repair"
  `b[k] = (b[k] + 1) % ns` is then the identity, so it produced a **self-coupling** — on which the
  reduced functional is quadratic in that site and the multilinear expansion genuinely fails. Check D
  reported a worst error of `0.46` and `pass: false`. **The false verdict it would have produced**: a
  green artifact claiming to corroborate an expansion that the model does not satisfy in the sampled
  family — the exact "a check that examined nothing" failure the workflow refuses. It is the *same*
  generator defect the affineness tooth caught in run `2026-10-14-masa-rh-general`, and the fix is the
  same (`ns ≥ 2`). The rule from run 22 is standing practice and it worked again; what is new is that
  this is now the *fourth* occurrence of one specific generator defect, and the durable fix is a
  shared instance generator rather than a fourth per-run patch.
* **The `pass` condition did not require the count of sampled instances to be positive.** It happens
  to be checked by other clauses here, but the run that closed with `TRIALS` instances should assert
  `trials > 0` explicitly, as run 25's fix did.
* **The ledger hash was computed in the same command as the `outputs` line this time**, and it is
  correct — the lesson from runs 28 and 29 landed immediately.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| the genericity of non-degeneracy is open (the tie set is not shown to be thin) | question | no — ISSUE-1, next round's target |
| the same instance-generator defect has now occurred four times | workflow | no — needs a shared generator; recorded in `lessons.md` as a rule, the code change is a larger decision |
| `Fintype (ι → Fin 3)` needs `DecidableEq ι`; `Fintype.piFinset_univ`; `sum_sub_distrib` vs `mul_sub` | workflow | yes — `workflow/lessons.md` |

## 5. Would the amendment have been right *before* this run?

* **"Assert a positive sample count in every numeric channel's `pass`"** — yes, and it is not fitted
  to this run: it is the general form of the rule that has now fired four times, and a `pass` that
  does not mention its sample count cannot distinguish "verified" from "examined nothing".
* **"One shared instance generator per model, not one per run"** — yes. Four occurrences of the same
  defect across four runs is evidence about the *workflow*, not about any one run: each run patched
  its own copy and the next run copied the patch's absence.
* **"Hash inside the same command as the ledger write"** — already landed after runs 28 and 29, and
  this run is the first to exercise it. Yes.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `workflow/lessons.md` | a `pass` must assert its sample count; the shared-generator rule; the three API facts | — |

## Deliberately not landed

| finding | why not |
|---|---|
| a shared instance generator for the model | it is a code change across several run directories, and each run directory is its own record; the rule is landed, the refactor is a decision for a session with no run in flight |
| the thinness of the tie set | it is a *question* (ISSUE-1), not a workflow defect |

## For the weekly job

Cluster with run `2026-10-16-masa-reduction` (whose boundary this run closes) and with the generator
defect, which is now four occurrences across runs 17, 21, 24 and 30 — the only candidate in this
round for a workflow-layer change with more than one run's evidence behind it.
