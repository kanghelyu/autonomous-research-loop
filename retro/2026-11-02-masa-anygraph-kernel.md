# Retrospective: run 2026-11-02-masa-anygraph-kernel

- run closed: 2026-09-23
- terminal state: SOLVED (3/3 claims verified at kernel scope)
- written by: the engine agent that drove the run
- written: 2026-09-23
- material read: `ISSUES.md`, `RECORD.md`, `progress.log`, `claims.jsonl`, the deliverable,
  `lean/round1/C1.lean`, `scripts/anygraph_check.py`, `artifacts/out/ANYGRAPH.json`

## 1. What the run established

The passage from the reduced (cube) maximiser set of the arbitrary-graph family to the maximiser
set on the product-MASA space `(RP^2)^n`, in three kernel theorems: the reduced functional depends
on a site only through the squared `x`- and `z`-components and is nondecreasing in the squared
`x`-components; for positive fields every maximiser has vanishing third component with
`x_i^2 = 1 - z_i^2`; and the maximisers on `(RP^2)^n` correspond, in both directions, to the cube
maximisers of `Hfun`, with the vertex maximisers of `Vfun` transferring the multiplicity. The
numeric channel rebuilds `Phi_V` from its matrix definition on a path, a triangle and a star at
`n = 2, 3, 4` and carries four constructive teeth.

**Would the claims answer the criterion as written before they existed?** Yes, but with one leg
narrowed in writing and one boundary moved: the criterion named "the maximisers on `(RP^2)^n` are
*exactly* the sign-orbits of the cube maximisers", and what is proved unconditionally is the
cube correspondence plus the vertex equivalence, with the *exhaustion* only under strict uniqueness
of the vertex maximiser (ISSUE-4). C3's claim text states the four legs separately for exactly this
reason, so the claim does not exceed its evidence; a reader who wants the chain's "exactly two"
multiplicity sentence for a general edge set does not get it here, and should not read the run as
having it.

## 2. Where the workflow cost time

Nothing structural. The single cost was authoring the Lean layer: two compile rounds were needed
(the first for a `Finset.sum`-ordering mismatch and a rewrite that did not find a syntactically
matching argument, plus seventeen `unusedSectionVars` warnings), and one further round for four
warnings the first round had masked. The numeric script needed one repair round under the probe
branch (ISSUE-5). Phase machinery itself cost nothing unusual; the compile lock was available at
every attempt.

## 3. What the run got wrong

1. **The probe branch of the numeric script dropped the off-axis grid vector.** Under
   `AR_PROBE=1` the grid replaced the tilted vector with the skewed one and thereby contained no
   non-flat point, so `shell_has_off_axis_points` could not hold and the probe run exited non-zero.
   *False verdict it would have produced*: a probe run reporting `pass: false` on a check that is
   structurally unable to fire, i.e. a defect reported as a mathematical failure. Repaired before
   the artifact was recorded; ISSUE-5 (layer `workflow`).
2. **The Lean layer was first written with section variables in scope that the declarations did
   not use.** Twenty-one warnings in two rounds. *False verdict it would have produced*: none —
   the channel requires 0 warnings, so it would have been caught; the cost was two compile rounds.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| the reduction's identification `Phi_V / 2^n = PhiRed` is cited, not re-derived | question | in the claim gaps and ISSUE-1 |
| the family is rank-one `zz` plus fields, not a general K-local `V` | question | ISSUE-2 |
| `(RH)` at `n >= 3` untouched | question | ISSUE-3 |
| the multiplicity leg needs strict uniqueness of the vertex maximiser | question | ISSUE-4 |
| the numeric script's probe branch dropped the off-axis grid vector | workflow | repaired in-run, ISSUE-5 |

## 5. Would the amendment have been right *before* this run?

* *"State the multiplicity leg under strict uniqueness"* — yes: the base file's own `strict_unique`
  carries the same hypothesis, so the narrowing was visible before any claim was written, and SCOPE
  had already recorded that the graph's cube classification is not available in closed form.
* *"Cite the trace factorisation rather than re-derive it"* — yes: the identification is kernel in
  three earlier runs for exactly this family.
* *"Keep at least one off-axis grid point in every AR_PROBE branch"* — yes: it is a property of the
  check, not of this run's data, and would have saved the repair round.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| — | nothing in the engine; the workflow finding was repaired inside this run | — |

## Deliberately not landed

| finding | why not |
|---|---|
| the four `question`-layer ISSUEs | they are the run's honest boundary; the wave's plan already tracks the trace-factorisation assembly and `(RH)` separately |

## For the weekly job

Cluster ISSUE-1 (`question`) with `ar-run-masa-tracefactor-graph` and the planned chain
identification run; ISSUE-2..4 (`question`) with `ar-run-masa-nonaxis` and the plan's `(RH)` item;
ISSUE-5 (`workflow`) with the numeric-script teeth repairs of `ar-run-masa-cube-projective`
(its ISSUE-3) — both are the same class: a probe or tooth whose conjunct cannot fire.