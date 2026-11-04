# Defect taxonomy — four-way attribution, and the catalogue

Every defect found by the attacker (and by the lead's recomputation) is attributed to exactly one of
four layers, and every defect carries **the false verdict it would have produced**. A defect with no
false verdict attached is an observation, and an observation is not a reason to change anything.

| layer | what it means | typical signature |
|---|---|---|
| **mathematics** | the statement, proof, or criterion is wrong as mathematics | a claimed identity that fails on a declared case; an equivalence that does not hold in one direction |
| **threshold** | the claim exceeds what the method delivers | "exactly decidable" for a quantity that only has a closed form on a subcase; a quoted interval from an undeclared ensemble |
| **polarity** | a direction, sign, or containment is reversed | `A ⊆ B` written where `B ⊆ A` is true; a "control that cannot fail" |
| **helper** | the instrument, the code, or the assembly is wrong | wrong index; transposed operands; square where a modulus-square is needed; a maximum taken over the wrong objects |

**Most real failures are `helper`, not mathematics.** Attribute honestly, including against yourself.

## Catalogue of observed helper defects (each actually cost a run)

1. **Operands transposed in a tensor product** — first step produced a `1×4` where a `2×2` was
   required. Symptom: everything downstream is subtly wrong but self-consistent.
2. **A sum that concatenated instead of adding** — `sum(gen, start)` over tuples. Symptom: a trace read
   exactly `0`, and **every control appeared to pass** because the comparison was against `0` too.
3. **`Tr(E²)` where `Tr(EE†)` was needed** — equal only for Hermitian operators. Symptom: on a
   non-Hermitian family the numerator goes **negative** or **complex**, so a fraction of a trace leaves
   `[0,1]`. Found by writing the provable bound down first.
4. **A maximum taken over the atoms instead of the objects** — maximising over individual summands
   rather than over the objects that are sums of them. Symptom: the quantity is off by a constant
   factor (here ≈4) and every example still "looks right".
5. **A maximum sampled instead of maximised** — taking the best of a few symmetry points. Symptom: the
   reported value is a *local* value, the argmax is at the wrong point, and a derived quantity is
   plausible but false.
6. **A search space restricted by accident** — a direction confined to a plane, another to an axis.
   Symptom: the maximum is under-estimated, so any "distance from optimal" quantity is inflated.
7. **An instrument that is right on symmetric inputs and wrong on asymmetric ones** — a spurious
   transpose in a reshaped array. Symptom: it reproduces every symmetric control exactly and halves a
   quantity on `A ⊗ I`. **Only a validation case with a known exact answer catches this.**
8. **A check whose teeth cannot bite** — it passes on the negative controls too, because it was built
   so that the comparison is trivially satisfied. Symptom: all green, nothing tested.
9. **A gate or flag command that is not read-only** — flipped a passing gate while being used to query
   it. Symptom: work is silently discarded, and the record says it passed.
10. **Reading a subscripted quantity as a family total** — treating `Φ_X` (one term) as `Σ_k Φ`
    (the whole family). Symptom: a plausible but wrong denominator, i.e. a wrong verdict for a control.

## Discipline for the catalogue

- Print the **non-firing sibling** of every test: the case where the test is structurally unable to
  bite. If the sibling passes too, the test is not a test.
- When a number leaves a provable bound, stop and find the instrument error before interpreting it.
- When a claimed "exact" value depends on a search, ask whether the search has converged; a coarse
  grid can only under-estimate a maximum, hence over-estimate the gap — measure the budget instead of
  assuming it.
- Record your own instrument errors in the file, numbered, with whether they touched any conclusion.
