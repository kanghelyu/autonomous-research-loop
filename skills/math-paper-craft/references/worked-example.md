# Worked example: from result notes to a faithful manuscript

This elementary teaching example was prepared by the skill's author to illustrate editorial decisions. It is not one of the 20 classic papers, makes no claim to originality here, and is not a research contribution that would justify submission to a leading journal.

## Input: notes mixing a proof, computational impressions, and overstatements

> We study the regularized inverse of a real symmetric positive definite matrix A. We have the identity (A+εI)^(-1)−A^(-1)=−ε(A+εI)^(-1)A^(-1). For all positive definite A and ε>0, the error seems to be at most Cε, and C should be independent of A. In some finite examples, we saw the error decrease with ε. We could call this a breakthrough in universal stability.

The computational descriptions are **fictional input**; no experiments were run. The evidence supplied is the matrix identity. “We saw” cannot be treated as data, and stability for each fixed A cannot be rewritten as a uniform conclusion over all positive definite matrices.

## Resolve the mathematical scope first

Take the 1×1 matrix A=[a], set ε=a, and let a→0 through positive values. The ratio of the error to ε is 1/(2a²), so no finite constant C works over all positive definite A. This is a concrete counterexample; merely making the original wording sound more confident would conceal the problem.

The identity directly yields a bound when a spectral lower bound is specified. Adding this local derivation is recorded explicitly, rather than silently replacing the original theorem. If the user asks only to retain the original claim, explain that it is false; the correct version below can still be supplied as an option.

## Sample manuscript text

### Title

Resolvent bounds for positive definite matrices

### Abstract

Let A be a real symmetric matrix with A≥δI for some δ>0. For ε≥0, we record the bound ‖(A+εI)⁻¹−A⁻¹‖₂≤ε/[δ(δ+ε)]. The estimate follows directly from the resolvent identity and is sharp over this class. The dependence on δ is necessary: no bound of the form Cε holds uniformly over all positive definite matrices with a constant C independent of A.

### Introduction and positioning

Adding a positive multiple of the identity improves invertibility, but the resulting inverse depends on the smallest eigenvalue of the original matrix. The purpose of this note is to make that dependence explicit. The calculation uses only the resolvent identity and the spectral theorem; we make no claim of novelty for the estimate.

### Proposition

Let n≥1, δ>0, and let A be an n×n real symmetric matrix satisfying A≥δI. Write ‖·‖₂ for the operator norm induced by the Euclidean norm. Then, for every ε≥0,

‖(A+εI)⁻¹−A⁻¹‖₂ ≤ ε/[δ(δ+ε)].

For each n, δ, and ε, equality is attained by A=δI.

### Proof

The resolvent identity gives

(A+εI)⁻¹−A⁻¹ = −ε(A+εI)⁻¹A⁻¹.

The spectral theorem yields ‖A⁻¹‖₂≤δ⁻¹ and ‖(A+εI)⁻¹‖₂≤(δ+ε)⁻¹. Submultiplicativity of the operator norm proves the estimate. Taking A=δI gives equality, including the case ε=0.

### Scope

For A=[a] and ε=a>0, the quotient of the error by ε equals 1/(2a²). Hence the constant in a bound proportional to ε cannot be chosen independently of the spectral lower bound.

## Why this is a sound editorial treatment

- It delivers an actual title, abstract, positioning paragraph, proposition, proof, and scope statement, rather than advice alone.
- It distinguishes a fixed A, a class with a uniform spectral lower bound, and all positive definite matrices. It records both the counterexample to the original claim and the condition added in the correct version.
- A specific equality case proves sharpness; finite experiments are not promoted to universal evidence.
- The objects and restrictions agree across all four levels. The abstract does not omit δ to revive the refuted promotional claim.
- A complete and correct editorial treatment does not create significance for a leading journal. This is a clear elementary explanatory note, not a new universal theory.

## Principles for correcting other common overstatements

| Original wording | Evidence required to justify it | Treatment when that evidence is missing |
|---|---|---|
| “We complete the classification” | Every object belongs to a listed class, the listed classes satisfy the conditions, and the equivalence relation and duplicate representatives have been handled | State only the sufficient conditions, necessary conditions, or finite range actually proved, and identify the missing direction |
| “The diagram clearly commutes” | The two composite maps have been identified, or their equality follows from an exact naturality statement | Write down the maps and the relation requiring verification; having the same source and target is insufficient |
| “The method unifies A and B” | A and B are recovered from the same framework through an exact translation and verified hypotheses | Describe a connection or interpretation without claiming an established unification theorem |
| “Fully verified by formalization” | Evidence that the formal statement matches the original, the code was actually run, and its dependencies were checked | Report the specific lemmas formalized, any unperformed run, or differences between statements accurately |
