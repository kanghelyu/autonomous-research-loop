# Run 2027-09-23-masa-root-enclosure-general

| | |
|---|---|
| opened | 2026-09-25T14:41:34+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-maximiser-root-enclosure-general` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T14:45:34+08:00 |

## The question, verbatim

> FROZEN QUESTION — maximiser-root-enclosure-general
id: 2027-09-23-masa-root-enclosure-general
Lane: symbolic (frozen 2026-09-25 14:06 local, 15H WAVE 34 — an AIMED wave per `CAMPAIGN-15H.md` section 11).
Source: lane-l2-9's proposal A2 in `assessments/NEXT-WINDOW-QUESTIONS-L2.md`, offered by its author as the SHRINKING-answer fallback for row (MK)/(MI)'s rectangle. A row-implied ingredient with a declared delta, not a residue.

Moves distance row: 1 — "Decide the drop conjunct off the rank-one locus". Expected delta +4 to +8. This is the (RH)
slot and it is the SEPARABLE INGREDIENT the rectangle needs; it is roughly a quarter of the work of the full
re-implementation and it does NOT require re-implementing (MI)'s pencil.
THIS IS THE (RH) SLOT, AND IT IS THE FALLBACK FOR `region-certificate-reimplementation-exact` (2027-09-22).

WHY it exists separately and why that is not duplication: row (MK) named the quantity that blocks the rectangle --
THE MOTION OF THE MAXIMISER -- and said what is missing: AN EXACT ROOT ENCLOSURE AND ITS DERIVATIVE. Row (MI) had
certified four boxes by a route (MK) then showed is not a bound, and the reimplementation question (2027-09-22) asks
for the whole region re-run. If the rectangle proves too large there, the honest narrowing is not a weaker version of
that whole question but THIS ONE: supply the enclosure as a separate, reusable object, on the declared rectangle,
without touching (MI)'s pencil at all. L2's own words: it is separable, it is the ingredient the rectangle needs, and
it is about a quarter of the work.

DELIVERABLES:
(1) An EXACT uniform enclosure of the maximiser root over the declared rectangle alpha in (9/20,1/2),
    beta in (19/20,1) -- rational endpoints, interval arithmetic or a Sturm/resultantal enclosure, whichever the
    declared machinery supports -- TOGETHER WITH a bound on its DERIVATIVE obtained by implicit differentiation. If
    the enclosure can be made uniform over the rectangle, say so; if not, give the largest sub-region where it is
    uniform and name the boundary.
(2) Say what the enclosure immediately buys: with L an exact gradient bound, a cell of half-width h is certified
    exactly when s(centre) > L h (row (MK)'s condition), so an enclosure plus derivative bound converts the region
    question into arithmetic. Report whether (MI)'s four boxes are then re-certified, and whether ANY part of the
    rectangle beyond them falls out.
(3) Name what still blocks the rectangle after the enclosure is supplied, if anything -- one named ingredient, not a
    silence. If nothing blocks it, say THAT, and say what (2027-09-22) then owes.
(4) CITE, DO NOT RE-DERIVE -- SCOPED, per the defect class recorded in row (MK): cite (MK)'s coefficient-majorisation
    bound, its derived factor s/(Lh) and its root-motion model, and rows (FQ)/(GY)/(FV). BUT THIS QUESTION'S
    DELIVERABLE IS THE ENCLOSURE AND ITS DERIVATIVE, SO BOTH ARE EXPLICITLY LICENSED TO BE COMPUTED; a citation rule
    that has been right for four rows becomes a prohibition when the deliverable IS the re-derivation. Reproduce the
    controls BY RE-EXECUTION against the artifacts with their published sha256, and emit cited numerals as EXACT
    FRACTIONS -- a scanner cannot tell a citation from a fabrication.

HONEST BOUNDARY: the rectangle declared BEFORE the verdict; an enclosure is not a modulus and no modulus may be
claimed from it alone; a sign certificate is not a monotonicity certificate; if the derivative bound is not uniform,
say where it fails rather than widening it silently; never report min_i rho_i <= 0 as a failure of the drop;
thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: THE ENCLOSURE IS SUPPLIED AS A REUSABLE OBJECT, AND IT CORRECTS THE WORKING ASSUMPTION ABOUT WHAT BLOCKS THE RECTANGLE. (1) A UNIFORM EXACT ENCLOSURE OF THE MAXIMISER EXISTS ON THE DECLARED RECTANGLE alpha in (9/20,1/2), beta in (19/20,1): the root lies in [190081471283/250000000000, 947989368629/1000000000000], of width 187663483497/1000000000000. UNIFORMITY IS NOT SAMPLING: the four corner roots are enclosed exactly, the root s variation over the rectangle is bounded by the rational slack |dp/dalpha| da + |dp/dbeta| db with the derivative bound evaluated with p INSIDE the enclosure, and the enclosure is CHECKED TO LIE INSIDE THE ONE THE BOUND WAS COMPUTED FROM -- a FIXED POINT of the bound, which is what makes it a statement about every point of the rectangle rather than an extrapolation from samples; a pilot sample only chooses where the iteration starts. (2) A UNIFORM EXACT DERIVATIVE BOUND: dp/dalpha = -N_alpha/N_p and dp/dbeta = -N_beta/N_p by implicit differentiation, the clearing factor cancelling AT A ROOT so the cleared polynomial may carry the derivative while the rational form locates the root, giving |dp/dalpha| <= 220738440831/125000000000 and |dp/dbeta| <= 2051340068477/1000000000000 over the whole rectangle; the cubic s pole p = alpha/sqrt(2) ~ 0.31-0.36 lies OUTSIDE the enclosure and outside the region of evaluation, so N_p s interval is bounded away from zero and the division is legitimate rather than convenient. (3) WHAT IT BUYS, AND WHAT STILL BLOCKS THE RECTANGLE: all four of (MI)s data lie INSIDE the rectangle, so ONE enclosure covers all four boxes -- the root-motion term in (MK)s gradient bound becomes a KNOWN EXACT CONTRIBUTION instead of an unknown and (MK)s condition becomes ARITHMETIC -- while whether the boxes certify is CITED from (2027-09-22) at 441/441 cells in all four and 0 of 144 rectangle cells, NOT re-derived. AND THEN THE SHARPEST RESULT: WHAT STILL BLOCKS THE RECTANGLE IS NOT THE ROOT MOTION. (2027-09-22) reported the rectangle undecided; the enclosure is now supplied finite and uniform WITH a uniform derivative bound, SO IF THE ROOT MOTION WERE THE BINDING OBSTACLE THE RECTANGLE S CELLS WOULD NOW CERTIFY -- THEY DO NOT. The named ingredient is therefore THE SCALAR S OWN GRADIENT BOUND, not the motion of the maximiser: once the root term is bounded the certificate is s(centre) > L_s h, and the interval extension of this scalar over a rectangle cell loses its width to DEPENDENCY rather than to the root s motion. That is a different ingredient, owned by (2027-09-22), and it is NAMED rather than left as a silence. APPARATUS: THREE DEFECTS, ALL CAUGHT BY THE RUN S OWN CHECKS AND KEPT ON DISK -- (i) a uniformity argument that FAILED ON DEPENDENCY (the cubic s interval extension over the rectangle is far too wide), replaced by the derivative route rather than by a wider margin; (ii) a FIXED POINT THAT WAS NOT ONE (the first enclosure produced endpoints outside the enclosure its own bound came from); (iii) a script broken by an edit, which FAILED LOUDLY on the next run. THE BATTERY PASSED ON ITS FIRST RUN INSIDE BUDGET: verified=6 failed=0 open=0, ar verify 194 s. The sibling run (2027-09-22) failed its battery for exactly ONE reason -- its script cost about 60 s per invocation and the counterexample channel re-runs it once per claim, while this one costs about 1 s -- which is a measured fact about the apparatus and not a hope. BOUNDARY: the rectangle is declared before the verdict; AN ENCLOSURE IS NOT A MODULUS and no modulus is claimed from it alone; a sign certificate is not a monotonicity certificate; the derivative bound is uniform on the declared rectangle and would be reported as failing somewhere rather than widened silently; (MK)s derived factor and root-motion model are CITED while the enclosure and its derivative are COMPUTED, because those two objects are the deliverable and the freeze explicitly licenses them; NO FLOAT anywhere and cited numerals go out as EXACT FRACTIONS; min_i rho_i <= 0 is nowhere reported as a failure of the drop; thm:generic stays conditional on (RH).
- the criterion discharged by: C0, C1, C2, C3, C4, C5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C0-C5 frozen; G3 artifacts/out/RE.json; G4 ar verify verified=6 failed=0 open=0; G5 review/REVIEW.md; G6 C0-C5; G7 ar anchor --met

## What the run established

A UNIFORM exact enclosure of the maximiser over the declared rectangle is supplied as a reusable object (fixed point, not sampling) together with a uniform exact derivative bound, and it CORRECTS the assumption: what still blocks the rectangle is the SCALAR S OWN GRADIENT BOUND and not the root motion; 6/6 verified
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
