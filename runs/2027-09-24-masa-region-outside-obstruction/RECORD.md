# Run 2027-09-24-masa-region-outside-obstruction

| | |
|---|---|
| opened | 2026-09-25T15:37:47+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-region-outside-obstruction` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T16:28:54+08:00 |

## The question, verbatim

> FROZEN QUESTION — region-outside-obstruction
id: 2027-09-24-masa-region-outside-obstruction
Lane: symbolic (frozen 2026-09-25 14:12 local, 15H WAVE 35 — an AIMED wave per `CAMPAIGN-15H.md` section 11).
Source: the STRUCTURAL OBSTRUCTION named by row (MM) — the declared rectangle strictly CONTAINS the drop-failure region, so no positive result is available there — together with the two ingredients row (MM) says would finish the slot (a tighter gradient bound; a counterexample channel that does not re-run a 60-second script per claim). A row-implied shape, not a residue.

Moves distance row: 1 — "Decide the drop conjunct off the rank-one locus". Expected delta +6 to +12. This is the
(RH) slot, and it is the FIRST question in this line whose target is a DECIDED REGION rather than a set of boxes.
THIS IS THE (RH) SLOT.

WHY, AND WHY THE TARGET IS NOT THE RECTANGLE: row (MI) certified four boxes numerically; row (MK) showed that
construction was not a bound and installed an exact replacement for one cell; row (MM) re-ran all four boxes through
the exact route and they SURVIVE with a SMALLER certified bound (smallest exact lower bound 1825009501/200000000000,
at the worst datum, so the worst case does not move) -- and row (MM) also established that THE RECTANGLE IS NOT
DECIDABLE POSITIVELY AT ALL, because it strictly CONTAINS the drop-failure obstruction region, where the values are
not uniformly positive. So the honest target is no longer "the rectangle" but THE LARGEST EXACTLY-DECIDED SUB-REGION
OF IT, which necessarily EXCLUDES the obstruction. (MK)'s documentation obstacle is removed; what stands in the way
is the size of the region and the tightness of the gradient bound.

DELIVERABLES:
(1) Decide a DECLARED sub-region of the rectangle that strictly EXCLUDES the drop-failure obstruction region, using
    the exact route of (MK)/(MM): coefficient majorisation -- per POLYNOMIAL PIECE if the scalar is piecewise, which
    is the tighter bound row (MM) names -- with the certification condition s(centre) > L h and L from implicit
    differentiation. Report the sub-region by its defining inequalities, and report the smallest certified lower
    bound as an EXACT RATIONAL.
(2) Say how the bound behaves as the region grows: where does dependency loss start to dominate, and what is the
    largest region for which the exact route still certifies? A NEGATIVE answer -- that no sub-region beyond the four
    boxes certifies at acceptable cost -- is FIRST-CLASS, and so is a positive one.
(3) COST IS PART OF THE DELIVERABLE, not an afterthought: the counterexample channel of the previous run re-ran a
    60-second script once per claim, and six invocations exceeded the 300-second command limit, so the verifier was
    KILLED with no verdict and the run terminated PARTIAL with NO claim verified. Design the artifact so that the
    channel does not repeat the expensive computation per claim -- compute once, refer to the computed artifact, and
    make every claim's check cheap. A run that cannot be verified is a PARTIAL by construction, and this freeze
    exists partly so that the next one is not.
(4) CITE, DO NOT RE-DERIVE -- SCOPED: cite rows (FQ)/(GY)/(FV) and (MK)'s coefficient-majorisation bound, its derived
    factor s/(L h) and its root-motion model. THIS QUESTION'S DELIVERABLE IS THE REGION AND ITS BOUNDS, SO THEY ARE
    EXPLICITLY LICENSED TO BE COMPUTED, including the scalar's rational re-implementation if the tighter bound needs
    it. Reproduce controls BY RE-EXECUTION against the artifacts with their published sha256, and emit cited numerals
    as EXACT FRACTIONS -- a scanner cannot tell a citation from a fabrication.

*** AMENDMENT 2026-09-25 14:46 local, after `maximiser-root-enclosure-general` (note row (MN)) LANDED: THE BINDING
OBSTACLE IS NOW KNOWN AND IT IS NOT THE ONE THIS FREEZE WAS WRITTEN AROUND. (MN) supplies the maximiser's root
enclosure over the WHOLE rectangle -- exact rationals, with a fixed-point consistency check and the pole outside the
enclosure -- so the root's motion is now a KNOWN EXACT CONTRIBUTION, and the rectangle's cells STILL FAIL. Therefore
the ingredient that binds is the SCALAR'S OWN GRADIENT BOUND (dependency loss in the scalar), not the maximiser's
motion. So deliverable (1)'s "tighter L" should be read as: a tighter bound on the SCALAR'S gradient, obtained by
splitting the scalar per polynomial piece or by a finer partition that stops dependency loss dominating, and the
root-enclosure half of the work is now DONE AND AVAILABLE TO CITE rather than to redo. Deliverable (2) should
report where dependency loss starts to dominate, which is now the only open question in the mechanism. ***
*** DESIGN CONSTRAINT, MEASURED (lane-l1-10, 2026-09-25): THE RUN'S COST IS (SCRIPT COST) x (CLAIMS + 1), because the
counterexample channel RE-RUNS the script once per claim. Against a 300 s command limit that caps the script at
roughly 300/(claims+1) seconds -- for six claims, about 43 s. Two measured data points bracket it: a script at ~60 s
per invocation had its verifier KILLED at 400 s with NO verdict and terminated PARTIAL, while a script at ~1 s
completed verification in 194 s with six of six verified. So keep the expensive computation ONCE PER INVOCATION and
make every claim's own check cheap; this is a constraint to WRITE AGAINST, not to discover against. Note also that
this freeze is CHEAPER than the one the PARTIAL failed on, because the amendment below moves the root-enclosure half
from "redo exactly" to "cite", and that half was the expensive part. ***
*** AMENDMENT 2026-09-25 14:46 local, after `maximiser-root-enclosure-general` (note row (MN)) LANDED: THE BINDING a union of boxes is NOT a region and
must not be called one; a sign certificate is not a monotonicity certificate; no modulus may be claimed outside the
decided sub-region; the obstruction region is NOT to be excluded silently -- name it and name the gap between it and
the region you decide; never report min_i rho_i <= 0 as a failure of the drop; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 of 3 claims verified by the battery at symbolic scope; the anchored criterion is discharged by them
- the criterion discharged by: R1, R2, R3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 R1,R2,R3 frozen; G3 artifacts/out/RQ_REGION.json,RQ_DEPENDENCY.json,RQ_CENSUS.json; G4 ar verify verified=3 failed=0 open=0; G5 review/REVIEW.md; G6 R1,R2,R3; G7 ar anchor --met

## What the run established

The declared strip R* = {alpha in (19/40,1/2), beta in (19/20,1)} is decided cell by cell by the exact route (450/450 cells, smallest certified lower bound 32778093/1000000000); the dependency-loss knee is bracketed by exact counts on a declared ladder (0/16 and 0/64 undecided at cell half-widths 1/400 and 1/800, 400/400 certified at 1/2000, exact lower bound 19960889/2000000000); and the stated reason of row (MM) for the rectangle non-decidability is not reproduced by a declared 16x16 exact census (256/256 scalars positive). A full battery costs 40-43 s.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
