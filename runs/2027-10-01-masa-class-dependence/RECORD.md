# Run 2027-10-01-masa-class-dependence

| | |
|---|---|
| opened | 2026-09-25T17:38:37+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-class-selection-dependence` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T17:44:13+08:00 |

## The question, verbatim

> FROZEN QUESTION — class-selection-dependence
id: 2027-10-01-masa-class-dependence
Lane: symbolic (frozen 2026-09-25 16:05, 15H WAVE 38 — PATH A of `CAMPAIGN-15H.md` §12).
Scope: symbolic; everything is exact algebra on declared families.
Moves: **the letter** (path A's theorem). Expected delta: it is the theorem, if the class survives.

WHY, and the form the impossibility must take. "No functional in the class works at all" is FALSE and must not be
the claim: `Phi_V` works, exactly, on the two-dimensional class, and this campaign has solved it for all `n` on
the Ising chain and on a twelve-parameter family. The impossibility that is true, and that the campaign already
holds the raw material for, is **non-uniqueness**: the data do not determine the MASA unless a functional is
fixed -- two members of the class select *different* MASAs on the *same* interaction data. That is the note's own
N1 ("the input data over-determines locality") stated as a theorem over a class instead of as a sentence, and it
is what makes a selection principle unable to do independent work.

DELIVERABLES:
(1) Within the class of `functional-class-characterisation`, exhibit two members and a declared family where they
    select different MASAs on the SAME `V`: the exact witness pair of MASAs, the data `V` or the family member,
    and the invariant that separates them (not a numerical gap -- the exact quantity and its value).
(2) State the theorem with every quantifier defined: over which families, in which dimensions, and with which
    functional class; and state the corollary in the form a referee will read first -- *for these data, the MASA
    is not determined; it is determined only relative to a chosen functional* -- naming what that does and does
    not say about the programme's question.
(3) Say whether the disagreement survives to `d=3` and beyond, or whether it is a `d=2` phenomenon: if it is
    confined to `d=2`, the theorem is weaker than it looks and must be stated as such.
(4) MANDATORY CONTROLS: reproduce the `p`-norm critical ratio `2^{(p-1)/p}` and `p* = 3.76897425990998...`;
    reproduce the exact failure locus `2 lambda^2 = sigma_1^2` of the one-bond family and the fact that the
    normalised modulus is not a function of `r` alone (`(2,1,2)` and `(4,2,2)`, both `r = 1/2`, giving 1 and
    1/2); reproduce the Ising-chain critical ratio `|J|/|h| = sqrt(n/(n-1))` with its multiplicity 2; and
    reproduce `prop:nonaxis` (the reduction to axis assignments is false for a general two-local coupling).

HONEST BOUNDARY: a declared class and declared families. This does NOT say that no selection principle exists,
and it must never be written that way -- it says that selection is functional-dependent, which is a statement
about determinacy and not about existence. If the class from A1 cannot carry the theorem, the correct deliverable
is that finding plus the exact step at which it fails. `thm:generic` stays conditional on `(RH)`; the letter does
not rest on it. Report `min_i rho_i <= 0` never as a failure of the drop.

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
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1,C2,C3 frozen; G3 artifacts/out/CSD_WITNESS.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 C1,C2,C3; G7 ar anchor --met

## What the run established

two members of the derived class select different product masas on the same interaction data, with the exact separating ratio 9/8 against 243/512; the d = 2 step of the global form is exhibited exactly; the four mandated controls are reproduced
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
