# Run 2027-09-30-masa-functional-class

| | |
|---|---|
| opened | 2026-09-25T17:27:54+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-functional-class-characterisation` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T17:37:27+08:00 |

## The question, verbatim

> FROZEN QUESTION — functional-class-characterisation
id: 2027-09-30-masa-functional-class
Lane: symbolic/structural (frozen 2026-09-25 16:05, 15H WAVE 38 — PATH A of `CAMPAIGN-15H.md` §12, authorized
by the author: both paths may start).
Scope: structural with symbolic controls. This question is a definition and a derivation, not a computation, and
its risk is that the definition is chosen to make the theorem true.
Moves: **the letter** (path A). Expected delta: it decides whether path A has a theorem or only a slogan.

WHY: path A's headline -- "no basis-independent functional of the interaction data over product MASAs selects a
unique structure in all dimensions" -- has a hole the author named himself: the class is never defined, so the
statement is a slogan. The note's own sentence 2-5 treats the diagonal mass and its `p`-norm family, which is not
"any functional". A referee will pull the quantifier out. But the fix is not to widen the words: it is to derive
the class from **the programme's own axioms** and to say exactly what is excluded and why. If the class has to be
narrowed until the theorem becomes true, that is the ad-hoc failure and it must be reported as one.

DELIVERABLES:
(1) Define the class by derivation, not by taste: which of the programme's own requirements force which axiom --
    basis-independence (invariance under the local unitary group acting on product MASAs); dependence on the
    interaction data `V` alone and on nothing else; definition on product MASAs of the fixed factorisation;
    locality in the sense this note already uses (`K`-local `V`); and whatever regularity is *needed* (state it
    and say why: continuity? analyticity? symmetry under the data's own automorphisms?).
(2) Prove the class is non-trivial and that its two known members are in it: the diagonal mass `Phi_V` (with
    `prop:notachoice`: on MASAs it is the inverse scrambling time) and the `p`-norm family of `sec:pnorm`. State
    for each axiom whether it is *forced* by the programme or *chosen*, and give the counterexample-role for each
    chosen one -- an axiom with no witness is an axiom that is doing no work.
(3) State explicitly what the class EXCLUDES and why each exclusion is not ad hoc: functionals that read the
    maximiser's own coordinates (question-begging), functionals that depend on the factorisation being already
    known in a stronger sense than the data gives, and functionals defined only for `d=2`.
(4) MANDATORY CONTROLS: reproduce `prop:notachoice`; reproduce the `p`-norm critical ratio `2^{(p-1)/p}` and
    `p* = 3.76897425990998...`; and demonstrate at least one functional that is *outside* the class while looking
    natural, with the axiom it violates.

HONEST BOUNDARY: a class, a definition, and the derivation of both -- not a theorem yet. "The class is the right
one" is a judgement the author must ratify, and the deliverable must be written so that it can be rejected: state
the axiom set that would have to change for the impossibility to fail. `thm:generic` stays conditional on
`(RH)`; the letter does not rest on it. Report `min_i rho_i <= 0` never as a failure of the drop.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertion(s) passed every verification channel
- the criterion discharged by: C1, C2, C3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1,C2,C3 frozen; G3 artifacts/out/FCC_CLASS.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 C1,C2,C3; G7 ar anchor --met

## What the run established

the class of selection functionals is defined by derivation from the programme own requirements, both known members are exhibited in it, four exclusions are priced by the axiom each violates, and the two mandated controls are reproduced exactly
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
