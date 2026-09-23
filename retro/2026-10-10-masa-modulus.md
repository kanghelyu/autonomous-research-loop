# Retrospective: run 2026-10-10-masa-modulus

- run closed: 2026-09-23T08:20 (engine terminal SOLVED, ledger `closed`)
- terminal state: SOLVED
- written by: the orchestrator of the run (inline; no sub-agent dispatched)
- written: 2026-09-23
- material read: `ISSUES.md`, `RECORD.md`, decisions ledger, `progress.log`,
  `archive/failures.jsonl`, `claims.jsonl`, the deliverable

## 1. What the run established

The drop modulus at the vertex point of the graph model is now **explicit**. M1 is the
multilinear-to-vertex bound with a **parameter** ceiling — run 19's `H_le_vertex` bounds by the best
vertex *value*, which is a specific number, and the face versions need a parameter because their
ceiling is strictly below it. M2 and M3 are M1's two instantiations: the face with no `z`-mass at a
site of the maximiser, and the cube function with one field removed for a site outside it; in both,
the ceiling drops by exactly the vertex gap. M4 is the sharpness ceiling: any admissible modulus is
bounded by the smallest vertex-gap-to-symmetric-difference ratio. M5 is the modulus at a site of the
maximiser, with no compactness argument and no feasible-set minimisation.

**Would the claims answer the criterion as written before they existed?** Yes. Criterion stamp
`b9da0f16ce1bb5d0` names M1–M5, the three Lean channels, and a numeric channel with teeth; all five
passed at kernel scope, the artifact exists with three teeth that fire, and the discharge lists all
five ids. The one thing the criterion asked for and the run reports rather than claims is the ratio
of the general statement — see §3.

## 2. Where the workflow cost time

* **The Lean work dominated, and most of it was not mathematics.** The mathematics was settled before
  the first compile: the parameter-ceiling bound, the two faces, the sharpness ratio, and the
  peeling at a site of the maximiser. What consumed the time was the *encoding*: affineness lemmas
  whose goals Lean would not beta-reduce, `ring` unfolding a definition and then failing on the sums
  it exposed, `rw` rewriting only the first of two syntactically distinct `Function.update_self`
  occurrences, and a face-restricted instantiation of the cube bound that had to be restated in
  beta-reduced form. Roughly thirty compile rounds, of which perhaps five were mathematical.
* **The scope had to be narrowed mid-run, before the run existed.** The general statement
  (`drop >= c0 * total displacement`) was attempted first, with the outside site peeled in `x`. The
  obstruction is real and is recorded: the aligned face `x_j = 1` is outside the cube whenever
  `z_j > 0`, so neither `cube_max` nor M1 bounds it. The claim set was narrowed to the sites of the
  maximiser *before* the criterion was written, so the criterion is honest rather than fitted.
* **A cheap lesson paid off twice**: writing the claim signatures on one line and pre-running the
  engine's own `extract_statement` before registration. Zero repair rounds inside the battery.
* Engine chain: 2.9 minutes, all five claims first pass.

## 3. What the run got wrong

1. **The first numeric channel was mis-designed in two places and would have reported the wrong
   thing.** Its sharpness check compared `delta / (gap / |S xor T|)` — a quantity that is at most one
   by construction — so it could never pass, and its teeth were *sampled* rather than *constructed*,
   so they never fired (both counts zero). The false verdict it would have produced: *"the run's own
   numeric channel contradicts its sharpness claim"*, and, worse, *"the checks have teeth"* when the
   teeth had never been exercised. Rebuilt: the sharpness check now verifies the **vertex-point
   identity** (drop equals the gap, displacement equals the symmetric difference, to 1e-15) and then
   compares the empirical modulus against the sharp ratio; the three teeth are constructed
   (`4u(1-u)` for M1, and a `delta` exceeding the true gap for M2 and M3) and each reports a genuine
   violation.
2. **`M3`'s `hγ` hypothesis is not a hypothesis at all.** `delta <= b j` is *automatic* for the
   minimum gap, because the single-flip gap at `j` is `b_j - A_j(S) <= b_j` with `A_j >= 0`. It is
   carried as a hypothesis so M3 does not depend on strictness, and that is stated — but a first
   draft of the teeth tried to break it by search and found nothing, which is how the redundancy
   surfaced. The false verdict it would have produced: *"the field dominance is a genuine
   restriction"*.
3. **`hδ0 : 0 <= δ` in M5** is likewise automatic for the minimum gap of a strict maximiser, and is
   carried for the same reason. Recorded in the claim's `gaps`.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| the aligned face in the `x`-peeling leaves the cube, so the parameter-ceiling bound does not apply to it | question | yes — the run's ISSUE-1, the claim's `gaps`, `review/REVIEW.md`, and the deliverable |
| the engine's weak-tactic generator replicates only the last declaration | engine | no — already ISSUE-2 of run 20; the local per-claim probe is now a hard rule in `WORKFLOW.md` and was followed here |
| the criteria freeze hashes `script`/`artifact`/`counterexample_search`, so the channel spec is decided at HYPOTHESIS | workflow | landed by run 20; followed here (no per-claim numeric channel, run-level artifact instead) |
| `ring` unfolds reducible definitions and then fails on the sums it exposes; abstract the atoms first | brief (prototype discipline) | yes — `workflow/lessons.md` |
| a numeric channel's teeth must be *constructed*, not sampled | brief | yes — already in `workflow/lessons.md` from run 17; this run is a second instance |

## 5. Would the amendment have been right *before* this run?

* **"Construct the teeth, do not sample them"**: **yes** — run 17 recorded it, run 19 followed it, and
  this run's first draft ignored it and produced two zero counts. A rule that is written down and then
  not followed is the finding worth landing again.
* **"Abstract the atoms before `ring`"**: **yes** — it is a property of the tactic, not of this
  question, and it cost several compile rounds here.
* **The x-peeling obstruction**: **no amendment** — it is a hard question, recorded as ISSUE-1 and in
  the claim's `gaps`. It stays open.
* **M3's `hγ` and M5's `hδ0` as redundant hypotheses**: **no amendment** — they are honest
  conveniences that keep M1–M3 independent of strictness, and they are documented.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `workflow/lessons.md` | two entries: "`ring` unfolds reducible definitions — abstract the atoms first"; "a numeric channel's teeth are constructed, not sampled (second instance)" | run 21 |
| `review/SCOPE.md`, `review/HYPOTHESIS.md`, `review/EXECUTE.md`, `review/REVIEW.md` | the run's boundary decisions, the hypothesis audit, the artifact inventory, the six break attempts and the scope-keeper audit | run 21 |

## Deliberately not landed

| finding | why not |
|---|---|
| engine-side weak-probe fix | engine edit; ISSUE-2 of run 20 carries it |
| a workflow rule about peeling inside the feasible set | that is mathematics, not workflow |

## For the weekly job

Cluster with run 20's ISSUE-2 (the weak-tactic generator presses only the last declaration; engine
layer). New here: nothing engine-layer — the run's single issue is a question-layer obstruction, so
the weekly job has no action on it beyond noting that the general modulus remains open with a named
obstruction.
