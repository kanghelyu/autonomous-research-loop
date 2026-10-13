# Retrospective: run 2026-10-04-masa-wall-boundary

- run closed: 2026-10-04
- terminal state: PARTIAL
- written by: trae (the orchestrator of the run)
- material read: `ISSUES.md`, `RECORD.md`, `records/q3-chain-q4/trae-wall-boundary/` (START-NOTE,
  WALL-BOUNDARY, CHECKPOINTS, verify_boundary.py, verify-boundary-run), `review/ATTACK-BOUNDARY.md`

## 1. What the run established

The below-wall boundary is `n = 13|14`: the wall slice `E(.,w_n) <= A_n` **fails for every `n <= 13`** (a
proof, via the audited all-z local-instability classification: at `k = w_n`, `w_n < kappa_n`, the all-z
Hessian has a positive direction, so a nearby configuration beats `A_n`), with a census reproducing the
boundary; and no contact is found for `n >= 14`. With `../trae-below-wall`'s reduction, the entire
below-wall branch of Q3/M3 fails for `n <= 13` and is equivalent to the (OPEN) wall slice for `n >= 14`. An
exact observation shows the far-field inequality class cannot reach the wall (`A_n - 3n^2 = -2n < 0`).
**Would the claims answer the criterion as written before the claims existed?** They answer *which n* the
below-wall branch fails for (all `n <= 13`) and why the remaining `n >= 14` direction is genuinely open;
they do not prove the `n >= 14` wall slice. Terminal state is PARTIAL.

## 2. Where the workflow cost time

- The census (E5) dominates the runtime (~208 s of the bounded run) because it re-optimises for `n = 2..24`
  with 40 restarts each; a cheaper census (fewer restarts / fewer `n`) would have sufficed, since the
  decisive boundary evidence is the signed eigenvalue check (E2), not the census.
- One text defect reached the audit (see §3) and needed a correction pass.

## 3. What the run got wrong

- **Wording defect (found by the auditor).** `WALL-BOUNDARY.md` §2 and `START-NOTE.md` labelled the
  eigenvalues `+0.129` (at `n = 13`) and `-0.046` (at `n = 14`) as the range "max"/"min" of the tangent
  form's largest eigenvalue, when they are its *boundary* values; the range max is `+17.9` at `n = 3`.
  **The false verdict it would have produced:** a reader would think the positive direction is strongest
  near the boundary, whereas it is strongest at small `n`. The conclusion (sign boundary at `n = 13|14`) is
  unaffected; the wording is corrected.
- **Root cause (workflow):** "the eigenvalue at the critical `n`" and "the maximum eigenvalue" were
  conflated in prose even though the instrument computed the value at each `n`. Remedy: when a value is
  quoted to witness a *boundary*, name the point it is evaluated at.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| eigenvalue "max/min" mislabel in §2 / START-NOTE | workflow (prose-to-computation correspondence) | yes — corrected |
| census over-budget (runtime) | workflow | no — one-off, no rule to land |

## 5. Would the amendment have been right *before* this run?

- "When a number witnesses a boundary, state the point of evaluation." **Yes.** It is generic and would
  have prevented the mislabel without being fitted to this run.
- "Cheaper census by default." **No.** Fitted to this run's cost profile; no general rule.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `records/q3-chain-q4/trae-wall-boundary/WALL-BOUNDARY.md` §2, `START-NOTE.md` | eigenvalue wording corrected to boundary-value-at-`n` | this run |

## Deliberately not landed

| finding | why not |
|---|---|
| census restart budget | one-off cost, not a demonstrated pattern |

## For the weekly job

- issue id: **ISSUE-1** (severity low, layer `workflow`): "Wording defect: boundary eigenvalues
  `+0.129`/`-0.046` at `n=13/14` mislabelled as range max/min". Cluster with other *prose-to-computation
  correspondence* findings. Layer that would have to land it: the workflow brief (quote a value with its
  evaluation point when it witnesses a boundary).
