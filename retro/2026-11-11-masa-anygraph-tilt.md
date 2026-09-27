# Retrospective: run 2026-11-11-masa-anygraph-tilt

- run closed: 2026-09-23
- terminal state: SOLVED
- written by: the orchestrator of the run (inline; no sub-agents)
- written: 2026-09-23
- material read: `ISSUES.md`, `RECORD.md`, `progress.log`, `claims.jsonl`, the deliverable

## 1. What the run established

The drop `eq:drop` is kernel on the certified uniform slice of the rank-one `zz` graph family,
**uniformly in the graph and in the number of sites**: `G1` proves the identity
`ρ(t) − c* = (4β − 3α)(4α + 3β)(3t − 4)²/(384(1 + t²))` for every real `N > 0`, `G2` the two
positivity facts (modulus and datum coefficient), `G3` the boundary equivalence with `c* = 0` and
`P_N(3/4) = 0` at the datum `C = N·25(4β − 3α)(4α + 3β)/384`.

**Would the claims answer the criterion as frozen before they existed?** Yes, and more sharply than
the one-bond/two-bond runs did: the criterion asked for a family certificate and a datum at which
the modulus vanishes; the three declarations answer both, and the `N`-uniformity is the run's own
addition — it is what makes the one-bond (`N = 2`) and two-bond (`N = 3`) certificates instances
of one theorem. The honest gap is unchanged and recorded: the diagonal family, the
codimension-one slice, and the cited reduction (ISSUE-1, ISSUE-2, ISSUE-3).

## 2. Where the workflow cost time

* **SCOPE/EXECUTE**: none of the three declarations needed a repair round; the template's
  `field_simp; ring` closed the identity with `N` symbolic on the first compile (0 errors,
  0 warnings). The only cost was the numeric channel: `sp.nsimplify` inside `phi_def` produced a
  spurious non-zero difference on the `n = 4` star, and the rank-two tooth's first axis choice had
  `n^x = 0` on the bond so the cross term vanished and the tooth could not fire. Both were found by
  running the channel *before* the freeze, which is the point of the draft-then-freeze order.
* **REVIEW**: the phase was entered too late — the two REVIEW roles were recorded while the phase
  machine still stood at VERIFY, so `gate G5` refused until the phase was advanced and the roles
  re-recorded. One extra round; the runbook's order (phase, then roles, then gate) is what to
  follow.

## 3. What the run got wrong

* The first version of the numeric channel compared `Φ_V` and the reduction through
  `sp.nsimplify`; on the `n = 4` star this returned a mangled algebraic expression instead of `0`.
  *False verdict it would have produced:* "the reduction fails at the star", i.e. a false negative
  on the run's own definition-level check.
* The rank-two tooth was first run on axes whose `x`-component vanished on the bond, so the cross
  term it is designed to expose was identically zero and the tooth could not fire.
  *False verdict it would have produced:* a tooth reported as firing while it proved nothing.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| the reduction is cited, corroborated only at `n ≤ 4` | question | filed (ISSUE-1) |
| diagonal family only; field tuple is the negative control | question | filed (ISSUE-2) |
| the slice is codimension one; the empty edge set is off it | question | filed (ISSUE-3) |
| G2's domain hypotheses not consumed by the modulus positivity | question | filed (ISSUE-4) |
| no claim that `n(3/4)^⊗N` maximises the full functional | question | filed (ISSUE-5) |
| `lean_statement_fidelity` replicates the last declaration only | workflow | filed again (ISSUE-6) |

## 5. Would the amendment have been right *before* this run?

* "State the datum with its `N`-scaling when extending a certificate to a larger graph class" —
  **yes**: the scaling is what the previous runs' data already implied (their datums are `nĈ` at
  `n = 2, 3`), and it is checkable before any proof exists (tooth T5).
* "Give every tooth an axis choice that makes its cross term non-zero" — **yes**: it is a property
  of the tooth's construction, independent of this run.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| (none) | the two workflow findings are filed, not landed | - |

## Deliberately not landed

| finding | why not |
|---|---|
| the engine's last-declaration-only fidelity probe | it is an engine defect (`workflow` here); editing `$WS/scripts/arlib/**` is forbidden by the project's rules |

## For the weekly job

Cluster: `2026-11-11-masa-anygraph-tilt` ISSUE-6 with
`2026-11-10-masa-twobond-drop` ISSUE-5 and `2026-11-04-masa-onebond` ISSUE-7 — same class
(workflow: the fidelity probe covers one declaration per file). Layer that has to land it:
engine.
