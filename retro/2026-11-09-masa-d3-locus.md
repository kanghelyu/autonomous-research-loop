# Retrospective: run 2026-11-09-masa-d3-locus

- run closed: 2026-09-23
- terminal state: SOLVED
- written by: the run's agent (inline, one writer)
- material read: `ISSUES.md`, `RECORD.md`, `decisions.md`, `progress.log`,
  `claims.jsonl`, `review/*.md`, the artifacts and `paper/paper.tex`

## 1. What the run established

On the declared box `B = [0,2]²` the `d = 3` corner reduction of the two-site family
`V(α,β) = α·(Zhat⊗Zhat) + β·(Xhat⊗Xhat) + (Xhat⊗1 + 1⊗Xhat)` fails **exactly when `α > 0`** and holds
**exactly on the line `α = 0`**, with the two directions certified by the sign of the leading
coefficient `24α(β+1)` of the excess in the `FF`-corner and `ZZ`-corner regimes and by the exact
`α = 0` closed form. Beyond the anchor `ar-run-masa-qudit-witness`, it gives exact witnesses in two
further structured families — rank-two same-direction `(1,1)` (`208 > 196` at `t = 2`) and rank-two
different-direction `Zhat⊗Xhat + Xhat⊗Zhat` (`202 > 192` at `t = 1`) — and reports `d = 2` (holds,
exact negative excess) and `n = 3` (fails, `C(1)⊗³ = 834 > 807`).

**Would the claims answer the criterion as written before the claims existed?** Yes. The anchor
criterion (written at SCOPE, before any claim) asks for the locus as an inequality on a declared
box, ≥ 2 further structured families with different coupling ranks or directions, ≥ 2 holding
points, and the `d`/`n` behaviour. `L1`+`L2`+`L3` are that; nothing was narrowed to fit what the
computation happened to show, and the box, the `t`-candidates and the teeth were all declared
before the claim set.

## 2. Where the workflow cost time

* The first draft of the numeric route computed `Tr((P⊗Q)V)` with full `9×9` symbolic matrix
  products: ~2 min per execution of `d3locus_family.py`. The trace factorisation
  `Tr((P⊗Q)(A⊗B)) = Tr(PA)·Tr(QB)` cut it to ~5 s. The cost was in my own first implementation, not
  in a phase; no gate was closed twice.
* `d3locus_failure.py` (`~38 s`) is the slowest script because the `t`-candidate list deliberately
  spans `10⁻³ … 10³`; this is the price of a check that fires in both corner regimes, and it is
  within budget.

## 3. What the run got wrong

* **ISSUE-1 (`question`).** The exact witness is not rational. *False verdict:* "the `d = 3`
  failure is exhibited in exact rational arithmetic." Recorded and stated in every claim.
* **ISSUE-2 (`question`).** The comparison family is the diagonal interpolation family, not the
  whole product-MASA space. *False verdict:* "the corner reduction fails on the whole product-MASA
  space at these parameter points."
* **ISSUE-3 (`question`).** The locus is a quarter grid plus two certified regimes, not a pointwise
  real-box characterisation. *False verdict:* "the failure locus on the real box `B` is exactly
  characterised pointwise."

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| the witness's number field is `Z[√3,i]`, not `Q` | question | stated in the claims; no workflow change |
| the comparison family is the diagonal one | question | stated in SCOPE and the claims' gaps |
| the locus is grid + leading-term signs | question | stated in the claims' gaps |
| the trace factorisation speed-up | workflow | an implementation note, not landable |

Default is *question*: all three are hard-question boundaries, none is a wrong workflow.

## 5. Would the amendment have been right *before* this run?

No amendment is proposed. The three findings are boundaries of the question (number field,
comparison family, grid vs real box), and all three were already the anchor's own boundaries, so
they would have been right before this run too — but they need no change to the engine.

## Landed in this retrospective

(none — no engine, workflow, brief or ledger change is proposed by this run)

## Deliberately not landed

| finding | why not |
|---|---|
| the `Z[√3,i]` number field | the anchor's own boundary; a `Q`-valued variant is run R51's subject, and changing the engine for it would be fitting a change to one run |
| the diagonal-only comparison | the anchor's and the note's own reading; widening it is a new numeric question, not a workflow fix |

## For the weekly job

Cluster `ISSUE-1` with the anchor run's own `ISSUE-3`
(`ar-run-masa-qudit-witness/scripts/witness_check.py:57`, the same `√3` boundary), and with run
R51's rational-data variant when it lands. Layer: `question`. `ISSUE-2` clusters with the note's
`rem:quditverdict` boundary (the full product search is not a `d = 3` result). `ISSUE-3` clusters
with any run that reports a "locus" from a finite grid — the layer is `question`.