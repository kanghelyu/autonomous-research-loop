# Run 2027-08-23-masa-drop-replacement

| | |
|---|---|
| opened | 2026-09-25T12:19:43+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-drop-conjunct-replacement-statement` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T12:22:48+08:00 |

## The question, verbatim

> FROZEN QUESTION — drop-conjunct-replacement-statement
id: 2027-08-23-masa-drop-replacement
Lane: symbolic (frozen 2026-09-25 12:16 local, 15H WAVE 21 -- an AIMED wave, `CAMPAIGN-15H.md` section 11).
Source: assessments/DISTANCE-TO-GOAL-2026-09-24.md, "What actually moves the number".

Moves distance row: 1 (the drop half -- `DISTANCE-TO-GOAL` item 1, the single largest move available). Expected
delta +6 to +12 of that item's +12 to +18, because the counterexample half is already decided and what remains
is the replacement.

WHY: the drop conjunct off the rank-one locus is FALSE at `M_0` (rows (FQ), (FW)) -- so item 1 of the distance
table cannot be moved by proving it. `CAMPAIGN-15H.md` section 10 records the phase-2 object as the
REPLACEMENT statement plus a route to `(RH)` that does not need coefficient-space genericity (the generic-Morse
route was killed, `A6.0`). Row (LB) has since written the field-point failure locus as EQUATIONS -- codimension
1 and proper -- and named the positive-measure obstruction region `S > sigma`. Nobody has yet asked what the
correction to the drop conjunct IS, and whether the corrected statement survives the very datum that refuted
the original.

DELIVERABLES:
(1) State the corrected drop statement -- the strongest form that is NOT refuted by row (FQ)'s `M_0` -- exactly,
    including its quantifiers, and say whether it is proved, refuted, or open.
(2) Decide it on the declared family of runs 2027-07-05-masa-fielded-direction and
    2027-08-21-masa-drop-locus-codim, or exhibit the exact datum that refutes the corrected form too.
(3) MANDATORY CONTROLS (reproduce, do not re-derive): row (FQ)'s `M_0` datum with maximal modulus exactly 0;
    row (LB)'s `{f1=0} union {f2=0}` with codimension 1 and NO declared datum on it; and the observation that
    `sigma - S` is negative at the two data where the field point is not a maximiser while that is NOT a
    certificate of failure.

HONEST BOUNDARY: a declared family only; a NEGATIVE result is a first-class outcome here and must carry its box
and exact counts; never report `min_i rho_i <= 0` as a failure of the drop; `thm:generic` stays conditional on
`(RH)`; do not write `thm:generic` unconditional.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the freeze is answered at symbolic scope. THE CORRECTION IS A CHANGE OF QUANTIFIER, and it is exact: c*(x) > 0 IF AND ONLY IF the second variation of F at x is negative definite on the tangent quotient, so THE DROP IS THE NON-DEGENERACY CONDITION (converse direction verified on exact rational data along M0 flat circle direction, where the chord ratio is exactly 0 at six displacements down to 10^-6; the Taylor-plus-compactness direction is stated). The strongest form NOT refuted by M0 is therefore the GENERIC one, (DROP-R): for every declared family the set of V having a degenerate maximiser is a PROPER algebraic subvariety, equivalently the drop holds on a dense open set. STATUS: PROVED in the declared family LB (n=2, J=M0, field shape (beta,0,alpha), 81-data box: the failure locus {f1=0} union {f2=0} has codimension 1, is proper, and NO declared datum lies on it), and OPEN IN GENERAL because (DROP-R) is EXACTLY (RH) non-degeneracy half. Family GDIR (run 2027-07-05-masa-fielded-direction) is NOT decided, and the reason is the record own scope: its off-axis verdict is a LOWER BOUND, so its true maximisers are not recorded; what is decided is that GDIR exhibits a single witness, not a codimension-0 region, so it does not refute (DROP-R). All five claims passed the battery (verified=5 failed=0 open=0)
- the criterion discharged by: C1, C2, C3, C4, C5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C5 frozen; G3 artifacts/out/DCR.json; G4 ar verify verified=5 failed=0 open=0; G5 review/REVIEW.md; G6 C1-C5; G7 ar anchor --met

## What the run established

The corrected drop statement is the GENERIC one: c* > 0 iff the second variation is negative definite, so the drop IS the non-degeneracy condition and its correct universal form says the failure set is a proper algebraic subvariety; proved in family LB (codimension 1, no datum on the locus), open in general because it is (RH), and not decided in family GDIR whose off-axis verdict is only a lower bound
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
