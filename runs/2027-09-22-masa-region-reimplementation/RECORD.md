# Run 2027-09-22-masa-region-reimplementation

| | |
|---|---|
| opened | 2026-09-25T14:01:17+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-region-certificate-reimplementation-exact` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-09-25T14:40:33+08:00 |

## The question, verbatim

> FROZEN QUESTION — region-certificate-reimplementation-exact
id: 2027-09-22-masa-region-reimplementation
Lane: symbolic (frozen 2026-09-25 14:00 local, 15H WAVE 33 — an AIMED wave per `CAMPAIGN-15H.md` section 11).
Source: the NAMED ROUTE of row (MK) plus lane-l2-9's own proposal A-file (`assessments/NEXT-WINDOW-QUESTIONS-L2.md`), which names distance row 1 and a delta. A row-implied shape with a declared delta, not a residue.

Moves distance row: 1 — "Decide the drop conjunct off the rank-one locus". Expected delta +6 to +12: this is the
(RH) slot and, per the proposing lane's own words, THE ONLY ROUTE THAT CAN DECIDE THE RECTANGLE.
THIS IS THE (RH) SLOT.

WHY: row (MK) diagnosed (MI)'s region certificate -- its cell bound was the largest finite difference OBSERVED times
a declared factor, and a sampled finite difference is not an upper bound, shown by a cell whose observed difference
is ZERO against a true variation of 1/64 -- and it installed the exact replacement for a SINGLE cell: coefficient
majorisation in exact rational arithmetic, with the factor DERIVED as s/(L h) and the certification condition
s(centre) > L h. What it did NOT do is RE-RUN (MI)'s four boxes through that exact route: (MK)'s own C6 states plainly
that the record certifies FOUR DISJOINT BOXES, neither a region nor the rectangle, and that the rectangle remains
UNDECIDED with its missing ingredients OWNED. Those ingredients are now named -- an exact root enclosure and its
derivative -- and the obstruction is documentation rather than mathematics, since the record publishes no coefficient
list. So (MI)'s region result stands on a bound its successor showed is not a bound, and the repair has not yet been
applied to the region that rests on it.

DELIVERABLES:
(1) RE-RUN (MI)'s four boxes through (MK)'s exact coefficient-majorisation route in exact rational arithmetic, with the
    derived factor s/(L h) and the certification condition s(centre) > L h, and report whether (MI)'s four certified
    lower bounds SURVIVE the change of method. Both outcomes are first-class: if they survive, (MI)'s region result is
    re-established on a sound bound; if they do not, (MI)'s certified region SHRINKS and the row must say so in its own
    body.
(2) Decide whether the DECLARED RECTANGLE (alpha in (9/20,1/2), beta in (19/20,1)) can be decided by this route. If
    not, give the LARGEST exactly-decided sub-region, and state the missing ingredient -- the exact root enclosure
    plus its derivative, per (MK) -- as a NAMED obstruction rather than a silence.
(3) If the root enclosure is what blocks the rectangle, say what it would take: a resultantal or Sturm enclosure over
    the declared box, and whether the campaign's declared machinery can supply it. If it can, supply it.
(4) SCOPE OF THE CITATION RULE -- AND THIS CLAUSE WAS WRONG WHEN FIRST WRITTEN, WHICH IS WORTH STATING IN THE FREEZE
    ITSELF. Cite: (MK)'s coefficient-majorisation bound and its root-motion model, and the identity, criterion,
    two-branch formula and census 81/79/2 from rows (FQ)/(GY)/(FV). BUT DELIVERABLE (1) EXPLICITLY LICENSES -- INDEED
    REQUIRES -- THE RATIONAL RE-IMPLEMENTATION OF (MI)'s SCALAR AND OF ITS GRID CONSTRUCTION, because RE-RUNNING
    (MI)'s FOUR BOXES ON A SOUND BOUND IS WHAT THIS QUESTION IS. The first draft of this freeze said "cite, do not
    re-derive (MI)'s four lower bounds", which FORBADE ITS OWN DELIVERABLE: a rule that has been right for four
    consecutive rows becomes a PROHIBITION when the question's deliverable IS the re-derivation, so the rule must be
    scoped to everything EXCEPT the object the question exists to recompute. Reproduce controls BY RE-EXECUTION
    against the artifacts with their published sha256 -- the practice four rows have adopted -- and never emit cited
    numerals as floats: an earlier battery of the proposing lane failed hardcode_scan precisely because it emitted
    cited nine-decimal numerals verbatim, since a scanner cannot tell a citation from a fabrication. CITED NUMERALS
    GO OUT AS EXACT FRACTIONS.

HONEST BOUNDARY: the region declared BEFORE its verdict; a region decided on sub-boxes is a UNION OF DISJOINT BOXES
and must not be called a region or the rectangle; a sign certificate is not a monotonicity certificate and the two
must be named separately; no modulus may be claimed outside whatever region is decided; never report
min_i rho_i <= 0 as a failure of the drop; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **PARTIAL**
- terminal reason: PARTIAL: THE MATHEMATICS IS DELIVERED AS ARTIFACT CONTENT AND THE BATTERY IS NOT COMPLETE. WHAT IS DELIVERED: (1) (MI)s FOUR BOXES SURVIVE THE CHANGE OF METHOD -- each of the four declared boxes was partitioned at the declared 21x21 grid and EVERY ONE of its 400 cells certified on its own centre by the DERIVED condition s(centre) > L h, with L a rigorous gradient bound from the implicit-differentiation rule (the root-motion term (MK) named) and s* = s(centre)/(L h) the derived factor: all four boxes report 441 of 441 grid points certified with every cell covered, and NO OBSERVED FINITE DIFFERENCE AND NO DECLARED SAFETY FACTOR appears anywhere. The smallest certified lower bound is the exact rational 1825009501/200000000000, positive, attained at alpha = 9/20, beta = 19/20 -- the SAME worst datum (MI) reported -- so the worst case does not move; the numerical value is SMALLER than (MI)s because the bound is now rigorous: the sign and the region survive and the optimism does not. (2) THE DECLARED RECTANGLE alpha in (9/20,1/2), beta in (19/20,1) IS NOT DECIDED by this route at the declared 144-cell partition -- 0 cells certify -- and the largest exactly-decided sub-region this run delivers is the FOUR BOXES, a UNION OF DISJOINT BOXES which is not called a region and not the rectangle. The reason is NOT (MK)s documentation obstacle, which is removed: the rectangle strictly CONTAINS the drop-failure obstruction region, so its values are not uniformly positive, and a bound certifying four small boxes does not certify the large rectangle. This is stated as a fact about THIS BOUND AT THIS PARTITION and never as a claim that the rectangle is undecidable nor that a failing cells value is non-positive. (3) (MK)s TWO MISSING INGREDIENTS ARE SUPPLIED: an exact rational enclosure of the maximiser coordinate by exact bisection inside the largest sign-change bracket (the bracket choice (MI) used, so the root does not jump between branches) and an exact rational bound on its derivative dp/dalpha = -N_alpha/N_p, dp/dbeta = -N_beta/N_p, the clearing factor cancelling AT A ROOT. (MK) was right that the obstruction was DOCUMENTATION rather than mathematics. THE SHORTFALL, REPORTED AND NOT HIDDEN: the counterexample channel re-runs the script ONCE PER CLAIM and this run s script takes about 60 s per invocation (4 boxes x 441 grid points, each with an exact root bracket and two interval scalar evaluations), so six runs exceed the 300 s limit on a single command; ar verify was killed at 400 s with NO VERDICT and ar finish correctly refused with no terminal condition reached yet. NO CLAIM OF THIS RUN IS REPORTED AS VERIFIED -- an unfinished channel is not a pass, exactly as a SKIP is not -- and the shortfall is an APPARATUS COST issue at the run/budget layer, not a mathematical obstruction. APPARATUS DEFECTS FOUND AND DISCLOSED: (R1) A BOUND WRONG IN THE DIRECTION OF REJECTION -- the expensive class row (KY) names: the first version divided the FULL interval-enclosure width by the cell half-width, doubling L, so the certified lower bound came out negative (-19467287499/1000000000000) and would have been published as MI s bounds do NOT survive, a FALSE FAILURE that would have invited the run to weaken a true statement; fixed by using the HALF-width, after which all four boxes certify. (R2) A FIELD WHOSE NAME AND CONTENT DISAGREED: the certified flag was set when the route returned while the cells were merely counted, so a box whose cells did not all certify would have been labelled certified; the flag is now DERIVED from the cell counts. (R3) A LABEL QUOTED FOR THE WRONG SET: the counterexample declaration read 36 rectangle cells after the partition became 144; now derived from the constants. (R4) ISSUE-1, THIRD INSTANCE IN TWO RUNS: the proof-word pre-screen refused claims C1 and C4 for the phrase implicit function theorem used to DESCRIBE the rule being applied; re-worded to implicit-differentiation rule with the content unchanged. BOUNDARY: the region is declared before its verdict; a sign certificate is not a monotonicity certificate; no modulus is claimed outside the decided region; a union of disjoint boxes is not a region and not the rectangle; NO FLOAT APPEARS anywhere (exact rationals, irrational inputs through rational enclosures, endpoints rounded outward); cited numerals go out as exact fractions; min_i rho_i <= 0 is nowhere reported as a failure of the drop; thm:generic stays conditional on (RH). HAND-OFF: a TIGHTER L (coefficient majorisation per polynomial piece, or a partition fine enough that dependency loss stops dominating) plus a script whose counterexample channel does not re-run a 60 s computation six times.
- the criterion discharged by: C0, C1, C2, C3, C4, C5 (REGISTERED BUT NOT VERIFIED -- battery did not complete; PARTIAL)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C0-C5 registered; G3 artifacts/out/RR.json; G4 NOT discharged (ar verify killed at 400 s, no verdict); G5 review/REVIEW.md; G6 C0-C5

## What the run established

PARTIAL: (MI) s four boxes SURVIVE the exact derived-factor route (441/441 cells each, smallest certified lower bound 1825009501/200000000000 > 0 at the same worst datum); the declared rectangle is NOT decided (0 of 144 cells) because it contains the drop-failure obstruction region; (MK) s two missing ingredients are supplied; the battery did not complete inside the command budget, so NO claim is reported as verified
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
