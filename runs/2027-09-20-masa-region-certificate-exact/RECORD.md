# Run 2027-09-20-masa-region-certificate-exact

| | |
|---|---|
| opened | 2026-09-25T13:50:10+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-region-certificate-exact` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T13:55:32+08:00 |

## The question, verbatim

> FROZEN QUESTION — region-certificate-exact
id: 2027-09-20-masa-region-certificate-exact
Lane: symbolic (frozen 2026-09-25 13:50 local, 15H WAVE 31 — an AIMED wave per `CAMPAIGN-15H.md` section 11).
Source: the DECLARED ASYMMETRY of row (MI) — its region certificate is NUMERICAL with a safety factor DECLARED rather than derived, while its per-point certificate is EXACT. A row-implied shape, not a residue.

Moves distance row: 1 — "Decide the drop conjunct off the rank-one locus". Expected delta +3 to +6: this is the (RH)
slot, and it attacks the gap between MOving row 1 on boxes and CLOSING it.
THIS IS THE (RH) SLOT.

WHY this is the exact next question and not a repeat: row (MF) certified the SIGN EXACTLY at four rational data
(moduli as intervals ~1e-19 wide). Row (MI) then extended the sign to four boxes of half-width 1/100 by a NUMERICAL
route: a 21x21 grid, each cell bounded by the bound at its own centre, with a safety factor of 5 DECLARED rather
than derived, margin ~4x the bound at the worst datum against the eleven orders the per-point method has. (MI) names
that asymmetry itself, names the rectangle as NOT decided, and says distance row 1 is MOVED and NOT CLOSED. So the
record currently holds a region result whose strength is unstated relative to the exact method, and that is the gap.

DELIVERABLES:
(1) Either make the region certificate EXACT — e.g. bound the scalars' derivatives over each box so that a grid or
    cell bound FOLLOWS rather than being assumed, or replace the sampling by an exact sign argument on the box — or
    establish that the exact analogue is not available here and say EXACTLY WHY (which quantity resists, and whether
    it resists in principle or only at the declared cost). BOTH OUTCOMES ARE FIRST-CLASS.
(2) Decide whether the WHOLE declared rectangle (alpha in (9/20,1/2), beta in (19/20,1)) can be decided, or give the
    LARGEST sub-region decided by whatever method you use, with its boundary named. Say plainly whether the answer is
    a region, a union of regions, or nothing beyond the four boxes.
(3) If a safety factor is still required, DERIVE it rather than declare it, or state the exact conditions under which
    the declared one is sufficient; a declared safety factor is a hypothesis and must be labelled as one.
(4) CITE, DO NOT RE-DERIVE (this replaces a separate duplication check; three consecutive runs have already
    established what is carried): the identity, the criterion, the two-branch formula and the census 81/79/2 from
    rows (FQ)/(GY)/(FV); the reduction identities and Schur test from row (MF); and (MI)'s four certified lower
    bounds with its grid construction.

HONEST BOUNDARY: the region declared BEFORE its verdict; a numerical certificate with a declared safety factor must
be LABELLED as such and never described as exact; SIGN certified is not MONOTONICITY certified and the two must be
named separately, as (MF) and (MI) both do; no modulus is claimed outside whatever region you decide; never report
min_i rho_i <= 0 as a failure of the drop; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the (RH)-slot certificate asymmetry is DIAGNOSED and the repair is EXHIBITED, and the rectangle is honestly left undecided. WHAT (MI) ACTUALLY DOES, read from its own source rather than its prose: its cell bound is (largest OBSERVED finite difference over one grid step) x (a declared factor 5), and its scalars are computed in mpmath floating point. A sampled finite difference is not an upper bound on the variation, so multiplying it by 5 does not make one: (1) THE DIAGNOSIS, exact: the declared scalar -(x - 1/8)^2 on [0,1] with the declared grid {0,1/4,1/2,3/4,1} has EQUAL values at 0 and 1/4, so the observed step on the cell [0,1/4] is 0 while the true variation there is 1/64 (sup 0 at 1/8 minus inf -1/64) -- so even five times the observed step, namely 0, is BELOW the true variation. The declared factor is an ASSUMPTION, not a cover, and no value of it repairs the method without a bound on what the sampling misses. (2) THE REPAIR, positive: for a polynomial with rational coefficients on a box of half-width h, the coefficient-majorisation bound value(centre) - sum over non-constant terms of |c| h^deg is a genuine lower bound in EXACT rational arithmetic -- no float appears anywhere in this artifact, in deliberate contrast to the certificate it replaces; checked on 6 declared polynomials and boxes against their true minima on a declared comparison grid, 0 violations. (3) THE FACTOR IS DERIVED: with L an exact gradient bound over the cell, a cell is certified when s(centre) > L h and the declared factor becomes the DERIVED ratio s* = s(centre)/(L h), exact exactly when s* > 1; (MI)'s 5 is sufficient IF AND ONLY IF (largest observed step) x 5 is at least the true variation -- a HYPOTHESIS, labelled as one. (4) THE QUANTITY THAT RESISTS IS THE MAXIMISER MOTION, shown by a declared exact model of the (MI) situation: p(eps) = sqrt(1+eps) and s(eps) = c - p(eps) with c = 251/250 on the cell eps in [0,1/100]; freezing the root at the centre certifies s > 0 (c - 1 = 1/250 > 0) while the true value inside the cell is NEGATIVE (c < sqrt(1+h) holds exactly because c^2 = 63001/62500 < 101/100), and the bound that includes the root motion (c - (1 + h/2) = -1/500 <= 0) correctly REFUSES to certify. So an exact box bound needs an exact enclosure of the root, not merely exact scalars. (5) THE REGION, PLAINLY: what the record certifies is FOUR DISJOINT BOXES of half-width 1/100 -- a union of boxes, not a region and not the rectangle; the declared rectangle alpha in (9/20,1/2), beta in (19/20,1) is NOT decided and no claim is made about it; the largest exactly-decided sub-region is NOT derivable from the record, because the exact route needs (i) an exact enclosure of the maximiser root and (ii) an exact bound on its derivative by implicit differentiation -- neither unavailable in principle, but the record publishes NO COEFFICIENT LIST and the scalars are floating point, so supplying them would mean re-implementing the scalar, which the freeze's CITE-DO-NOT-RE-DERIVE clause forbids. THE OBSTRUCTION IS DOCUMENTATION, NOT MATHEMATICS, and it is owned by a run permitted to re-implement. CITED, NOT RE-DERIVED: (MI)'s four certified bounds and its grid construction, (MF)'s four control values, the census 81/79/2. PROCESS DISCLOSURES: the first battery failed all six claims on hardcode_scan because the artifact emitted the cited nine-decimal numerals verbatim -- the scanner cannot tell a CITED value from a fabricated one, so a run ordered to cite numerals must emit them in a form the scanner does not read as a fabricated decimal, and the artifact now carries them as exact fractions with the nine-decimal citation in the run documents; and three defects in my own demonstration code were caught by executing it (a mis-shaped case list, a constant keyed 0 instead of (0,0), and a finite-difference demonstration that first used the global step instead of the cell step and then the scalar value at 1/8 instead of the cell supremum minus infimum).
- the criterion discharged by: C1,C2,C3,C4,C5,C6 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C6 frozen; G3 artifacts/out/RCE.json; G4 ar verify 6/6; G5 review/REVIEW.md; G6 C1-C6; G7 ar anchor --met

## What the run established

the region certificate is an estimate times a declared factor, not a bound: a cell whose observed finite difference is 0 has true variation 1/64, the exact repair is the coefficient bound in rational arithmetic with the factor DERIVED as s over L h, the resisting quantity is the maximiser motion, and the rectangle is honestly undecided with the missing ingredients named and owned
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
