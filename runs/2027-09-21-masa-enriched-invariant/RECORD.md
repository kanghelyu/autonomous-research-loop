# Run 2027-09-21-masa-enriched-invariant

| | |
|---|---|
| opened | 2026-09-25T13:56:46+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-enriched-invariant-restoration` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T14:00:52+08:00 |

## The question, verbatim

> FROZEN QUESTION — enriched-invariant-restoration
id: 2027-09-21-masa-enriched-invariant
Lane: symbolic (frozen 2026-09-25 13:54 local, 15H WAVE 32 — an AIMED wave per `CAMPAIGN-15H.md` section 11).
Source: the NAMED GAP of row (MJ) — the exterior is decided only on DECLARED CANDIDATES and the run says so rather than implying an exhaustion; whether an ENRICHED invariant restores IN GENERAL is named as open. A row-implied shape, not a residue.

Moves distance row: 2 (the finiteness/density half) and, through the container criterion, row 1's device route.
Expected delta +3 to +6.

WHY, AND WHERE THE TRAP IS: row (MJ) showed the exterior of L is not exhausted by degenerates, and that the
only non-degenerate restorer that actually restores does so BY DIMENSION RESTRICTION -- so the question of a
GENUINE general restoration is still open. The obvious candidate is the one (MJ) names: ENRICH the coarse invariant
with CLOSURE-DIMENSION. BUT ROW (MH) DELIBERATELY EXCLUDED CLOSURE-DIMENSION FROM ITS INVARIANT, and it said why:
including it WOULD PUT THE CONCLUSION INTO THE LANGUAGE. So the obvious candidate is precisely the one that risks
being tautological -- DECLARING the object it is supposed to test. That is not a reason to refuse the question; it
is the REASON THE QUESTION IS WORTH A RUN, and it is why the freeze demands the vocabulary be fixed in advance.

DELIVERABLES:
(1) Decide, first on a declared class and then as far as the evidence reaches IN GENERAL, whether the ENRICHED
    invariant -- the coarse invariant TOGETHER WITH closure-dimension -- restores. Separate a GENUINE restoration
    from a TAUTOLOGICAL one using row (MJ)'s declared vocabulary: (D1) the conclusion in disguise, (D2)
    contradictory with Zariski-density, (D3) re-scoping rather than repair. Fix WHICH category you are claiming
    BEFORE testing, and if the candidate falls under (D1), that is a first-class finding and must be named as
    degenerate rather than counted as a restoration.
(2) Say whether (MH)'s negative is ROBUST TO THE EXCLUSION: is the failure in L an artefact of excluding
    closure-dimension, or does the negative survive the enrichment? This is the load-bearing question -- if the
    negative survives, (MH) is stronger than it claimed; if it does not, (MH)'s declaration of its own language
    needs a clause and (MJ)'s (D3) reading changes.
(3) Say what the answer does to rows (MH) and (MJ): whether either needs re-scoping and in which direction, or
    whether (MD)'s permanent dimension-1 status is touched at all.
(4) MANDATORY CONTROLS (reproduce BY RE-EXECUTION against the landed artifacts with their published sha256, never by
    copying constants from a recorded numeral -- the practice three rows have now adopted): the pair N = graph union
    B and S = unit square union B sharing ALL SEVEN invariants with 2 components each; the eight declared hypotheses
    with the 6 preserved / 2 excluded split (a dimension bound, and nullity itself); the graph of exp over [0,1]
    with exactly ONE component and not semialgebraic; and (MJ)'s (D3) witness with its 6x2 = 12 counterexample box,
    0 failing data and three teeth.

HONEST BOUNDARY: the class and the candidate declared BEFORE the verdict; "restores IN GENERAL" requires an argument
over all objects of the declared class and not over the candidates tried, and if only candidates are decided, SAY SO
and call it a refutation (or confirmation) of the declared candidates; a restoration whose only content is the
conclusion restated is DEGENERATE, not a result, and must be reported as such rather than as a success; a SKIP is
not a pass, so an undeclared kernel channel must be named as undeclared; never report min_i rho_i <= 0 as a failure
of the drop; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: THE ENRICHMENT ADDS ZERO GENUINE RESTORATIONS, SO ROW (MH)s NEGATIVE IS ROBUST TO THE EXCLUSION OF CLOSURE-DIMENSION -- and the freeze is answered in the direction that makes (MH) STRONGER than it claimed rather than narrower. THE VOCABULARY IS FIXED BEFORE ANY TEST: the conclusion C := clsdim <= m-1 (E is contained in a proper algebraic set, clsdim = dim cl_Z(E)); (D1) THE CONCLUSION IN DISGUISE -- a constraint on clsdim that ENTAILS C, hence declaring the object it is supposed to test; (D2) contradictory with the setting -- the hypothesis is EMPTY, hence vacuous; (D3) RE-SCOPING, NOT REPAIR -- restoration by restricting the ambient dimension. THE DECLARED CLASS is 12 predicate forms over clsdim (le_k0/1/2, ge_k0/1/2, eq_k0/1/2, even, true, false) carried as SETS of admissible values, so restores and entails C are BOTH set-theoretic: H restores IFF H nonempty and H subseteq C, verified FORM BY FORM. AT m = 2 the conclusion is C = {0,1} and EXACTLY 4 OF THE 12 RESTORE -- clsdim <= 0, clsdim <= 1, clsdim = 0, clsdim = 1 -- and EVERY ONE entails C BY CONSTRAINING clsdim ITSELF, so every one is (D1) and NONE IS COUNTED AS A RESTORATION; 1 form is EMPTY and hence (D2) vacuous; 7 are non-degenerate and non-restoring. Hence genuine_added = 0: the enrichment buys NOTHING, and the exclusion (MH) made was not a limitation but the very thing that kept its language from DECLARING ITS OWN OBJECT. CONSEQUENCE FOR THE ROWS: (MH) is STRONGER than it claimed and needs ONE AFFIRMATIVE CLAUSE -- the exclusion is necessary and sufficient for non-self-declaration and no genuine restoration is lost by it; (MJ)s (D3) reading is REFINED rather than refuted -- inside the enriched language restricting the ambient dimension is a statement about the CLASS, and at m = 1 the restoring forms are again exactly those entailing C (3 of 12, all (D1)), so (D3) survives as a statement about the LANGUAGE CHOICE and does NOT survive as a separate category of hypothesis -- and (MJ)s candidate 6, which it left explicitly undecided, is DECIDED here: only tautological restoration; (MD) is UNTOUCHED and its permanent dimension-1 status is not reopened, because nothing here repairs anything above dimension 1. DIRECTION OF RE-SCOPE: NONE for (MD); (MH) gains one clause; (MJ) gains one refinement; NO ROW IS RE-SCOPED. MANDATORY CONTROLS recomputed BY RE-EXECUTION: row (MJ)s script is hashed and run only on a match (5f8814a3...) returning 7/7 checks, its 6x2 = 12 counterexample box, 0 failing data and 3 teeth; row (MH)s control script independently hashes to 08b5b639...; (MJ)s script itself re-executes (MH)s controls, so one re-execution covers both rows and NO CONSTANT IS COPIED. COUNTEREXAMPLE SEARCH declared and counted: box = 12 forms x 2 dimensions = 24, failing_data = 0, counterexample = null, with FOUR TEETH (nearby FALSE statements the same search does refute): some hypothesis restores without entailing C; the enrichment adds a genuine restoration; (MH)s negative is an artefact of the exclusion; (MJ)s (D3) survives as a separate category. BOUNDARY: the class and the candidate are declared BEFORE the verdict, and restores IN GENERAL would need an argument over ALL objects of the class -- what is decided here is the DECLARED class and it is reported as a confirmation over declared candidates, never as an exhaustion of every conceivable enrichment; a restoration whose only content is the conclusion restated is DEGENERATE and is not a result. APPARATUS: the battery passed on its FIRST attempt (verified=6 failed=0 open=0; the Lean channels SKIP because no Lean channel is declared at symbolic scope, and a SKIP is not a pass). DISCLOSED DESIGN DEFECT, CAUGHT BEFORE THE CLAIM FREEZE: the first draft sent EQUALITIES-AT-VALUES (restoring - tautological = 0) to the symbolic channel and the engine s own symbolic worker REFUSED four of six, correctly -- such an expression is not identically zero. The remedy was to move each claim to the channel that can bear it (recompute plus the enumeration) and keep the symbolic carriers as genuine identities; the generalisable rule is that an equality-at-values is not an identity and a claim sent to a channel that cannot fail on it is a vacuous pass. (MJ)s defect R2 is FIXED BY CONSTRUCTION here: every params symbol reuses an artifact column name AND equals that column s value. The probe moves a NUMBER (extra dimension tested 0 -> 7), not a flag, and two ordinary runs are byte-identical
- the criterion discharged by: C0, C1, C2, C3, C4, C5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C0-C5 frozen; G3 artifacts/out/EIR.json; G4 ar verify verified=6 failed=0 open=0; G5 review/REVIEW.md; G6 C0-C5; G7 ar anchor --met

## What the run established

The ENRICHED invariant restores only TAUTOLOGICALLY: of 12 declared predicate forms exactly 4 restore and all 4 are (D1) the conclusion in disguise, so the enrichment adds ZERO genuine restorations and (MH) s negative is ROBUST to the exclusion of closure-dimension -- (MH) is STRONGER than it claimed and needs one affirmative clause; (MJ) s (D3) is REFINED (re-scoping becomes a statement about the language choice) and its undecided candidate 6 is decided as tautological; (MD) untouched, NO row re-scoped; controls recomputed by re-execution; 6/6 verified
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
