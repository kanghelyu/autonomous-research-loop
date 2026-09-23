# Retrospective: run 2026-10-15-masa-final

- run closed: 2026-09-23T09:35 (engine terminal SOLVED, ledger `closed`)
- terminal state: SOLVED
- written by: the orchestrator of the run (inline; no sub-agent dispatched)
- material read: `ISSUES.md`, `RECORD.md`, decisions ledger, `progress.log`,
  `archive/failures.jsonl`, `claims.jsonl`, the deliverable, run 25's record

## 1. What the run established

The chain closes at two sites, and the general reduction is isolated as the single unproved input. A1
`two_site_reduction`: at two sites the corner reduction needs **no induction** — one application of
the one-site simplex bound at each site, with the `Fin 2` case analysis identifying the
doubly-updated point with the assignment's vertex. Two sites is the note's original two-qubit family,
so the reduction is now kernel exactly where the note's concrete classification lives. A2
`two_site_bound`: the assembly at two sites — reduction plus vertex bound gives the chain's
conclusion. A3 `assembly_bound`: the same assembly for an **arbitrary** site type with the reduction
carried as the single hypothesis; its content is that the chain consumes the reduction and nothing
else, so the remaining gap is one named statement.

**Would the claims answer the criterion as written before they existed?** Yes: the criterion was
written at SCOPE and names A1–A3 plus a numeric channel with teeth; all three passed at kernel scope.

## 2. What the run deliberately does not do

Neither the general reduction (run 25's obstruction) nor the maximisation over the finite family of
`3^#iota` assignments is proved here. A2's and A3's vertex bounds are hypotheses, used once each. The
scope is described as modest in SCOPE and in the question itself, and ISSUE-1 records it.

## 3. Where the workflow cost time

Almost nothing: the prototype compiled after two fixes (the `le_trans` composition and a
`Function.update_eq_self` direction), and the run's phases took under two minutes of wall clock. The
one thing worth recording is that the Lean file carries **run 25's whole model and its three claims as
unregistered lemmas**, so A1–A3 consume run 25's results rather than re-deriving them — the reuse the
earlier runs established as the convention, and it is why a three-claim assembly run is cheap.

## 4. What this buys the program

The session's chain now has every layer kernel except one statement: the general two-body corner
reduction. This run shows the induction is unnecessary at two sites and that everything downstream of
it is two lines. So the remaining work is a target with three named sub-obligations (run 25), and the
first thing to try is run 25's proposed reformulation — induct on a *finset of sites already placed at
a vertex*, carrying the intermediate point and the accumulated bound, which avoids the decidable
non-vertex predicate and the filtered-cardinality step entirely.
