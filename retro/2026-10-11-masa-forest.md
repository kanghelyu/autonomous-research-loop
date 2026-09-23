# Retrospective: run 2026-10-11-masa-forest

- run closed: 2026-09-23T08:32 (engine terminal SOLVED, ledger `closed`)
- terminal state: SOLVED
- written by: the orchestrator of the run (inline; no sub-agent dispatched)
- written: 2026-09-23
- material read: `ISSUES.md`, `RECORD.md`, decisions ledger, `progress.log`,
  `archive/failures.jsonl`, `claims.jsonl`, the deliverable

## 1. What the run established

The Ising chain's corner bound — at a vertex of the cube, a set of `k` sites with `b` internal edges
has `b <= k - 1` — is no longer a statement about a path. F1 `forest_span_bound` proves it for an
arbitrary forest, from the leaf condition (every nonempty set of sites carries a site with at most
one edge into it), by strong induction on the site set: the leaf site's degree is at most one, and
the splitting identity `ecount S = ecount (S.erase i) + degin i S` turns the induction. F2
`forest_vertex_collapse` is the collapse: with `m` edges in total,
`J^2 b - h^2 k <= max(0, J^2 m - h^2 (m+1))`, with the two branches corresponding to which of the
two bounds on `b` — the forest bound or the total edge count — is the binding one. F3
`forest_cube_max` carries it to the cube, using run 21's parameter-ceiling tool: the uniform-field
functional is affine in each coordinate (no self-loops), so the zero-one points suffice, and there
the interaction part is the internal edge count of the support. F4 `forest_tree_sharp` is the
sharpness companion: for a tree whose interaction wins, the all-one point attains the ceiling, so the
ceiling is the cube maximum and not merely a bound.

**Would the claims answer the criterion as written before they existed?** Yes. Criterion stamp
`5706f8391bb4aada` names F1–F4 and a numeric channel with teeth; all four passed at kernel scope with
`lean_kernel` and `lean_statement_fidelity` PASS, the artifact exists with four teeth that fire, and
the discharge lists all four ids. The one thing the run reports rather than claims is the transfer
from `SimpleGraph.IsAcyclic` — see §3.

## 2. Where the workflow cost time

* **The Lean work dominated, and this time the graph theory was the reason.** The mathematics was
  clear before the first compile, but the natural formalisation — Mathlib's `SimpleGraph.IsAcyclic` —
  is a dead end without plumbing: `IsAcyclic.induce` and `IsAcyclic.isTree_connectedComponent` are
  there, `IsTree.card_edgeFinset` gives `#V - 1` edges per component, but nothing sums edge counts
  over components, so the induced-subgraph bound is not reachable in a few lines. The run switched to
  the leaf condition, which is equivalent and is exactly what the induction consumes, and recorded
  the transfer as a gap (ISSUE-1, question layer). **Cost: the largest single block of this run.**
  The lesson is that "check Mathlib first" is necessary but not sufficient; the follow-up is "check
  whether the lemma's *shape* matches the statement you need", and here it did not.
* **Two mechanical defects, both cheap.** `if_pos`/`if_neg` are deprecated in this Mathlib, so the
  first draft produced 20 deprecation warnings; `ite_eq_left`/`ite_eq_right` are the replacements and
  the file is back to 0 warnings. And the unused-section-variable linter fires per declaration, so
  `omit` has to be placed by inspecting what each lemma actually uses — `ecount` needs
  `DecidableEq ι` but not `Fintype ι`, `gfun` the reverse.
* **One workflow defect, and it is new.** `ar add-claim --json claim-json/F1.json` resolves the path
  against the *shell's* working directory, not against `--run`. All four registrations failed, the
  freeze that followed therefore froze an **empty** claim set, and `ar dispatch --check` later
  reported the four claims as "added after the freeze". The recovery was to register with absolute
  paths and re-freeze before `ar verify`; the run then completed normally. Recorded as ISSUE-2,
  workflow layer. The failure mode is nasty because the freeze *succeeds* on an empty set: a run that
  never re-froze would carry a criterion that does not mention any of its claims, and nothing in the
  gate chain would notice.

## 3. What was deliberately not claimed

* **The equivalence of the leaf condition with `SimpleGraph.IsAcyclic`.** Standard, not formalised
  here, recorded on F1, in SCOPE, and in the deliverable. The numeric channel verifies the leaf
  condition exhaustively on every sampled forest *before* using it, so the hypothesis is not
  decoration; the triangle teeth show that dropping it breaks the bound by one, the collapse by a
  half, and the cube ceiling by a half.
* **Attainment for a general forest.** F3 is a bound for every forest; F4 is the equality for trees
  whose interaction wins. The numeric channel's `E` check separates the two cases rather than
  claiming equality everywhere.
* **Anything about per-site fields, the general two-local `V`, or uniqueness of the maximiser.**

## 4. What this buys the program

The chain's corner reduction was the one place where the vertex bound was a theorem about the
*shape* of the graph rather than about the instance. Run 19's graph-model reduction took the vertex
bound as a hypothesis about the instance; this run removes that for the forest family. The next
honest step is the same reduction for a graph with cycles, where the forest bound is false and the
vertex problem needs the cycle structure itself — the triangle teeth are exactly the obstruction that
step has to handle.
