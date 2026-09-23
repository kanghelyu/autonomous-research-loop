# Retrospective: run 2026-10-14-masa-rh-general

- run closed: 2026-09-23T09:20 (engine terminal SOLVED, ledger `closed`)
- terminal state: SOLVED (claim set narrowed before the criterion was written)
- written by: the orchestrator of the run (inline; no sub-agent dispatched)
- material read: `ISSUES.md`, `RECORD.md`, decisions ledger, `progress.log`,
  `archive/failures.jsonl`, `claims.jsonl`, the deliverable, run 19's `ar-run-masa-rh-graph`

## 1. What the run established

The two ingredients of the general two-body corner reduction, and its value formula, are kernel. G1
`simplex_vertex_bound`: a function affine on the two-dimensional simplex is bounded by one of its
vertices. G2 `Fval_affine_site`: the reduced functional of a *general* two-local interaction — a sum
of squared one- and two-site coefficients in the squared components — is affine in each site over the
simplex, with the exact splitting `F(u[i↦v]) = Σ_α v_α F(u[i↦e_α])`; this is the multilinearity, and
it needs that no coupling joins a site to itself. G3 `vertex_value`: at an axis assignment the
functional is the explicit vertex formula, squared fields along the assignment plus the couplings
internal to it.

**Would the claims answer the criterion as written before they existed?** Yes — the criterion was
written *after* the narrowing and names exactly G1–G3 plus a numeric channel with teeth. All three
passed at kernel scope with `lean_kernel` and `lean_statement_fidelity` PASS.

## 2. What was cut, and why

The run's plan was the **reduction itself**: every admissible point is dominated by some axis
assignment, hence the maximum lies in the finite family of `3^#iota` assignments — the finiteness half
of `(RH)` for a general two-body `V`. That is an induction on the number of non-vertex sites, and it
needs (i) a decidable predicate "this site is not at a vertex", (ii) the card-decrease of the filtered
set under a vertex replacement, and (iii) the `∃ A` extraction when the filter is empty. Three
attempts did not converge: the failure mode was repeatedly `rw` on `Function.update` inside a
dependent goal, plus a `Finset`-cardinality step whose set equality had to be proved by cases. The
run then **narrowed the claim set before writing the criterion**, as the plan required, and recorded
the obstruction as ISSUE-1 (question layer, severity high). The numeric channel checks the reduction's
*conclusion* on 200 instances (worst excess `-0.056`) and says in its own boundary field that the
conclusion is not kernel — so the criterion is honest rather than fitted.

## 3. Where the workflow cost time

* **Two Mathlib API facts cost several compiles each, and both are worth recording.** (i)
  `Finset.sum_mul` has the **sum on the left** of the product: `(∑ f) * a = ∑ f * a`, so the useful
  direction for `∑ f * a → (∑ f) * a` is `← Finset.sum_mul`, and `Finset.mul_sum` (which is
  `a * ∑ f = ∑ a * f`) is the wrong lemma. (ii) `Finset.mul_sum`'s pattern `∑ a * f i` does not unify
  when the second factor is itself a sum, so the `mul_comm` detour does not help either — the correct
  move is the reverse of `sum_mul`. Both are in `lessons.md`.
* **The numeric channel caught a real defect during the run.** Its affineness check failed at `0.63`,
  and the cause was the instance generator: with a single site, the self-coupling repair
  `b[k] = (b[k]+1) % ns` is the identity, so the generator produced a self-coupling and the functional
  was genuinely quadratic in that site. That is the run's tooth `T2` firing in production, which is
  the second time in this session that a numeric check caught a defect rather than reporting a green
  light — and the first time it caught one in the *generator* rather than in the check.
* **The freeze ordering trap of run 22 did not recur**: absolute paths before the freeze, `--check`
  immediately after.

## 4. What this buys the program

The general two-body functional is now known to be multilinear in the squared components, and the
vertex formula is explicit. The remaining step to the finiteness half of `(RH)` for a general
two-body `V` is the reduction's induction, and this run names its three sub-obligations precisely
(decidable non-vertex predicate; card-decrease of the filter; the empty-filter extraction). The
proposed next formulation — induct on a *finset of sites already placed at a vertex* carrying the
intermediate point and the accumulated bound, instead of on a filtered cardinality — avoids (i) and
(ii) entirely and is the first thing to try.
