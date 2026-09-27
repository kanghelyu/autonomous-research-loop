# Run 2027-09-06-masa-linearity-rule

| | |
|---|---|
| opened | 2026-09-25T12:55:36+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-linearity-replaces-explicitness-rule` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T12:57:23+08:00 |

## The question, verbatim

> FROZEN QUESTION — linearity-replaces-explicitness-rule
id: 2027-09-06-masa-linearity-rule
Lane: symbolic (frozen 2026-09-25 14:10 local, 15H WAVE 23 -- an AIMED wave, `CAMPAIGN-15H.md` section 11).
Source: the REFINEMENT offered by run 2027-09-03-masa-heuristic-counter (note row (LV)) when it retired the cheap-versus-expensive rule's 'exactly when' half.

Moves distance row: 1 (the device's practical value depends on predicting, per family, what properness
costs; the rule that did that has just been retired in its "exactly when" half). Expected delta +2 to +4.

WHY: run 2027-09-03-masa-heuristic-counter (note row (LV)) RETIRED the cheap-versus-expensive rule in its
"exactly when" half, by exhibiting a family with the MOST explicit maximiser structure there is (a dominant
coupling forcing the maximiser onto the diagonal, so the problem is a top-eigenvector problem, explicit for every
parameter) whose vanishing-Hessian condition is nonetheless NON-LINEAR -- disc(t) = t^2(t^2+4), degree 4. It
offered a REFINEMENT rather than a shrug: the properness step is cheap IFF THE VANISHING CONDITION IS LINEAR IN
THE PARAMETERS. A refinement offered as a replacement is a claim, and this question tests it.

DELIVERABLES:
(1) Prove or refute: for a declared family with explicit maximisers, the properness step is cheap (a finite list
    of linear forms, no certificate) IF AND ONLY IF the vanishing-Hessian condition is LINEAR in the parameters.
    A refutation is first-class and must carry the family, the parameterisation and the exact condition.
(2) If the "only if" fails, state the corrected criterion, or say exactly what remains true of the three cheap
    families of row (LP).
(3) MANDATORY CONTROLS (reproduce): the three-site chain's 90 distinct non-zero linear forms; the one-bond
    family's 54; the third family's hyperplane s1 = s2; the shared-direction family's disc(t) = t^2(t^2+4) and
    the eigenvalues of B(t) = [[1+t^2, t], [t, 1]] with trace 2+t^2 and determinant 1.

HONEST BOUNDARY: a declared class of families; "the refinement holds on this class, and here is where it might
fail" is a complete answer; a family must be declared BEFORE its verdict; do not promote the refinement to a
theorem without the proof; never report min_i rho_i <= 0 as a failure of the drop; thm:generic stays conditional
on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the refinement of row (LV) is TESTED and its ONLY-IF half is REFUTED, by row (LV) OWN family on its OWN declared path, declared before the verdict as the freeze requires. The refutation: for the shared-direction family on the path h_1 = e_x, h_2 = (t,1,0), h_3 = 0 the vanishing-Hessian condition is disc(t) = (2+t^2)^2 - 4 = t^4 + 4t^2 = t^2(t^2+4), a DEGREE-4 polynomial in the parameter (non-linear), while its defect locus over the REALS is EXACTLY {t = 0} because t^2 + 4 > 0 for every real t -- the zero set of the SINGLE LINEAR FORM t. So the properness step is a finite list of linear forms with no certificate, which is the freeze OWN definition of cheap, while the condition is not linear: one counterexample settles a biconditional. The mechanism is exact: the DEGREE of a polynomial can far exceed the extent of its REAL defect locus, so the refinement was reading the wrong quantity. THE CORRECTED CRITERION: the properness step is cheap if and only if an EXPLICIT CONTAINER can be written in CLOSED FORM from the data (finitely many explicit polynomials, no elimination); a finite list of linear forms is the sufficient special case the freeze calibrated on. Checked on 4 declared families: the corrected criterion classifies all consistently (0 inconsistencies) while the degree test misclassifies exactly 1 (row (LV) own). What remains true of row (LP) three cheap families: each has a closed-form container and for those three the closed form happens to be linear, which is why the refinement looked right on the sample it was drawn from. The IF half SURVIVES as the degree-one special case. Controls reproduce: disc(t) = t^2(t^2+4) verified as an identity on the declared t with 0 violations and non-negative everywhere, B(t) = [[1+t^2, t],[t,1]] with trace 2 + t^2 and determinant 1 and B(0) = diag(1,1) with the double eigenvalue 1, and the third family hyperplane s1 = s2 holding 875 of 6125 as a single linear form. The three-site chain 90 and the one-bond family 54 are QUOTED
- the criterion discharged by: C1,C2,C3,C4,C5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C5 frozen; G3 artifacts/out/LRR.json; G4 ar verify 5/5; G5 review/REVIEW.md; G6 C1-C5; G7 ar anchor --met

## What the run established

the refinement that replaced the retired cheap-versus-expensive rule is itself refuted in its only-if half by the very family that produced it: a degree-4 condition whose real defect locus is a single point, hence a single linear container -- so cost follows the CONTAINER, not the degree, and the corrected criterion is closed-form writeability of the container
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
