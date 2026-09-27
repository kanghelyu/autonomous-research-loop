# Retrospective: run 2027-01-23-masa-adversary-k4-margin

- run closed: 2026-09-24 (lane K2, launched 21:31, landed 21:40)
- terminal state: SOLVED (4/4 claims verified at symbolic scope)
- written by: the lane runner (lane K2)
- written: 2026-09-24
- material read: `RECORD.md`, `ISSUES.md`, `claims.jsonl`, `review/SCOPE.md`, `review/REVIEW.md`,
  the artifact `K4M.json`, row (CK) of the note and the script of run `ar-run-masa-adversary-klocal-k3`

## 1. What the run established

Widening row (CK)'s `K = 3` box from `{0,1} x {1,2}` to `{0,1,2} x {1,2,3}` breaks its
cross-tabulation pattern: `(multi, rho > 0)` becomes **18** of 729 where (CK) found **0**. The attack
then localised the break: **all 18 are convention artifacts** — another attaining triple witnesses
`rho <= 0` at every one, and none has a positive margin at every attaining triple. The control
(coefficient off) still has zero non-positive margins, as (CK) reported.

**Would the claims answer the criterion as written before the claims existed?** Yes: the criterion
asked for the counts, the witnesses and the localisation, and each is carried by a claim, with the
three algebraic facts (vertex expansion, cleared margin, tie) decided by the independent symbolic
channel.

## 2. Where the workflow cost time

* Reading row (CK)'s own script (`k3_lib.py`, 132 lines) to reuse its declared conventions was the
  essential step and cost five minutes; inventing a convention would have made the comparison
  meaningless.
* The rest was routine: 11 minutes from launch to render, 0.8 s of battery. Fourth run in this window
  where the channel was declared before the freeze and all claims verified on the first battery.

## 3. What the run got wrong

1. **The first reading of `(multi, >0)` could have been reported as a refutation.** The tooth was
   written as "row (CK)'s pattern survives" and *fired false*; the run then asked the next question
   (does another attaining triple witness `rho <= 0`?) and found that it does at all 18. False verdict
   it would have produced: a refutation of the campaign's containment theorem, from a convention
   difference. The check that saved it is in the artifact (`n_multi_rho_gt0_at_every_maximiser = 0`).
2. **A drafting slip**: K4's statement first read "675 = 675 partitions the box" instead of
   "675 + 54 = 729"; corrected before the freeze. No false verdict.
3. **The box is one declared `K = 3` box.** Named in the claims' `gaps`.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| `(multi, rho>0) = 0` is convention-dependent and must be read with its convention | question | yes, ISSUE-1 (medium) |
| a tooth phrased as "the pattern survives" invites reporting its failure as a refutation before localising | workflow | no (this run's own review records the sequence) |
| the margin's three natural conventions coincide on some boxes and not others | question | no (already filed by this lane's `n=3` census run, claim M4) |

## 5. Would the amendment have been right *before* this run?

* "**Widen row (CK)'s box**" --- **yes**; it produced the contradiction the question predicted.
* "**Localise a contradiction before reporting it**" --- **yes**, and it is the difference between a
  convention artifact and a false refutation of a proved theorem. The check belongs in the artifact,
  not in the prose (it now is).
* "**Reuse the cited run's declared conventions rather than a plausible variant**" --- **yes**; it is
  why the comparison with (CK) is meaningful at all.

## Landed in this retrospective

ISSUE-1 (question, medium): the cross-tabulation counts are convention-dependent.
