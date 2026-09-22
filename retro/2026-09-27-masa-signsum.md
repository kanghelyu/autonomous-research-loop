# Retrospective: run 2026-09-27-masa-signsum

- run closed: 2026-09-27
- terminal state: SOLVED
- written by: the orchestrator of the run

## 1. What the run established

The sign-sum **orthogonality layer** of the reduction, for a **general edge set** at kernel grade
for arbitrary `n`: pair orthogonality (C1), the vanishing of every three-sign sum (C2), the
four-sign coincidence rule (C3), and the assembled identity
`sum_s L(s)^2 = 2^n (sum_{e in E} A_e^2 + sum_i b_i^2)` (C4), `L(s) = sum_{e in E} A_e s_{e.1} s_{e.2}
+ sum_i b_i s_i`. First battery pass, 4/4.

The project's `C39`/`C40` cover only the chain; this run generalizes the layer to an arbitrary edge
set, which is what `thm:anygraph` needs. Together with the trace runs (which build `L` from
`Tr(p_s V)`) and the vertex runs (which identify the right-hand side with `g`), the reduction now
has all three of its algebraic layers.

## 2. Where the workflow cost time

- **A design correction before any claim**: `SignType` in this Mathlib has a **`zero` constructor**,
  so `Fin n → SignType` is not a two-element sign type and the first draft's sign vectors were
  wrong. Caught by the compiler ("Missing cases: SignType.zero"). Replaced by `Bool` with
  `sval true = 1`, `sval false = -1`, which is the project's own C39 convention.
- **~4 compile cycles** on Lean details: `Finset.prod_subset`'s conclusion orientation (needed
  `.symm`); `rw` does not rewrite under binders (needed `simp only`); two `if_neg` side goals in the
  `E`-filtered double sum needed an explicit `by_cases f ∈ E`; `if`-condition polarity (`e = f` vs
  `f ≠ e`) needed `Ne.symm`.
- Nothing else; ~0.9 minutes of wall clock (plus the writing of the file) against a 240-minute budget.

## 3. What the run got wrong

1. **`SignType` was assumed to be a two-element type.** It is not; in this Mathlib it has `pos`,
   `neg`, `zero`. **False verdict it could have produced**: had the compiler not caught the missing
   case (it did, immediately), a sign "vector" over `SignType` would have allowed a third value and
   every orthogonality statement would have been about a different, larger sum -- the claims would
   have been *silently weakened* relative to `s ∈ {+1,-1}^n`. Recorded because it is exactly the
   failure mode the anchor/roundtrip machinery exists to catch, and here the type checker caught it
   first.
2. **Three Lean-level mistakes** (prod_subset orientation, rewriting under binders, if-polarity):
   all compile errors, no false verdicts.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| `SignType` is not a sign type in this Mathlib | question/brief (a fact about the library, not a workflow defect) | no -- recorded here and in the run's REVIEW; the fix is in the run's own file (Bool) |

## 5. Would the amendment have been right *before* this run?

The `SignType` fact is not an amendment to the workflow -- it is a library fact. But it *is* worth a
line in the brief for future sign-sum runs: "sign vectors are `Fin n → Bool` with `sval`, following
C39; `SignType` has a zero constructor in this Mathlib". That belongs to the weekly job's
brief-maintenance list, not to a criterion change.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| (none) | no workflow-layer amendment | -- |

## Deliberately not landed

| finding | why not |
|---|---|
| `SignType` fact | library fact; belongs in the brief text, which the run may not edit |

## For the weekly job

- **Brief maintenance (layer `brief`)**: add the sign-vector convention (`Fin n → Bool`, `sval`,
  following C39) and the warning that `SignType` has a `zero` constructor in this Mathlib.
- **Cluster confirmed once more (layer `engine`)**: this run copied all anchors verbatim from
  `extract_statement` and produced **zero** false fidelity FAILs, the second positive control after
  `2026-09-25-masa-vertex-chain`. Together with the four false-FAIL instances this makes the
  amendment (verbatim anchors, and/or normalise the statement before matching) conclusive.