# Run 2027-09-18-masa-restoration-dimensions

| | |
|---|---|
| opened | 2026-09-25T13:41:17+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-restoration-across-dimensions` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T13:44:38+08:00 |

## The question, verbatim

> FROZEN QUESTION — restoration-across-dimensions
id: 2027-09-18-masa-restoration-dimensions
Lane: symbolic (frozen 2026-09-25 13:36 local, 15H WAVE 29 — an AIMED wave per `CAMPAIGN-15H.md` section 11).
Source: the PARTITION of row (MG) — (MD) refuted above dimension 1, (ME) re-scoped, (LY) dimension-independent — and the boundary (MG) states for itself. A row-implied shape, not a residue.

Moves distance row: 2 (the finiteness/density half) and, through the container criterion, row 1's device route.
Expected delta +3 to +5.

WHY, AND WHY IT IS NOT A REPEAT OF WHAT JUST LANDED: row (MG) showed that the two notions AGREE tautologically in
dimension 1 and DISAGREE in dimension 2, that the implication REVERSES there (necessity survives in every dimension,
sufficiency dies), and that (MD)'s restoration is therefore a dimension-1 statement, refuted above. What (MG)
explicitly did NOT ask is whether the failure of sufficiency above dimension 1 is REPAIRABLE. Two outcomes are both
valuable and the record does not distinguish them: either SOME hypothesis restores sufficiency in every dimension,
in which case (MD) is repairable rather than merely scoped, or NO hypothesis can, in which case the failure is
STRUCTURAL and the chain's dimension-1 status is final. A scoping verdict left standing without that distinction is
a question mark, and this is the row that converts it into a statement.

DELIVERABLES:
(1) Decide whether ANY hypothesis restores ``dense AND not null AND <hypothesis> implies semialgebraic'' in a
    declared dimension >= 2 — exhibit a restorer and test it in at least dimension 2 and dimension 1, or prove that
    no restorer can exist (structural obstruction). "NO RESTORER CAN EXIST" is a FIRST-CLASS outcome and the more
    valuable one: it would make the chain's dimension-1 status a theorem rather than a location.
(2) Say what the answer does to rows (MD) and (ME): whether (MD)'s restoration is REPAIRABLE above dimension 1 or
    permanently scoped, and whether (ME)'s tautology is a dimension-1 accident or an instance of the same
    structural fact. State explicitly which rows would need re-scoping again and in which direction.
(3) MANDATORY CONTROLS (reproduce): the graph E of exp over [0,1] with exactly ONE component and not semialgebraic,
    and BOTH of (MG)'s certificates for it (growth separation over the 8 declared candidates with cl_Z(E) = R^2,
    and the exact non-vanishing Vandermonde); the augmented witness E' = E union [2,3]x[2,3] (dense, not null, 2
    components, not semialgebraic); the dimension-2 instances of the SURVIVING direction with their pinned counts
    and 0 violations; and the nine-object table of rows (MD)/(ME) with 0 disagreements.

HONEST BOUNDARY: declared dimensions and declared classes, each declared BEFORE its verdict; agreement or
disagreement at one dimension implies NOTHING at another, so confine every conclusion to the dimensions you tested
and say so; a structural negative claim must be an argument over all hypotheses of the declared language, not over
the candidates you happened to try, and if only the latter is achieved, SAY SO and call it a refutation of the
declared candidates rather than of all restorers; never report min_i rho_i <= 0 as a failure of the drop;
thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the failure of sufficiency above dimension 1 is STRUCTURAL for a DECLARED language, and it is delivered as the freeze's more valuable outcome, over the whole language rather than over the candidates tried. THE LANGUAGE, declared before the artifact: H belongs to L iff (L1) H factors through the declared coarse invariant Phi = (components finite?, components countable?, isolated points finite?, Zariski-dense?, null?, bounded?, dim?) -- seven fields, deliberately EXCLUDING any invariant that presupposes definability, such as the Zariski-closure dimension, because including it would put the conclusion into the language -- and (L2) H is preserved by BOX EXTENSION H(E) implies H(E UNION B) for B = [2,3]x[2,3]. Both clauses are tested and the test has teeth: of 8 declared hypotheses 6 are preserved and 2 are EXCLUDED (a dimension bound, and nullity itself), and the exclusions are published. THE UNIVERSAL STEP, which is what makes the verdict an argument over all of L: for every H in L the restoration (Zariski-dense AND not null AND H) implies semialgebraic is EQUIVALENT to (Zariski-dense AND H) implies semialgebraic -- for if E is Zariski-dense with H(E) then by (L2) H(E UNION B), that set is Zariski-dense and NOT null so it is semialgebraic, and E = (E UNION B) INTERSECT (R^2 minus B) is semialgebraic because R^2 minus B IS semialgebraic, being a finite union of 4 polynomial-inequality pieces checked to partition the plane against the box on a declared grid with 0 violations and at distance exactly 1. CONSEQUENCE: THE NOT-NULL CONJUNCT IS IDLE, so the chain's repair strategy -- add a conjunct the graph witness fails -- cannot work, because the conjunct is stripped off before the argument begins. THE STRUCTURAL OBSTRUCTION: the declared pair N = (graph of exp over [0,1]) UNION [2,3]x[2,3] and S = [0,1]x[0,1] UNION [2,3]x[2,3] agree in ALL 7 declared invariants and differ in semialgebraicity (N INTERSECT (R^2 minus B) IS the graph witness), both having 2 components; so a hypothesis in L accepts both or neither, and if it accepts them it satisfies Zariski-dense AND not null AND H at N, which is NOT semialgebraic, so it fails to restore. Hence a restorer in L must REJECT the invariant of a plain semialgebraic dense non-null set: NO RESTORER EXISTS IN L. DEGENERATE RESTORERS OUTSIDE L are reported rather than hidden -- H = E is semialgebraic (the conclusion in disguise) and H = closure dim <= m-1 (restores VACUOUSLY: Zariski-dense forces closure dim = m, so it is contradictory with the other conjuncts, checked) -- and the artifact's boundary states, in the freeze's own terms, that hypotheses NOT preserved by box extension are NOT excluded. THE SCOPING VERDICT: row (MD)'s restoration is NOT repairable above dimension 1 and is therefore PERMANENTLY a dimension-1 statement, no re-scoping upward being available; row (ME)'s tautology is NOT a dimension-1 accident but an instance of the same structural fact -- at dimension 1 Phi DOES determine semialgebraicity (the nine-object table agrees on all 9, 0 disagreements) and above dimension 1 it does not (the ambiguous pair) -- so (ME) is the m = 1 face of a determination property holding only at m = 1 in the declared range. rows_needing_new_rescope = 0, one additional clause for (MD). CONTROLS are REPRODUCED BY RE-EXECUTION, not retyped: the verified run (MG) artifact is imported with AR_OUT and AR_PROBE cleared so all its own 10 checks hold again, and its sha256 is published in the artifact -- the campaign's apparatus row lists 'constants copied from a recorded numeral' among the five verification defects, and this is the repair for it. PROCESS DISCLOSURE: the FIRST battery FAILED C4 on independent_recompute with relative error 1.0, because that claim's expression carried 'profile_equal' where it needed 'profile_equal - 1' and so evaluated to 1 against the declared zero column -- a real arithmetic slip caught by the channel, repaired, and the failed attempt remains in the run archive.
- the criterion discharged by: C1,C2,C3,C4,C5,C6 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C6 frozen; G3 artifacts/out/RAD.json; G4 ar verify 6/6; G5 review/REVIEW.md; G6 C1-C6; G7 ar anchor --met

## What the run established

over a declared two-clause language no restorer of the sufficiency failure exists: the not-null conjunct is idle by box extension, the coarse invariant cannot distinguish a semialgebraic dense non-null set from the graph witness, so (MD) is permanently dimension-1 and (ME) is the m = 1 face of that same structural fact
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
