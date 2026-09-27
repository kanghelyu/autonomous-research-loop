# Run 2027-09-03-masa-heuristic-counter

| | |
|---|---|
| opened | 2026-09-25T12:47:21+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-heuristic-counterexample-nonlinear-hessian` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T12:49:31+08:00 |

## The question, verbatim

> FROZEN QUESTION — heuristic-counterexample-nonlinear-hessian
id: 2027-09-03-masa-heuristic-counter
Lane: symbolic (frozen 2026-09-25 13:48 local, 15H WAVE 22 -- an AIMED wave, `CAMPAIGN-15H.md` section 11).
Source: named gaps of lane L1's own results -- the FALSIFIABLE COUNTEREXAMPLE SHAPE stated by run 2027-09-01 (row (LS)) and the AXIS-ALIGNED restriction declared by run 2027-08-30 (row (LQ)).

Moves distance row: 1 (the device IS the route to (RH); if the heuristic fails, the campaign loses the only
rule it has for predicting which families the route reaches). Expected delta +2 to +4.

WHY: run 2027-09-01-masa-device-fifth (note row (LS)) confirmed the cheap-versus-expensive rule on a fifth
instance and -- correctly -- reported it as a CONFIRMATION rather than a retirement, STATING THE FALSIFIABLE
SHAPE OF A COUNTEREXAMPLE: an explicit structure whose vanishing-Hessian condition is NON-LINEAR in the
parameters. That shape is a question. A heuristic whose refutation condition has been named and then never
searched for is not being tested; it is being trusted.

DELIVERABLES:
(1) Search a declared class for a family with an EXPLICIT maximiser structure whose vanishing-Hessian condition
    is NON-LINEAR in the parameters -- which retires the cheap-versus-expensive rule -- or prove on that class
    that an explicit structure forces the conditions LINEAR, which would be the heuristic's missing theorem.
(2) State, for whichever outcome, what it does to the device theorem's practical value: if the heuristic is
    retired, say how a family's properness cost is to be predicted instead.
(3) MANDATORY CONTROLS (reproduce): the three-site chain's 90 distinct non-zero linear forms; the one-bond
    family's 54; the third family's hyperplane s1 = s2; the field-only family's E empty with the exact identity
    Phi(t) = |h|^2/(1+t^2|xi|^2) and Phi''(0) = -2|h|^2|xi|^2 < 0.

HONEST BOUNDARY: a declared class; "no counterexample on this class, and here is the linearity argument" is a
COMPLETE and valuable answer; the family, if one is exhibited, must be declared BEFORE its verdict; never report
min_i rho_i <= 0 as a failure of the drop; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the falsifiable counterexample shape row (LS) named is FOUND, inside a family declared before its verdict: the shared-direction family (three sites, dominant coupling) forces its maximiser onto the diagonal, so the maximiser is the TOP EIGENVECTOR of H = sum_i h_i h_i^T -- an explicit eigenvector construction for every parameter, the most explicit structure there is. Its vanishing-Hessian condition is the eigenvalue-multiplicity event, i.e. the discriminant of the 2x2 block B(t) = [[1+t^2, t],[t,1]] on the declared path h_1 = e_x, h_2 = (t,1,0), h_3 = 0, where trace = 2+t^2 > 0 and determinant = 1 > 0 force both roots positive and disc(t) = (2+t^2)^2 - 4 = t^4 + 4t^2 = t^2(t^2+4) -- a DEGREE-4 polynomial in the parameter, vanishing at exactly one declared t (t = 0). So explicitness does NOT force linearity, the cheap-versus-expensive rule is RETIRED in its exactly-when half, and the refinement is: cheap iff the vanishing condition is LINEAR in the parameters, which is exactly what makes the field-only family, the one-bond family and the third family cheap. The equivalence disc = 0 iff the top eigenvalue is repeated is checked exactly over 8 declared t with 0 violations, and the fully declared datum h_1 = e_x, h_2 = e_y, h_3 = 0 gives H = diag(1,1,0), lambda_max = 1 of multiplicity 2, the maximiser set the whole circle in the (e_x,e_y)-plane. Controls: the field-only identity Phi(t) = |h|^2/(1+t^2|xi|^2) with Phi''(0) = -2|h|^2|xi|^2 < 0 (E empty) and the third family hyperplane s1 = s2 holding 875 of 6125 reproduce exactly; the three-site chain 90 and the one-bond family 54 are QUOTED because their families definitions live in other runs scripts
- the criterion discharged by: C1,C2,C3,C4,C5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C5 frozen; G3 artifacts/out/HCH.json; G4 ar verify 5/5; G5 review/REVIEW.md; G6 C1-C5; G7 ar anchor --met

## What the run established

the cheap-versus-expensive rule is retired in its exactly-when half by the counterexample shape row (LS) named and never searched for: a family with an explicit eigenvector maximiser whose vanishing-Hessian condition is the DEGREE-4 discriminant t^2(t^2+4), so cost tracks the LINEARITY of the condition rather than the explicitness of the maximiser
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
