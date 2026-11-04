# Adjudication — terminal states, and how to write `PARTIAL`

## The three terminal states

- **`SOLVED`** — the criterion, **whole**, discharged. A conjunction criterion is never discharged by a
  subset; "five of six items verified" is not `SOLVED`.
- **`PARTIAL`** — something real was established and something named was not. **Never hide it**, and
  never leave it implicit: `STATE` must name the missing item.
- **`EXHAUSTED`** — the declared method was run to its end without discharging the criterion. This is
  **not** "done" and **not** "we built the thing"; it is "we can say honestly that this approach does
  not reach it".

Two failure modes to refuse explicitly:

- reporting a **positive** result as negative (or vice versa) — "not reproducible" when the data only
  failed to reproduce it *under one reading*;
- reporting "ran to the end" as "produced the result".

## The case that forces `PARTIAL`: a defective criterion

When the frozen criterion itself contains a false conjunct — a formula that is not well-posed on some
of the declared objects, a reversed containment, a control whose assertion is false — the run cannot
discharge the criterion **as written**. It discharges a **declared repair**. That is `PARTIAL`, and the
`STATE` line must name both the conjunct and the repair.

Rules for this case:

1. **Do not edit the frozen file.** The freeze is the point; a criterion edited after the fact cannot
   be distinguished from one fitted to the result.
2. **State the repair, and why it is the natural one** — it must agree with the frozen form on every
   object where the frozen form is well-posed, and it must make the criterion's own central
   equivalence true again.
3. **Quantify the defect on every declared object**, with printed numbers, and give **the false verdict
   it would have produced** — ideally in its cleanest form (e.g. "at this parameter the frozen formula
   yields exactly zero while the object is empty, i.e. a false positive").
4. **Say what `SOLVED` would have required.** If the criterion had been well-posed, which item would
   have been discharged?

## What the adjudication record contains

- the artifacts with their hashes, and confirmation that the frozen hash is unchanged;
- what was discharged, item by item;
- the verdicts as adjudicated, one line each, with the certificate each rests on;
- **why this terminal state and not the adjacent one** — the adjacent one being named explicitly;
- the instrument errors, all of them, across all parties, each with its false verdict;
- what the process itself failed to catch (this is the part that improves the process);
- the named residuals that are neither defects nor discharges (e.g. a numeric quantity whose
  completeness argument is empirical rather than proven — say so and supply the evidence, without
  claiming a proof).

## Writing the `STATE` line

One line, terminal state first-class, missing item named:

    QUESTION <id> | CRITERION-SHA <sha16> | PRODUCER <name> | ATTACKER <name> | TERMINAL PARTIAL (item 4's frozen numerator is not well-posed on two of five declared objects; control (b)'s assertion is polarity-reversed as written; both discharged only under the declared repair, named in <path>)

The lead is its **only** writer, and it writes it **before** dispatch and **closes** it at the end.
