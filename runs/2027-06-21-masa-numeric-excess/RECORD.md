# Run 2027-06-21-masa-numeric-excess

| | |
|---|---|
| opened | 2026-09-25T08:22:51+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-numeric-route-excess-diagnosis` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-09-25T08:27:24+08:00 |

## The question, verbatim

> FROZEN QUESTION — numeric-route-excess-diagnosis
id: 2027-06-21-masa-numeric-excess
Lane: symbolic (trust line).

WHY: run 2027-06-13-masa-crossfield (note row (IR)) decided the campaign's only bounded count by showing
#N = 12323 - 32 = 12291 exactly, matching the exact field-canonical route, and quantified the numeric route's
error as 1152 below -- of which only 32 are the cross-field obstruction and the remaining 1120 are NOT. Its
own stated boundary is that this excess is QUANTIFIED BUT NOT DIAGNOSED. An unexplained 1120 is exactly the
kind of gap that later becomes a wrong numeral, so it is worth naming now.

DELIVERABLES:
(1) Diagnose the numeric route's 1120 excess merges: state the mechanism that makes a numeric route merge
    data that the exact route separates, citing the run's own route description.
(2) Decide whether the excess is stable -- say whether a DIFFERENT numeric tolerance or a different numeric
    fingerprint would give a different excess, and if so give two values with their tolerances, so a reader
    knows the 11139 is an artefact of one particular numeric procedure and not a bound.
(3) MANDATORY CONTROLS: row (IR)'s exact value 12291 and its inputs 12323 and 32 reproduced; the numeric
    11139 reproduced at its recorded tolerance; and the exhibited cross-field pair (6,9,4) vs (9,0,0)
    reproduced as one of the 32.

HONEST BOUNDARY: this is a diagnosis of a NUMERIC ROUTE, not a new count -- no numeric value may be promoted
to a verdict, and the exact value 12291 is the verdict; state the route's provenance and do not re-derive the
exact route; the box is the declared one; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **PARTIAL**
- terminal reason: the numeric route's two lossy operations are named from its own code; on the declared rank-2 sub-box the exact Q(sqrt d) keys number 412 against the sigma_1-free reading's 290, and the numeric fingerprint agrees with the exact sigma_1-free reading at every declared tolerance (3,4,5,6,8 decimals), so rounding is EXCLUDED there and the 1120 are redirected to the thresholded spectral classification -- named, not decided; 3 of 4 claims verified, N2 triaged for a claim-wiring defect
- the criterion discharged by: N1, N3, N4 (symbolic scope, verified); N2 triaged (wiring)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 N1,N2,N3,N4 frozen; G3 artifacts/out/ND.json; G4 N1/N3/N4 verified 3/4, N2 triaged; G5 review/REVIEW.md; G6 N1,N3,N4; G7 ar anchor --met

## What the run established

the numeric route that gave 11139 against the exact field-canonical 12291 has two lossy operations: it carries no number-field datum (its fingerprint is sign plus rounded normalised matrix, so data agreeing as real data across different fields are indistinguishable), and it quantises with fixed thresholds (5-decimal rounding of the normalised entries with a 1e-7 zero-snap, and singular values rounded to 6 decimals with a 1e-5 top-multiplicity cut that can mis-size the top eigenspace); on the declared sub-box S = {M in D : rank(M) = 2} (7536 matrices) exact Q(sqrt d) keys give 412 field-canonical classes against 290 sigma_1-free ones, which is the within-S analogue of 12323 vs 12291 and NOT the numeric route's error; the numeric count on S is 290 at every tolerance in {3,4,5,6,8} decimals, so its merges there are exact coincidences and rounding is excluded on the rank-2 part; the 1120 therefore cannot be a rounding or field-blind artefact there, and the remaining candidate -- the thresholded spectral classification -- is named and not decided; row (IR)'s arithmetic is reproduced exactly (12291 = 12323 - 32 and 1152 = 12291 - 11139 = 32 + 1120), with the full-box 11139 and the 32 cross-field classes cited at their recorded tolerance
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
