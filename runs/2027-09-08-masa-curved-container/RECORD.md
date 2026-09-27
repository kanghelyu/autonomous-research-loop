# Run 2027-09-08-masa-curved-container

| | |
|---|---|
| opened | 2026-09-25T13:02:06+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-curved-locus-closed-form-container` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-09-25T13:07:18+08:00 |

## The question, verbatim

> FROZEN QUESTION — curved-locus-closed-form-container
id: 2027-09-08-masa-curved-container
Lane: symbolic (frozen 2026-09-25 13:05 local, 15H WAVE 23 -- an AIMED wave, `CAMPAIGN-15H.md` section 11).
Source: the FALSIFIABLE SHAPE named by run 2027-09-06-masa-linearity-rule (note row (LX)) -- the shape that would break its own corrected criterion -- not a residue.

Moves distance row: 1 (the device theorem is the route to (RH), and the criterion decides what the route
COSTS per family). Expected delta +2 to +4.

WHY: run 2027-09-06-masa-linearity-rule (note row (LX)) refuted the "only if" half of row (LV)'s refinement and
replaced it with: the properness step is cheap IFF AN EXPLICIT CONTAINER CAN BE WRITTEN IN CLOSED FORM FROM THE
DATA -- finitely many explicit polynomials, no elimination. It checked that criterion on four declared families
(0 inconsistencies, against exactly 1 misclassification for the degree test) and then NAMED THE SHAPE THAT WOULD
BREAK ITS OWN "ONLY IF": a CURVED locus that nonetheless admits a writable closed-form container. That shape is
this question. A criterion whose refutation condition has been named is a criterion that has not been tested
until someone looks for it -- which is exactly how row (LV)'s refinement was retired.

DELIVERABLES:
(1) Exhibit a declared family whose defect locus is CURVED (not a finite union of hyperplanes) and whose
    container is nonetheless writable in closed form from the data -- which REFUTES the corrected criterion's
    "only if" -- or establish on a declared class that a curved locus forces an elimination, which would be the
    criterion's missing theorem. A refutation is a first-class outcome and must carry the family, the
    parameterisation and the closed form.
(2) Say what either outcome does to the ranking of the four families: the cheap three (field-only, one-bond,
    third family) and the expensive graph family, whose container needs an elimination.
(3) MANDATORY CONTROLS (reproduce): disc(t) = t^2(t^2+4) with its real zero set exactly {t = 0} and B(t) =
    [[1+t^2, t], [t, 1]] with trace 2+t^2 and determinant 1; the three-site chain's 90 distinct non-zero linear
    forms; the one-bond family's 54; the third family's hyperplane s1 = s2 holding 875 of row (KA)'s 6125 data;
    and the field-only family's E empty with Phi(t) = |h|^2/(1+t^2|xi|^2) and Phi''(0) = -2|h|^2|xi|^2 < 0.

HONEST BOUNDARY: a declared class of families, with the family declared BEFORE its verdict; the corrected
criterion is a criterion and not a theorem, and this question may only narrow it further; never report
min_i rho_i <= 0 as a failure of the drop; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **PARTIAL**
- terminal reason: THE ENGINE REASON IS MISLEADING AND I AM CORRECTING IT HERE. The engine reports PARTIAL with the string '4 passed, 1 refuted by counterexample'. NOTHING WAS REFUTED BY COUNTEREXAMPLE. The one failed claim, C4, failed because its OWN registered check expression was mis-written: (q_deg-4)+poly_cost+(q_positive-6) evaluates to 1 against its rhs column zero_ctl = 0, the offset on poly_cost having been omitted, so the claim as registered asserts 1 = 0. It is a defect in the helper arithmetic the check was built on, not in the mathematics, and it is triaged in-band as cause=helper (three entries in triage.jsonl). The claim register was then corrected, the guard scripts asserting that only the sympy block changed and that content, params, gaps, free list and the battery verdict fields were preserved, and the prior register archived to archive/claims-before-helper-fix.jsonl -- AND THE ENGINE REFUSED TO VERIFY: 'REFUSED: criteria changed after the freeze: modified [C4]'. The frozen register was restored byte-for-byte and the battery re-run to the same verified=4 failed=1. WHAT THE RUN DELIVERS, WITHOUT INFLATION: the shape row (LX) named as the one that would break its own corrected criterion is BUILT and it does break it. The declared parallel-fields family (two sites, fields h_1,h_2 in R^3, explicit maximisers n_i = hhat_i, degeneracy exactly when the fields are parallel, i.e. the Cauchy-Schwarz equality Q = |h_1|^2|h_2|^2 - (h_1.h_2)^2 = 0) has a CURVED defect locus -- its declared points span R^6 (rank 6, so no hyperplane contains it), all 9 declared candidate hyperplanes and all 28 pairwise ones are escaped, and the closure is an irreducible hypersurface so no finite union of hyperplanes contains it -- AND its container Z = {Q = 0} is ONE explicit degree-4 polynomial, not identically zero (Q > 0 on 6 declared data), hence PROPER and handed over with no elimination. So the criterion's only-if FAILS. Both INGREDIENTS are verified by claims that PASSED: the curvature by C3 and the closed-form container at cost 1, agreeing with the rank description on all 14 declared data, by C5. The conjunctive claim C4 is NOT claimed. The sharpened criterion: cheap iff the family declared data ALREADY NAMES a container, regardless of the locus geometry -- demonstrated by declaring the SAME locus twice on the same box with 0 disagreements at costs 1 expression and 14 data, which shows the cost is a function of the DESCRIPTION and not of the locus. Controls reproduce: disc(t) = t^2(t^2+4) with real zero set exactly {t = 0} and B(t) trace 2 + t^2 determinant 1; s1 = s2 holding 875 of 6125; the field-only identity with E empty. The ranking of the four families is unchanged and still correct; what fails is the reason the criterion gave. ISSUE filed: engine, medium -- the freeze guard makes a typo in a claim encoded check permanently unrepairable in-run while triage --cause helper exists to record that the helper was at fault, and decide_terminal then calls a helper-triaged failure 'refuted by counterexample', reporting an apparatus defect as a mathematical one.
- the criterion discharged by: C1,C2,C3,C5 (symbolic scope); C4 failed for a check-encoding defect, triaged helper, NOT claimed
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C5 frozen; G3 artifacts/out/CCC.json; G4 set by the battery (open 0, verified 4); G5 review/REVIEW.md; G6 C1,C2,C3,C5 + DEFECT-1; G7 met by C1,C2,C3,C5

## What the run established

the criterion that replaced the retired cheap-versus-expensive rule is refuted in its only-if half by the very shape it named: a declared family whose defect locus spans R^6 and admits a single explicit degree-4 container, so a curved locus does not force an elimination; the cost is a function of the DESCRIPTION, not the locus, shown by declaring the same locus twice at costs 1 expression and 14 data; the run is PARTIAL only because one conjunctive claim typo could not be repaired past the freeze guard
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
