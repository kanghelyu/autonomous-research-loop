# Worked example — one complete LWP run

A real run, kept because it shows what each artifact looks like, what the process catches, and what it
did **not** catch. Subject: *does a declared channel's commutant contain a product MASA?* Two-site
system, `Tr(1) = 4`, `J_z = σ_z ⊗ I + I ⊗ σ_z`, `Φ_V(C) = Σ_s |Tr(p_s V)|²`, and
`gap(E) = [Σ_k Tr(E_k†E_k) − max_C Σ_k Φ_{E_k}(C)] / Tr(1)`.

## The criterion as the run adopted it

> OBJECT EXISTS ⟺ the commutant contains a product MASA ⟺ some product MASA `C` contains every `E_k`
> ⟺ `gap(E) = 0`,
>
> with two exact refutation certificates, no search: **(C1)** if `[E_j, E_k] ≠ 0` for some pair, the
> algebra generated is non-abelian, cannot sit inside an abelian `C`, hence the commutant contains no
> MASA at all — `OBJECT EMPTY`, decided by one exact commutator for every member of the family;
> **(C2)** if `Σ_k Φ_{E_k}(C)` is computed exactly and is independent of `C`, the maximum is that
> constant and the gap is exact with no optimisation.

Decidable *in principle* (the product-MASA space is compact, `Φ` continuous); decidable *exactly*
exactly on the families where the maximisation is solvable exactly.

## Verdicts

| declared family | verdict | certificate | gap |
|---|---|---|---|
| depolarising, `{σ_a ⊗ σ_b / 4}` (16 operators) | `OBJECT EMPTY` | 16 operators span `B(H)`, so the commutant is `C·I`; and `Σ_k Φ ≡ 1` for **every** `C` (C2) | `3/4` exact |
| amplitude damping, `γ = 1/2`, on one site | `OBJECT EMPTY` | `[E_0, E_1] ≠ 0` (C1) | `(2−√2)/4 = 0.146446609407` |
| collective dephasing, `{I, J_z}` | `OBJECT EXISTS` | `Φ_{J_z}(C) = 4(n_{1z}²+n_{2z}²)`, max `8 = Tr(J_z²)` at the **unique** `C(z,z)` (the only product vectors in the 2-dimensional zero eigenspace are `|01⟩,|10⟩`) | `0` |
| Ising chain's own interaction term, `n = 2, 3` | `OBJECT EXISTS` | `W = JΣ Z_iZ_{i+1} ∈ C(zⁿ)`; `Tr(W²) = Φ_W(all-z) = 16` at `n = 3` | `0` |
| random 3-Kraus (negative control) | `OBJECT EMPTY` | per-sample nonzero commutator (C1), exact | numeric: see below |

## The two defects found in the frozen criterion itself

1. **The numerator `Σ_k Tr(E_k²)` is not `‖E_k‖²` unless every `E_k` is Hermitian.** Amplitude damping:
   the frozen numerator reads `3` against the correct `4`, while the true maximum is
   `2 + √2 = 3.414213562373` — so the frozen gap is `(1−√2)/4 = −0.103553`: **negative**, which no
   honest gap can be. At `γ = 1` it is **exactly `0` while the commutant contains no product MASA at
   all** — a clean false `OBJECT EXISTS`. On the random family the frozen numerators are **complex** in
   every trial. The repair: numerator `Σ_k Tr(E_k†E_k)`, and `Φ` in modulus-squared form (the note's
   ordinary square is complex for non-Hermitian `V`); the equivalence `gap = 0 ⟺ exists` then holds as
   a theorem.
2. **A control's containment was reversed.** "Every MASA is in the commutant" was written where the
   true statement is the other direction (the centre sits in every algebra: `{E_k}' ⊆ C` for every
   MASA). For the declared depolarising set the commutant is one-dimensional and contains no MASA at
   all; "trivially exists" is true only of the scalar/degenerate endpoint, whose commutant is
   everything — the endpoint that **cannot fail**, which is precisely why it corroborates nothing.

## The number that took three corrections to converge

The random-family gap. Three independent implementations of the same declared ensemble class
(trace-preserving 3-Kraus, Haar/polar factor of a complex Gaussian frame) reported `~0.73–0.86`,
`0.649–0.758`, and `0.515–0.697`. Measured resolution bias was `≲ 0.03` (169 / 1681 / 10⁶ point
direction grids and a local refinement gave `0.57883 / 0.58730 / 0.57257 / 0.57240` on one seed, the
last two agreeing to `5e-5`), so resolution could not explain a 0.15 spread. Each discrepancy had its
own helper defect: a maximum taken over individual summands instead of over the objects (≈a factor 4),
a search space accidentally confined to a plane and an axis, and a spurious transpose in a reshaped
array. After all three fixes the three implementations landed in one band, overlapping the figure the
original author had quoted (`43.7–58.5%`), with `53.3%` of thirty draws inside that quoted interval.
**The verdict never depended on any of it** — (C1) decides `OBJECT EMPTY` per sample, exactly.

## Terminal state, and why

`PARTIAL`, not `SOLVED`: items 1–3 and 5 of the criterion were discharged whole, but item 4's frozen
numerator is not well-posed on two of the five declared families, and one control's assertion is
reversed as written — so the run discharged **declared repairs** of two conjuncts, and a criterion
discharged in repaired form is not a criterion discharged whole.

## What this run taught the process

- **Validate the instrument against a case with a known exact answer.** Three of the four instrument
  errors above were found that way or by writing a provable bound down; **none** was found by the
  process. The lead's own error — a spurious transpose, invisible on symmetric operators, halving the
  maximum on `A ⊗ I` — is the sharpest example: it reproduced every symmetric control exactly.
- **Ask "is a search required?" before "what is the value?"** The families that mattered were decided
  by a one-line certificate, and the one family where a search was unavoidable is the one that needed
  three corrections.
- **Write the bound before the number.** A fraction of a trace cannot leave `[0,1]`; printing that
  first turned a wrong interval into an immediately visible defect.
