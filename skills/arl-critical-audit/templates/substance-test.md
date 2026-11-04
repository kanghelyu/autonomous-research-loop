# Substance test — filled at SCOPE, hashed with the criterion freeze

Paste this block into `anchor.json` at `SCOPE`, in the same write as the sharpened question and the
criterion. It is hashed with the freeze, so it cannot be fitted to what the run turns out to show,
and it is printed beside the result so a reader can disagree with it exactly as they can with the
criterion.

> The apparatus answers *"is it true?"*. It never answers *"is it worth being true?"*.
> A run that verifies a trivial, special-case or repackaged question to the end is a run that has
> proved nothing and reported `SOLVED`.

---

## The anchored criterion

- **Question, verbatim** (copied at `ar init`; do not retype):
  > …

- **Sharpened question** (what would count as an answer, to a reader who asks nobody):
  > …

- **Operational criterion** (name what must be exhibited: a proof, a counterexample, a table with a
  stated precision, a compiled Lean file — and say which of those counts):
  > …

- **Evidence level** (`kernel` / `symbolic` / `finite`) and why this one, chosen **before** knowing
  what the run will find:
  > …

## S1 — Non-triviality

*One sentence. What is the observer's conclusion that would be surprising to a competent reader who
has not seen this run? If the honest answer is "none", stop here and rewrite the question.*

> …

## S2 — Depth

*One sentence. What is the mechanism, not the instance? A computation that establishes the objects
are computable is not depth; the depth is in why the answer is forced — or in why it cannot be.*

> …

## S3 — Completeness

*One sentence naming what is closed and what is left open, and whether the restriction is the honest
kind (the case where the problem separates) or a boundary presented as generality.*

> …

## S4 — Consequence

*One sentence. If this is true, what changes for someone else — a later theorem, an obstruction
someone can reuse, a question that is now closed or now pointless? If nothing changes, say so.*

> …

## The class, if the claim is a negative one

*Mandatory for any "X does not / cannot / is not determined by" claim.* A negative thesis needs a
**defined class** of objects and a proof of impossibility inside it. If the class is not defined, the
claim is not yet a claim — write that here rather than discovering it at review time.

- The class of candidate objects the impossibility is asserted over:
  > …
- Either the exclusion proof, or the honest fallback (state the claim over the objects actually
  treated and drop the wider reading):
  > …

## Failure modes that would make a "yes" meaningless

At least three. For each: how it would show up in the artifacts, and which check would catch it.
**A criterion that cannot fail is not a criterion.**

| # | failure mode | how it shows up in the artifacts | which check catches it |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |

## Aiming statement

*One sentence naming the sentence of the target this run is aimed at. Required, because the
alternative is a run aimed at closing a residue of an earlier table.*

> …

## Assumptions taken instead of asking

| # | the question I would have asked | the default taken | risk if wrong | how it would be noticed |
|---|---|---|---|---|
| D1 | | | | |
