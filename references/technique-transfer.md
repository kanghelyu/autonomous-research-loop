# Technique transfer: borrowing a published proof method

Use this policy when a route stalls on a special case, or when a general attempt fails for a
reason that looks structural. Prior art for a claim is decided by the targeted pass in
[the unit workflow](unit-workflow.md); novelty versus verification stays with the literature role.
This file owns a different decision: which published **method** can decide the remaining
implication, and what must be proved here before it can be used.

## Trigger and bound

Dispatch one transfer pass when either condition holds:

- two genuinely distinct attempts on the same route failed, the same threshold as the difficulty
  rule in [autonomous execution](autonomous-execution.md);
- a special case has consumed two rounds without a new implication and the family trigger in
  [generalization](generalization.md) has fired.

One pass per stalled route: a bounded search, not a standing literature loop. If it returns nothing
usable, record the searched range and the search level, then change the route or park it.

## What the pass returns

A technique table, not a reading list. For each candidate source:

| Field | Content |
|---|---|
| Technique | the method as the source states it, in its own terms |
| Hypotheses | verbatim; "under mild assumptions" is not a hypothesis |
| Mapping | the objects here that correspond to the source's objects, with the correspondence stated |
| Broken step | which hypothesis or identification fails under that mapping |
| Remaining interface | the single implication we would still have to prove to instantiate the method |
| Adaptation test | one case that distinguishes a real transfer from a superficial resemblance |

Each row answers "what would we have to prove to use this here?", and the answer is a named
implication, not "adapt the argument".

## Two outcomes

- **The general result is already in the source.** The route becomes a citation route: verify the
  exact hypotheses against our objects and cite. Do not reprove a known theorem and do not present
  an instance as independent evidence for it.
- **Only the method transfers.** The source is an input to a new proof: the mapping and the
  remaining interface are ours, recorded with the source binding, and the borrowed step carries
  the source's hypotheses visibly in the proof.

## Guards

- Never cite a source whose hypotheses are not satisfied; the method being standard is not a
  hypothesis check.
- Never import a method through a reduction without the reduction's own teeth test: a nearby case
  in which the reduction genuinely fails.
- A transferred proof is reviewed by a nonproducer at the final pinned source revisions
  ([evidence rules](evidence-rules.md)); the literature pass does not certify its own transfer.
- Record the source identifier, version or date and the search limits; an unsuccessful transfer is
  as dated as a successful one.

## Recording

During an engine run the pass is a phase's literature entry, not a new instrument:

    ar lit --phase <PHASE> --claim <id> --scope "technique transfer for <implication>" --file review/<f>

At `EXECUTE` this also satisfies that phase's required targeted pass. Its table goes under
`review/`, and the adopted technique, source binding and remaining interface are one entry in the
shared round record and the route card. No new ledger, gate or plan.
