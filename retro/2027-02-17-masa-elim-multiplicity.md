# Retrospective: run 2027-02-17-masa-elim-multiplicity

- run closed: 2026-09-24 (lane K2, runner session)
- terminal state: PARTIAL
- written by: the lane runner (lane K2), under the 8-hour window's cascade-lite
- written: 2026-09-24
- material read: `ISSUES.md`, `RECORD.md`, `claims.jsonl`, `dispatch.jsonl`,
  `literature.jsonl`, `progress.log`, `progress-lane.log`, the artifact `ELIM.json`,
  `review/REVIEW.md`, the deliverable

## 1. What the run established

The eliminant of row (DQ), `Phi = g^3 - 8(T^2-2D)g^2 + 64(D^2-2TE)g - 512E^2`, has branch
discriminant `disc_g(Phi) = 2^18 (D*T - E)^2 Delta(T,D,E)` --- **not** `2^18 Delta`. Its branch locus
is therefore `{Delta = 0} union {D*T = E}`: row (DB)/(DO)'s crossing cone, plus a component the
eliminant carries on its own, because its roots are `8 s_i^2` and `s_i = -s_j` with `s_i != s_j`
already doubles a root. The triple-root curve `{D = T^2/3, E = T^3/27}` is strictly inside the
`{Delta = 0}` component and is not inside `{D*T = E}`. On the declared box the multiplicity patterns
are `1320 / 54 / 3` and `36` of the `45` points of `{D*T = E}` have `Delta != 0`, which is what makes
the second component a *new* object rather than a re-reading.

**Would the claims answer the criterion as written before the claims existed?** Yes for the branch
locus and the comparison --- that is E1--E4, and E2--E4 carry it as `verified` claims. **Partly for
the census**: E5's counts are exactly the counts in the criterion, but E5's battery verdict is
`failed` (engine defect, §3), so the criterion is discharged only by E2--E4 and the record says so
rather than rounding up.

## 2. Where the workflow cost time

* SCOPE and LITERATURE were cheap (one pass each, inline).
* The **claim design** cost the most, and productively: the first candidate identity
  `disc_g(Phi) = 2^18 Delta` turned out to be **false** (residual
  `-262144 (DT-E-1)(DT-E+1)(... )`), and detecting that before the freeze is what made the run's
  headline result the factorisation `(D*T-E)^2 Delta` instead of a defect.
* VERIFY cost nothing after the design (one battery run, 0.2 min); the two FAILs were diagnosed by
  reproducing the channel's arithmetic by hand, not by re-running the battery.

## 3. What the run got wrong

1. **A free variable named `E` in a symbolic claim.** `build_locals` does
   `local.update(SYM_NAMESPACE)` *after* declaring the free symbols, and `SYM_NAMESPACE` has
   `"E": sp.E`. False verdict produced: `E1` and `E5` are recorded `failed` even though the identity
   `disc_g(Phi) = 2^18 (D*T-E)^2 Delta` is true (clean-symbol check) and the artifact's per-row tooth
   confirms it on all `1377` rows. The second, worse effect is a **soundness hole**: `symbolic_identity`
   can PASS a false identity whenever the residual is divisible by `(E - e)`. Layer: **engine**.
   LANDED as ISSUE-1 with the reproduction.
2. **The box in `review/SCOPE.md` was declared as `0<=T<=8, 0<=D<=16, 0<=E<=8` while the designed
   witnesses `(2,1,2,-8)` and `(3,3,1,8)` sit inside it but the walkthrough of "which interesting
   points are inside" listed `(6,12,8)` as `E = 8` "already outside on E" in one draft --- a drafting
   slip, corrected before the freeze; false verdict it would have produced: a box claim contradicted by
   its own census. Layer: **workflow** (drafting discipline), no ledger entry needed.
3. **Two roles in EXECUTE**: the first `ar gate G3` refused because `arl-formalizer` had no dispatch
   record; recording it inline *with the reason* ("no Lean statement is claimed") was the intended
   path. False verdict it would have produced: none (the gate refused), but it cost one round.
   Layer: **brief** (the recipe does not say the formalizer must be recorded even when no Lean is
   claimed). Not landed: the campaign's own runs already do it.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| `SYM_NAMESPACE` clobbers free variables named `E`; recompute FAILs are false; `symbolic_identity` can PASS a false identity | engine | yes, ISSUE-1 |
| recipe omits that the formalizer must be recorded inline even when no Lean statement is claimed | brief | no (cheap to do, the campaign already does it) |
| a census claim needs its independent channel declared **in mkclaims.py before the freeze**; declaring it later is refused by the freeze guard | brief | no (already the pitfall the lane carried in from the `n=3` census run) |

## 5. Would the amendment have been right *before* this run?

* "Rename free variables away from `SYM_NAMESPACE` keys, or make `build_locals` apply the declared
  symbols last" --- **yes**, and it costs nothing: the defect is independent of this question and
  would have prevented both FAILs.
* "Declare the channel before the freeze" --- **yes**; this run did it, which is why `E2`--`E4`
  verified at all, and the lane's `n=3` census run (the one that could not close) is the negative
  evidence for it.
* "Put the census counts in the claim only after they are produced" --- **no amendment**: that is
  what happened, and it is what the campaign already does.

## Landed in this retrospective

ISSUE-1 (engine, high): free variable named `E` parsed as Euler's number.
