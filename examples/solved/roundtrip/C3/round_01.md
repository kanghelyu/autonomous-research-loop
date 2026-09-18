# Statement-fidelity repair, round 1 -- claim C3

## Original statement (immutable; this is the only target)

For every natural number n, the sum over k from 0 to n of the square of the binomial coefficient C(n,k) equals the central binomial coefficient C(2n,n).

## Current Lean file

`lean/round1/C3.lean`

## Unclosed obligations

- (none)

## Strategy ladder (in order; do not skip; do not end with `sorry`)

1. `exact?` / `apply?` / `rw?` -- let Lean find the existing Mathlib lemma.
2. `aesop` / `simp` / `omega` / `norm_num` / `positivity` / `linarith` automation.
3. `#check` / `exact?` to pin down the exact lemma name and its typeclass assumptions; a missing instance is a frequent cause of failure.
4. Split the goal into local `have` statements and close them one at a time.
5. If the definition or lemma is absent from Mathlib, write it from scratch: give a minimal `def` / `structure` / `instance`, then prove the lemmas you need. Definitions may NOT use `sorry` (otherwise the statement is meaningless); lemmas may temporarily, but every one must be discharged before the claim counts.
6. Still open: record the obligation precisely (goal state, strategies tried, why each failed), mark it OPEN, and downgrade the parent claim to PARTIAL.

## Forbidden moves

- silently leaving `sorry` in place
- weakening the statement until it compiles
- switching to a different, easier proposition
- declaring success without a compile
- editing the original statement instead of the Lean statement

## Round-trip obligation (mandatory every round)

Translate the Lean statement back into natural language verbatim and compare it with the
original above item by item: quantifiers, range, constants, direction of inequalities,
hypotheses, strict vs non-strict. Then record `roundtrip.informal`,
`roundtrip.verdict` (match / mismatch) and `roundtrip.differences`.
If anything differs, change the Lean statement and re-run -- never the original.
