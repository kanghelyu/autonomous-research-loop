# Generalization: from local results to the general case

Use this policy when results accumulate in one family, or when the next task would add another
member of a family already in hand. A campaign's explicit difficulty matrix still takes precedence
where it names the same transition. Acceptance of any resulting claim stays with
[evidence rules](evidence-rules.md); frontier priority with
[contribution delivery](contribution-delivery.md); route construction with
[research planning](research-planning.md). This file owns one decision: when work must move from
instances to the general statement, and what that move requires.

## Family and general target

A **family** is a set of results with the same statement form whose objects differ in one
parameter (dimension, `n`, rank, graph or model class, coupling, a named hypothesis) or in the
choice of one object. A **general target** is the statement obtained by quantifying over that
parameter or class, with every hypothesis stated. Adding a member to a family widens no
quantifier and proves no general statement.

## Triggers

These triggers concern work selection and hypothesis formation. None promotes evidence: `k`
verified instances never establish their general statement.

| Trigger | Condition | Required action |
|---|---|---|
| T1 pattern | Three accepted results in one family, or two at consecutive parameter values, and no general candidate stated | State one general candidate: quantifiers, class, hypotheses, the varying parameter and the strongest grade the evidence could reach. It enters the plan as an OPEN route, never as a verified claim. |
| T2 test | A general candidate exists | Give it a falsifier with teeth (a nearby false general statement, or a family member outside the tested range) and one decisive test. A further same-shape instance is not admitted without that test. |
| T3 escalation | The candidate survives its first test, or its failure is local | Open one general-attempt route card: first missing implication, primary method, a genuinely different fallback, acceptance and a failure outcome. It outranks further instances of the same family. |
| T4 obstruction | Two genuinely distinct general attempts fail | Record the exact obstruction (undischargeable hypothesis, mechanism that does not extend, boundary counterexample) and apply [technique transfer](technique-transfer.md) before a third attempt. |

The thresholds are low on purpose. The failure this policy prevents is a long campaign of honest
instances that never asks the general question. Scope is not widened here: under a deliberately
narrow request the candidate is recorded as a named residual, OPEN and unrun, until the user
authorizes it ([autonomous execution](autonomous-execution.md) owns scope).

## What the candidate must state

- The parameter or class it quantifies over, and the boundary members it must check rather than
  assume: `0`, `1`, ties, degenerate, empty and infinite cases.
- Every hypothesis and what survives its removal. A "general case" that silently keeps a special
  structure (symmetry, genericity, a fixed graph, small dimension) is a restricted theorem and is
  reported as one.
- The grade, named in the statement: theorem, theorem modulo a named hypothesis, or census on a
  declared box. The grade belongs to the candidate, not to its later presentation.
- The programme edge it informs and the product it releases; admission follows
  [contribution delivery](contribution-delivery.md).

## Anti-patterns

- **Class after the method.** Choosing the general class so that the existing technique applies is a
  scope fitted to the proof. S3 of the substance test in [the unit workflow](unit-workflow.md) owns
  the quantifier and hypothesis completeness a real candidate must satisfy.
- **Accumulation as promotion.** More instances never raise the evidence level: verdicts come from
  declared channels, and a `numeric`/`identity` claim is never evidence for a general theorem
  ([evidence rules](evidence-rules.md)).
- **Range extension as progress.** A wider parameter, a larger grid or a bigger `n` under the same
  technique is one technique, not a new result.
- **Deleting the target.** A failed general attempt leaves a named obstruction and an OPEN target,
  not a smaller question that happens to be true.

## Recording

No new document, format or tool. Record the family, its trigger, the candidate statement, the
chosen test and the general-attempt route in the existing shared round record and the one current
plan. A general candidate stays OPEN until evidence rules accept it; an instance that does not feed
that route is an instrument, not a contribution.
