# Run 2027-09-05-masa-device-iff

| | |
|---|---|
| opened | 2026-09-25T12:50:30+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-device-hypothesis-necessity-semialgebraic` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T12:52:53+08:00 |

## The question, verbatim

> FROZEN QUESTION — device-hypothesis-necessity-semialgebraic
id: 2027-09-05-masa-device-iff
Lane: symbolic (frozen 2026-09-25 14:05 local, 15H WAVE 23 -- an AIMED wave, `CAMPAIGN-15H.md` section 11).
Source: a lane's DISPUTE of a landed row (note (LR)) against a later landed row (note (LT)) -- recommended by lane L1 with an argument, not a residue.

Moves distance row: 1. Expected delta +2 to +4.

WHY: three landed rows describe the same fact at three different strengths and the note carries all three. (LP)
said the device's hypothesis (c) is INDISPENSABLE; (LR) said it is SUFFICIENT BUT NOT NECESSARY (citing a
Zariski-dense Lebesgue-null witness); (LT) said the two are EQUIVALENT INSIDE THE DECLARED CLASS. The last is the
strongest and the two lanes reached it independently -- and it was reached by a lane DISPUTING A LANDED ROW with
an argument, which is the dispute this question settles with an artifact instead of prose. If (LT) is right, the
device is an IFF and CANNOT MISS a family; if (LR)'s reading survives, the device is only sufficient and the
goal needs a second route. That is a difference the campaign's headline should not carry as a disagreement.

DELIVERABLES:
(1) Prove, from the EXPLICIT FIRST-ORDER FORMULA, that E is SEMIALGEBRAIC under hypotheses (a)+(b) alone --
    maximiser conditions, non-degeneracy, and the condition "the maximiser set is positive-dimensional" written
    as a first-order sentence -- and name the projection step where Tarski-Seidenberg is used, rather than
    asserting closure.
(2) Prove both directions of: for semialgebraic E, empty interior <=> E admits a PROPER algebraic container.
    (<==) outright, and (==>) by cell decomposition, stating the cell dimension bound used.
(3) Decide the (LP)/(LR)/(LT) disagreement explicitly: which of the three statements is the correct one about the
    DEVICE (not about arbitrary sets), and what each of the other two is true OF.
(4) MANDATORY CONTROLS (reproduce): the corner family's violation with its exact (u,u) vs (w,w) witness (u.w = 0,
    displacement 2) at all 21 declared data; the field-only identity Phi(t) = |h|^2/(1+t^2|xi|^2) with
    Phi''(0) = -2|h|^2|xi|^2 < 0; and the proper container Z = {s1 = s2} holding 875 of row (KA)'s 6125 data.
    Also reproduce, as the DIVIDING LINE, that the classical dense-null sets are NON-semialgebraic (a
    semialgebraic subset of R is a finite union of points and intervals, hence has finitely many isolated
    points), which is exactly why hypothesis (b) excludes them.

HONEST BOUNDARY: this is an ADJUDICATION question and the deliverable is a verdict about which statement is
correct; "the device is an iff, and (LR)'s strictness is a property of arbitrary sets and not of these families"
is a complete answer, and so is the opposite, provided it carries its proof; do NOT edit the note -- report to
the orchestrator; never report min_i rho_i <= 0 as a failure of the drop; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the adjudication is carried by checked content, not by authority, and the conflict of interest is declared (row (LT) is this lane own previous run). (1) E is SEMIALGEBRAIC under (a)+(b) alone, from the recorded explicit first-order sentence: the maximiser conditions, the non-degeneracy condition and the positive-dimensionality of the maximiser set are first-order, the last written WITHOUT a dimension symbol as EXISTS i EXISTS a<b FORALL t in (a,b) EXISTS n (M(V,n) AND n_i = t), available because a subset of R is infinite exactly when it contains an interval; E is the projection onto the V-coordinates and the Tarski-Seidenberg (quantifier elimination) projection step is NAMED rather than assumed. (2) BOTH DIRECTIONS of empty interior iff a proper algebraic container exists for semialgebraic E: (implied by) outright, and (implies) BY CELL DECOMPOSITION with the cell dimension bound stated (the Zariski closure of a d-dimensional cell is an irreducible algebraic set of dimension d), so Z := the Zariski closure is proper exactly when its dimension is below N; checked on 6 declared instances with the closure dimension computed exactly as N - rank(J), 0 violations. (3) The VERDICT as a partition: (LT) is correct about the DEVICE (equivalent inside the declared class, so the device cannot miss a semialgebraic family); (LR) is true OF ARBITRARY SETS (its Zariski-dense null witness is non-semialgebraic, excluded by hypothesis (b)); (LP) is true OF THE INDEPENDENCE OF (c) FROM (a)+(b) (the corner family fails BOTH the conclusion and the hypothesis, which is consistent with the equivalence). (4) Controls reproduce: corner 21 of 21 with the (u,u) vs (w,w) witness (u.w = 0, displacement 2); the field-only identity with second derivative at 0 = -2|h|^2|xi|^2 < 0; Z = {s1 = s2} holding 875 of 6125; and the DIVIDING LINE (a semialgebraic subset of R is a finite union of points and intervals, so it has finitely many isolated points, while the declared grids have every point isolated). PROCESS DISCLOSURE: the FIRST battery attempt FAILED with a KeyError because one claim param (equiv_checked) was absent from the artifact top-level columns table; the artifact was patched and the battery re-run to verified=6 failed=0, and the failed attempt remains in the run archive.
- the criterion discharged by: C1,C2,C3,C4,C5,C6 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C6 frozen; G3 artifacts/out/DHN.json; G4 ar verify 6/6; G5 review/REVIEW.md; G6 C1-C6; G7 ar anchor --met

## What the run established

the (LP)/(LR)/(LT) disagreement is settled as a PARTITION rather than a winner: the device is an iff inside its declared class, (LR) strictness is true of arbitrary sets and its witness is excluded by hypothesis (b), and (LP) indispensability is true of what (a)+(b) do not imply -- carried by the first-order sentence, both directions of the equivalence proved and checked, and the dividing line
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
