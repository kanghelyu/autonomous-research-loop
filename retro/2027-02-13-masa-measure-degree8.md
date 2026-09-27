# Retrospective: run 2027-02-13-masa-measure-degree8

- run closed: 2026-09-24 (lane K2, launched 21:03, landed 21:19)
- terminal state: SOLVED (4/4 claims verified at symbolic scope)
- written by: the lane runner (lane K2)
- written: 2026-09-24
- material read: `RECORD.md`, `OUTPUTS.md`, `claims.jsonl`, `review/SCOPE.md`, `review/REVIEW.md`,
  the artifact `M8.json`, rows (CZ)/(DV) of the note

## 1. What the run established

Row (DV)'s degree-8 obstruction is now an exact object rather than an assertion: the measure's minimal
polynomial is written down and is irreducible over `Q`; the resolver cubic of the quartic has exactly
one rational root and `disc(f)` is not a square, so `Gal(f) = D_4`; the difference's field is a
**quartic** extension of `Q(sqrt 2)` with an explicit defining polynomial; and the obstruction holds on
**all twelve** declared boxes across the three measure regimes, so it belongs to the cone pair rather
than to the declared box. No claim was widened and no issue was filed --- no defect was found.

**Would the claims answer the criterion as written before the claims existed?** Yes. Each of the four
questions the criterion names is answered by a claim, and every headline statement is a polynomial
identity decided by the independent symbolic channel rather than by the script that produced it.

## 2. Where the workflow cost time

* The **design reconnaissance** was the whole cost and the whole benefit: the first candidate identity
  (`disc_g(Phi) = 2^18 Delta`, from the previous run's family) and the first guess about `t_1 t_2 = 1`
  were both **wrong**, and discovering that before the freeze is what made the run's headline the
  three-regime formula and the quartic-extension statement instead of a defect.
* The run itself: SCOPE..EXECUTE 8 minutes, battery 0.5 seconds, REVIEW..render 2 minutes. The
  `sympy` channel was declared in `mkclaims.py` *before* the freeze, so all four claims verified at
  `symbolic` on the first battery --- the third run in this window where that ordering is what makes
  the difference.

## 3. What the run got wrong

1. **The first draft of the measure-regime classification was wrong** in the sense that it was
   assumed rather than derived (the boundary cases were checked afterwards against `M2`/`M3` at
   `b = t_1 a` and `b = t_2 a` and agreed). False verdict it could have produced: a wrong regime
   formula for the boxes on a boundary. Not landed as an ISSUE: the defect was in this run's draft and
   was fixed before the artifact existed.
2. **`N4`'s independent channel is thin.** Its `sympy` identity is the arithmetic partition
   `12 - 12 = 0`, not an independent recomputation of the twelve degrees; the claim's `gaps` say so.
   The stronger channel would have been `independent_recompute`, which needs a closed form for the
   degree that does not exist. Layer: **brief** (the same channel-scarcity that cost the `n=3` census
   run its claims), not landed: the workaround is already the campaign's practice.
3. **Item 4 is answered on a declared family, not for all `(a,b)`.** Mitigation: the tall regime has a
   proof and it is reported as an argument; the `gaps` say exactly which part is evidence. Layer:
   **question** (the frozen question asks for "every box" and a finite family cannot deliver it), not
   landed as an ISSUE because the run names the boundary instead of rounding up.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| a census-style claim has no closed form, so its only independent channel is a consistency identity | brief | no (already known; see the `n=3` census run's ISSUE-1) |
| "every box" is not decidable by a finite family | question | no (the run answers for the tall regime by argument and for the rest by twelve boxes) |
| the frozen question names `Q(sqrt 2)` while row (DV)'s obstruction is stated against `Q(sqrt 1201)` | brief | no (both are answered; `8 > 2` settles the row's statement) |

## 5. Would the amendment have been right *before* this run?

* "**Do the algebra reconnaissance before writing the claims**" --- **yes**; it is what turned a
  plausible-but-false identity into the correct three-regime statement.
* "**Declare the channel before the freeze**" --- **yes**; third confirmation in this window.
* "**Answer 'every box' with a named family plus one proof**" --- **yes**, and it is the honest shape:
  a finite family is evidence, an affine-substitution argument is a proof, and the two are labelled
  differently in the review.

## Landed in this retrospective

No issue. The run's findings are positive (the obstruction is cone-pair-wide) and its boundaries are
recorded in `review/SCOPE.md` and in each claim's `gaps`.
