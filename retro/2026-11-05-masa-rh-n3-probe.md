# Retrospective: run 2026-11-05-masa-rh-n3-probe

- run closed: 2026-09-23
- terminal state: SOLVED
- written by: the run's own agent (R48, dispatched by the orchestrator)
- written: 2026-09-23
- material read: `ISSUES.md`, `RECORD.md`, `decisions.md`, `progress.log`,
  `archive/failures.jsonl`, `claims.jsonl`, the three artifacts and the deliverable

## 1. What the run established

At `n = 3` a member of the one-bond rank-one-coupling family with **nonzero coupling and
nonzero fields** exists whose maximiser set on `(RP^2)^3` is positive-dimensional (four
circles) and whose maximisers are degenerate --- the first exact member of the failure locus
of `op:RH` at `n = 3` outside the two loci the plan names (`c = 0`, a zero field) --- with an
exact certificate (the identity `3 - F = (1-a-b) + (1-m)(1+b) + (1-d)`, the four-circle
maximiser set, the diagonal Hessian `0,-2,-2,-2,-2,-2`, and a failing `eq:drop`). The
exhaustive decision over the declared 186624-member axis-aligned box splits it exactly into
`41472` positive-dimensional members (a coefficient tie at one site, the graph family's
vanishing margin) and `145152` finite, non-degenerate ones.

**Would the claims answer the criterion as written before they existed?** Yes, and by the
plan's own dichotomy: the criterion asked for an exact `Q`-enumeration over a declared bounded
box that either exhibits a witness with an exact certificate of positive-dimensionality or
degeneracy, or comes out `EXHAUSTED`. The run took the witness branch of that dichotomy, and
the box's declared bound (the 186624 members and the axis-aligned restriction) is stated in
the claim, the artifact and the ISSUE ledger. What the run does **not** answer, and does not
claim to, is the plan's background hope that the box would be empty: an `EXHAUSTED` outcome
would have been evidence *for* `(RH)` at `n = 3`, and the outcome is the opposite.

## 2. Where the workflow cost time

* **EXECUTE, the probe path.** The probe branch of the box script enumerates 944784 members
  and takes ~19 s against ~3.5 s for the base box, so the battery's three executions of the
  script (two reruns plus the probe) cost ~26 s against ~7 s. Not a defect, but it is where
  the wall clock went; a cheaper probe (a single added shell of the coupling only) would have
  sufficed to satisfy `probe_sensitivity`.
* **No phase was entered twice and no gate was closed twice**; the whole run took
  ~24 minutes of a 240-minute budget, of which the wall clock was dominated by the two box
  sweeps (6 runs of the script in total).
* One repair cost real time and is worth naming: the first Hessian construction added a
  cross-term block between the two coupled sites, which is wrong --- the coupling contributes
  no `t_p t_q` term because each of its two factors is even in its own parameter to first
  order --- and it turned 62208 finite members into apparent degeneracies. It was caught by
  the script's own recomputation from the sphere parametrisation, which is exactly what that
  check is for.

## 3. What the run got wrong

* **A wrong Hessian, caught by a tooth** (above). The false verdict it would have produced:
  "21552 of the box's finite members have degenerate maximisers too", i.e. a much larger
  failure locus than the tie locus, contradicted by the exact coefficient comparison.
* **Nothing else was landed as wrong.** No claim was refuted, no artifact had to be rebuilt,
  and no criterion moved after the freeze.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| the box is axis-aligned and integer; non-axis directions are outside the exact decision | question | ISSUE-1 (recorded) |
| the coefficient Hessian vs the parametrisation is checked on 373 of 145152 members | workflow | ISSUE-2 (recorded) |
| the lattice check of the vertex reduction is a lower bound, not a proof | workflow | ISSUE-3 (recorded) |
| the probe branch of the box script sweeps a box 5x the base one | workflow | not recorded separately: it costs seconds and the probe is meant to move the box |

## 5. Would the amendment have been right *before* this run?

* *"declare the box's axis-aligned restriction in the criterion"* --- **yes**: the plan's
  criterion says "small integer data", and the restriction that makes the decision exact was
  visible before the run started (the vertex reduction needs affineness in each site's block).
* *"run the parametrisation recomputation on every member"* --- **yes**, and it is nearly
  free; the sampler was chosen before the cost of the check was known. It is left in the issue
  ledger because changing it now would move a frozen artifact.
* *"add a general integer box"* --- **no**: that is a new run with a different method
  (elimination of the critical-point system over `Q`), not an amendment to this one.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| --- | nothing: no engine or workflow file was changed by this run | --- |

## Deliberately not landed

| finding | why not |
|---|---|
| a cheaper probe branch | the artifact is frozen and the probe already satisfies the channel |
| the parametrisation check on every member | would move a frozen artifact; ISSUE-2 records it |

## For the weekly job

Cluster `2026-11-05-masa-rh-n3-probe` ISSUE-1 (`question`) with R47's work on the failure
locus of the one-bond family, and ISSUE-2/ISSUE-3 (`workflow`) with the rest of the wave's
sampled-check findings. The `question` item is the one the orchestrator should weigh when it
writes the `op:RH` paragraph: the failure locus at `n = 3` is **not** confined to `c = 0` and
a zero field, so the note's sentence about the known degenerate loci should name the
coefficient tie as well.