# Retrospective: run 2026-10-08-masa-rh-graph

- run closed: 2026-09-22T23:15 (engine terminal SOLVED, ledger `closed`)
- terminal state: SOLVED
- written by: the orchestrator of the run (inline; no sub-agent dispatched)
- written: 2026-09-22
- material read: `ISSUES.md`, `RECORD.md`, decisions ledger, `progress.log`,
  `archive/failures.jsonl`, `claims.jsonl`, the deliverable

## 1. What the run established

The reduction's last open item — the genericity of the drop, i.e. hypothesis `(RH)` — is answered
**for the graph family the note's own theorems are about**, and by an elementary route: no
semi-algebraic thinness (Tarski–Seidenberg), no appeal to the coefficient set being small. The four
claims are kernel-verified in the first battery pass: the vertex bound (P1), the finite sign-orbit
maximiser set with the margins *derived* from strictness (P2), the deviation bound with explicit
margins and constant (P3), and the positive drop modulus at the vertex point (P4). The exception set
is identified exactly — vertex ties and vanishing margins, a finite union of hyperplanes — and the
two numeric teeth exhibit the failure when either is dropped.

**Would the claims answer the criterion as written before they existed?** Yes. Criterion stamp
`4928b1ac98f5ebde` names P1–P4, the three Lean channels and a numeric channel with two teeth; all
four claims passed kernel scope in the first pass, the artifact is recorded with provenance, and the
discharge lists all four ids.

## 2. Where the workflow cost time

* Prototype first, decisive again: **~30 local compile rounds** before the engine saw the file. The
  real cost centres were (i) the two edge-to-site collection identities, which Mathlib does not have
  for a symmetric index condition and which needed a two-point-support lemma plus careful
  `Finset.sum_comm` bookkeeping; (ii) the P4 compactness step, where an early draft assumed the
  ambient space compact — it is `ι → ℝ × ℝ`, which is not — and the repair moved compactness onto
  the product of disks; (iii) the deprecations (`if_pos` → `ite_eq_left`, `continuous_finset_sum` →
  `continuous_finsetSum`, `Set.mem_setOf_eq` → `Set.mem_ofPred_eq`) and the zero-warning goal, which
  cost a further pass but removed a class of future noise. Zero repair rounds inside the battery;
  engine chain 79 minutes wall-clock from `ar init` to terminal, of which the engine itself took
  ~5 minutes and the rest was prototype and documentation.
* The weak-probe pre-check (all four claims, locally) again paid for itself: the engine presses only
  the **last** declaration, so without the local pass three of the four claims would have had no
  independent triviality check in this run.
* No phase produced nothing; the ledger steps were mechanical.

## 3. What the run got wrong

* **First P4 draft took the margins as a hypothesis** (mirroring the note's formulation of P2, which
  lists margins *and* strictness). That would have produced a **weaker claim than the note intends**
  — the margins are a consequence of strictness, through the single-flip identities, and assuming
  them would have left the note's own hypothesis unnecessarily strengthened. Caught while writing the
  claim's `gaps` (the wording "every margin is positive" was in the question text, but the question
  also says the maximiser is unique and strict), fixed by proving `Vfun_insert_add`/`Vfun_erase_add`
  and deriving the margins; the false verdict it would have produced is *"P4 is proved for a strictly
  smaller hypothesis class than the note's, silently"*.
* **The numeric channel's teeth E2 originally ran with a *rounded* margin**, so the segment points
  were only approximately maximising. That would have produced the false verdict *"the zero-margin
  degeneracy is demonstrated"* while actually demonstrating an epsilon-ball of it. Rebuilt with the
  margin exactly zero by construction (`b_1 = A_1(S*)` to machine precision) and checked at tolerance
  1e-9; all four segment points are maximising to that tolerance.
* **One near-miss in the P3 case analysis**: the first reading of the "both ends outside" edge
  assumed the factor `1 - z_r^2 z_s^2` could be bounded by `-(D_r + D_s)`; the correct bound is
  `-D_r D_s >= -(sum D)^2`, and using the first form would have **over-counted** the quadratic
  correction on the safe side but broken the collection step. Caught by the collection identity not
  closing; the fix is the `-(sum D)^2` remainder, which is what the claim states.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| engine weak probe presses only the last declaration (so a multi-claim run gets one probe target) | engine | no — already ISSUE-1 from run 17, scheduled for the weekly job |
| the four registered claim statements lose the ambient binders (`{ι κ : Type*} [Fintype ι] ...`) because the declarations sit in the helpers' section; the extractor reads source text | engine | recorded as ISSUE-1 of this run; not landed (the claims are frozen) — the workable authoring shape is in `workflow/lessons.md` |
| deprecations in the Lean channel surface as warnings, not failures, so a run can pass with a deprecated artifact | engine (lean channel) | no — recorded here; only a lint option would catch it, and the artifact is clean anyway |
| the anchored question's P2 wording lists margins as a hypothesis while strictness implies them | question | yes — stated in SCOPE/HYPOTHESIS and in the claim's `gaps` |
| hidden "ambient space compact" assumption in compactness arguments | brief (prototype discipline) | yes — in EXECUTE's repair history, as a warning for later runs |

## 5. Would the amendment have been right *before* this run?

* The engine weak-probe limitation: **yes** — run 17 already hit it, and the local per-claim
  pre-check is the workaround; the engine fix belongs to the weekly job.
* Warning-level deprecations as channel failures: **no** — a warning is not a wrong statement, and
  making the channel stricter would fail honest artifacts on unrelated Mathlib churn. Recorded only.
* The margin-wording clarification: **yes** — it is a property of the anchored text, not of this
  run, and it changes what a reader would demand of a proof.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `review/SCOPE.md` | the boundary decisions of the run (fields strictly positive, constant `2 sum c`, existential modulus) | run 19 |
| `review/EXECUTE.md` | repair history: compactness on the disks, deprecations, the collection identities | run 19 |
| `review/REVIEW.md` | the six break attempts and their outcomes | run 19 |
| `ARL/workflow/lessons.md` | three entries: "an ambient space that only *looks* compact"; "derive the margins from strictness"; "self-contained registered declarations have a lower bound: user definitions that call each other" | run 19 |

## Deliberately not landed

| finding | why not |
|---|---|
| engine-side weak-probe fix | engine edits from a run are forbidden; ISSUE-1 already carries it |
| making the Lean channel fail on warnings | would turn Mathlib churn into false negatives |

## For the weekly job

Cluster with ISSUE-1 (weak probes press only the last file declaration; engine layer) — run 19
again needed the local per-claim pre-check. Second item: the ledgers' run ids are dated
`2026-10-xx` while the host clock reads `2026-09-22`; harmless but confusing for the weekly review
(workflow/ledger layer, cosmetic).