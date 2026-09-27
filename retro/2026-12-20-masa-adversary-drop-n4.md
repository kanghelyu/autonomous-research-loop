## 1. What the run established

At n = 4 the declared box (two non-regular trees, rank-one Pauli couplings, axis fields;
8 889 264 data per graph) splits into 3 497 904 (star) and 3 663 792 (path) data whose
maximiser set is positive-dimensional, i.e. c_adm(x) = 0 with an explicit second maximiser
y and integer margin sum_i t_i >= 1, versus 5 391 360 / 5 225 472 data with a unique
maximiser. Yes: the criterion as frozen asked for the box, the exact counts and every
witness with its exact margin, and all three were produced before the claims were written.
One honest limit: the criterion also asks for "the largest c attained at each" datum on the
unique stratum, and there the run delivers the pool constant 1/4 as evidence over a declared
axis pool, not over (RP^2)^4 -- that part is not decided by this run.

## 2. Where the workflow cost time

* EXECUTE: the first probe box (magnitudes {1,2,3}, coefficients {1,2,3}, both graphs) blew
  the 600 s probe channel; the probe branch had to be narrowed to diagonal couplings on the
  star only, and both artifacts re-run (the non-probe sha was unchanged, which is the point
  of the re-run). ~25 min.
* VERIFY: each determinism channel costs two full 8.9M-datum re-runs (~275 s each) per claim,
  and four claims share two artifacts, so the battery ran ~45 min of pure re-execution. If a
  claim set reuses one artifact, the battery should re-run it once, not twice per claim.
* REVIEW/PAPER: two gates (G5, G6) were refused first because the phase's roles were not
  declared inline; the work had been done inline and the declaration was the missing part.

## 3. What the run got wrong

* Two writers worked the same lane; the companion n = 3 run was closed SOLVED by another
  writer while this lane's predecessor was still writing to it. Its min_i rho_i tally differs
  from this lane's by exactly 108 in both entries (247 698/15 471 vs 247 590/15 579) while both
  agree on 59 022 drop failures. False verdict it would have produced: a rho-stratum count
  entering the note that depends on which convention was used for min_i rho_i when the
  maximiser set is a union of faces. Unlanded; it needs the two scripts read side by side.
* The first sympy closed form (27-term Max) timed out at ~170x the budget. False verdict it
  would have produced: `independent_recompute` SKIP, i.e. a census that looked verified while
  its closed form was never checked. Fixed by compact elimination forms, re-validated on all
  531 441 n=3 and 60 000 n=4 points.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| determinism re-executes the same artifact once per claim | engine | no |
| probe box must be sized against the channel timeout, not the census | workflow | yes (probe branch narrowed) |
| two writers on one lane, no lock on the run directory | workflow | no |
| min_i rho_i convention for union-of-faces maximisers | question | no |
| rank-one Pauli sub-box is a shrink, not the frozen box | brief | yes (declared in SCOPE) |

## 5. Would the amendment have been right *before* this run?

* "Re-run a shared artifact once per battery, not once per claim": yes. The cost is visible in
  every multi-claim census, not only this one.
* "Claim a queue entry before touching the run directory": yes; the collision was predictable.
* "Narrow the probe branch": no -- it is fitted to this box's size and stays in the issue ledger.

## Landed in this retrospective

Probe-branch sizing and the declared sub-box deviation are recorded in SCOPE.md; the
determinism cost, the lane collision and the rho convention are left as issues for the
orchestrator.
