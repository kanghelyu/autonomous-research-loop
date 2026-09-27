# Run 2027-10-06-masa-companion-d

| | |
|---|---|
| opened | 2026-09-25T18:28:57+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-companion-d-selfcontained` |
| status | open |
| terminal state | (not yet fixed) |
| closed | (not yet closed) |

## The question, verbatim

> FROZEN QUESTION — companion-d-selfcontained
id: 2027-10-06-masa-companion-d
Lane: symbolic (a reading with exact citation work; declare what each claim reaches).
Moves: **companion D (candidate) — einselection and state dependence.** `assessments/PLAN-normal-article-2026-09-25.md`
§7.1 gives §8 a fourth destination and states what is needed: §8 "is about state dependence and
einselection's non-uniqueness ... so it is recorded as its own candidate: *companion D*, and **if it does not
reach a self-contained claim it is explicitly 'not submitted'**". Expected delta: it converts "not submitted"
from a silent omission into a decision with its evidence, and it is the material for the author's decision 3
in `HANDOFF-NEXT.md` §6.

WHY. §8 is the note's longest piece of interpretive work and the only section whose destination is still
undecided. Its content is a disagreement about a *definition* rather than a theorem — the note says so itself:
"The disagreement is therefore not about the theorem but about the definition: Condition 2 *excludes
state-independent structures by construction*. Whether that exclusion is right is the crux, and it is not
something this note can settle." A question that produces the material for the decision, without making it, is
exactly what the campaign's rules allow.

DELIVERABLES:
(1) **An inventory of §8's claims with their status**, each with its object: *proved in the note* (with the row
    or proposition that proves it), *quoted from the literature* (with the citation, the quotation verbatim, and
    what is NOT in it), or *asserted* (with the assumption it rests on). §8 is
    `\section{The interpretive caveat}\label{sec:caveat}` at the note's line 2331, ending at
    `\section{What was not done}` at line 2468; §9 item 4 travels with §8.
(2) **The candidate self-contained statement**, stated so that it can be refuted, or — the expected verdict as
    likely as the other — **the exact reason it is not one**: the two candidates are the no-go's scope
    (state-independence puts `C(V)` outside Condition 2, hence outside Theorem 2) and the einselection reading
    (the selected MASA as a pointer basis). Say which one carries the claim and where it breaks.
(3) **`prop:blocked`'s scope pinned.** Its conclusion is *conditional on the maximiser's uniqueness*
    ("suppose `Phi_V` has a unique maximiser"), so as a defence of the programme it is either an implication
    whose antecedent is exactly what the note has not proved in general, or it is circular. State which, with
    the hypotheses named; this is the sharpest single statement in §8 and it must not be read as stronger than
    its antecedent.
(4) **The [LUC17] novelty duty**, which §12.7 item 6 imposes on the hook and which applies here too: name the
    reference the note already carries as the nearest prior work on einselection and state exactly what is not
    in it. The cheapest way for this companion to die is a reference the note itself already cites.

MANDATORY CONTROLS:
(a) The two literature quotations in §8 (Theorem 2 and Remark 15 of the note's `Stoica22`, and the Condition 2
    quotation from `Stoica26`) are reproduced **against the note's own text**, so the inventory is anchored on
    what the note says the papers say. Fetching the papers is allowed and is not required.
(b) The note's own position ("we take state-independence to be a requirement rather than a defect") is
    reported **as a position**, and `rem:fork` (the state is or is not in the input list) is reported as the
    unresolved fork the note itself calls prior to its mathematics.

HONEST BOUNDARY: a reading of the note's own text and its own quotations, plus the two cited papers; no claim
about which way the author should decide, and **no decision is made by this run** — the disposition
(companion D, or explicitly not submitted) stays the author's. This run does not edit `note/*.tex`.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **(not yet fixed)**
- terminal reason: (not yet fixed)
- the criterion discharged by: (not yet discharged)
- gates and the evidence cited for each: (to be filled in)

## What the run established

One paragraph, in the run's own words, stating what the verified claims show -- and, if
the terminal state is `PARTIAL`, which part of the criterion was never discharged.

## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
