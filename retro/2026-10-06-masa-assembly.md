# Retrospective: run 2026-10-06-masa-assembly

- run closed: 2026-09-22T20:47 (engine terminal SOLVED, ledger `closed`)
- terminal state: SOLVED
- written by: the orchestrator of the run (inline; no sub-agent dispatched)
- written: 2026-09-22
- material read: `ISSUES.md`, `RECORD.md`, decisions ledger, `progress.log`,
  `archive/failures.jsonl`, `claims.jsonl`, the deliverable

## 1. What the run established

The **multi-site assembly** of the reduced functional is now proved at kernel grade, on a family
that is explicitly non-empty: field dominance over a coupling part that is dominated by the summed
tangential displacements (N1), the maximiser uniqueness modulo per-site signs that follows from it
(N2), the transverse-coupling domination with the explicit constant `A = sum_k ||c_k||^2 ||d_k||^2`
(N3), and the composed uniqueness statement for that family (N4). With `2026-10-03-masa-onebody`
(the field-only one-body case), `2026-10-05-masa-drop-char` (the per-site characterization) and
this run, the assembly half of the program's open input `(RH)` is closed for a concrete class of
interactions; the genericity of the drop over the ensemble remains the other open item.

**Would the claims answer the criterion as written before they existed?** Yes. Criterion stamp
`f19e3308b0716dcf` names N1-N4, the three Lean channels, and a numeric channel with four named
checks (domination, the drop at the admissible modulus, threshold sharpness, uniqueness with a
search that fires); all four claims passed on the first battery pass, the artifact is recorded with
provenance, and the discharge lists the four ids. Nothing in the criterion was narrowed and nothing
in it was written after the claim set.

## 2. Where the workflow cost time

* Prototype first again: the Lean file compiled clean locally (0 errors, 0 warnings) and the
  per-claim weak-tactic probe (ten tactics × four claims, `wp.py`) passed before registration, so the
  engine chain ran without a single repair round — 3.8 minutes from `ar init` to a terminal state.
* The numeric artifact passed on its **first** execution. The one place time went was *designing the
  teeth* rather than running them: the threshold tooth needed an instance where the bound is
  attained exactly (all couplings aligned on one axis, `A = sum_k ||c_k||^2 ||d_k||^2` reached), which
  also produced the equality-at-the-margin configuration. That design step is what made the teeth
  constructed rather than sampled.
* No phase produced nothing; no gate was closed twice; the ledger steps were mechanical because the
  templates and the previous run's record were followed literally.

## 3. What the run got wrong

Nothing that reached a verdict. One near-miss, recorded because it is the class this workflow keeps
finding: the first draft of the uniqueness check (C) reported **every** ascent endpoint at the
maximum with `strictly_below = 0` — a search that never fails cannot confirm uniqueness, it can only
fail to find a counterexample. The fix, applied before `ar exec`, was a zero-margin instance on
which the same search finds maximisers off the field axis (18 of 40 endpoints). The false verdict the
unfixed check would have produced: *"the independent search confirms the maximiser is unique"* while
the search had no demonstrated ability to find a non-unique maximiser.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| the engine's weak-tactic probe presses only the file's **last** declaration, so for the other claims the channel's "no weak tactic closes it" is unsupported | engine | recorded as ISSUE-1; not landed by a run that the channel judges — the weekly job owns it |
| a search-based check must demonstrate it can fire (the zero-margin instance) | workflow/brief (already the teeth discipline in `workflow/lessons.md`) | practised here; no new row |
| `linarith` cannot cancel a positive factor — use `le_of_mul_le_mul_left`/`mul_le_mul_of_nonneg_right`, and `nlinarith` with the summed inequality | engine (library fact, already in `lessons.md`) | reconfirmed, nothing new |

## 5. Would the amendment have been right *before* this run?

The engine issue: **yes**. It is a property of the probe generator, not of this run's mathematics —
it was already true in `2026-10-05-masa-drop-char` (whose local probe covered Q1, Q2, Q4, Q3) and in
the earlier multi-claim C-file runs, and it would have been right to record it there. It is recorded
now with the demonstration (one probe file, ten replicas of the last declaration, one cached
compile reused across four claims).

No workflow amendment is proposed. The teeth discipline that mattered here is already in
`workflow/lessons.md` from the previous run, and this run is its second clean application.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| — | nothing (no workflow-layer amendment; the one finding is engine-layer and goes to the issue ledger) | — |

## Deliberately not landed

| finding | why not |
|---|---|
| make the engine press one declaration per claim | engine layer: the party being judged by the channel may not rewrite it, and the change needs a fault-injected demonstration (`check_guards.py`) that belongs to the weekly job |
| formalise the MASA/projective reading of N2/N4 | needs the spectral dictionary (top eigenvector, simple eigenvalue) and the attainment of the tangential maximum; out of scope of the anchored question, stated as prose in the deliverable |
| a necessity counterpart to N3 (which interactions carry the domination) | that is the genericity item of the program, not of this question; named as open in the deliverable |

## For the weekly job

ISSUE-1 (engine: probe coverage) clusters with `2026-10-05-masa-drop-char` and the earlier
multi-claim runs of the C-file series. The ledger item from `2026-10-03-masa-onebody` (the missing
record for `ar-run-k1-uniqueness`) is still open. No ledger defect surfaced in this run: `open`,
`outputs`, `record`, `retro`, `close` and `index` all wrote on the first attempt.