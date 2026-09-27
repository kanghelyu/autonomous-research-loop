# Run 2027-04-27-masa-ratio-monotone

| | |
|---|---|
| opened | 2026-09-25T02:20:13+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-offlocus-monotone-ratio` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T02:23:36+08:00 |

## The question, verbatim

> Row (GA) refuted monotonicity of the maximal drop modulus in the largest 2x2 minor, with the structural reason that the largest minor is a MAX while Cauchy-Binet makes the second elementary symmetric function a SUM; row (GO) then showed there is no positive radius in that distance at all, because the failure locus is the repeated-top-singular-value variety {sigma_1 = sigma_2}; and row (GP) showed the deciding quantity is the multiplicity of the top singular value. So the minor is the wrong coordinate -- but is the RATIO the right one? Question: on the declared pure-coupling boxes (two sites, field data declared zero, the same boxes rows (FT)/(GA) use, plus the diagonal class of row (GM)), decide whether the maximal modulus is monotone in the ratio sigma_2/sigma_1: is c*/(sigma_1^2/2) non-increasing in sigma_2/sigma_1, strictly so, or neither? Either give the exact monotone law (with its proof and the exact set on which strictness holds), or give exact REFUTING PAIRS -- two data with the ratio strictly increasing and c* strictly increasing -- with both exact moduli and the integer comparison that separates them. Mandatory controls: on the diagonal class c* = (sigma_1^2 - sigma_2^2)/2 must be reproduced; the rank-one end (ratio 0) must give c* = sigma_1^2/2; and the degenerate end (ratio 1) must give 0. Also report whether any monotonicity statement survives in a NORMALISED form (e.g. c* itself, c*/sigma_1^2, or c* against the ratio), and say which normalisation is the one the campaign's own statements use. Deliverable: the declared boxes, the monotonicity verdict with exact values or exact refuting pairs, the normalised comparison, and the three controls.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the ratio is the right coordinate in NORMALISED form and not otherwise: c*/(sigma_1^2/2) = 1 - r^2 exactly with r = sigma_2/sigma_1, non-increasing and strictly decreasing on the strictness set {0 <= r < 1}, with endpoints sigma_1^2/2 at r=0 and 0 at r=1; while c* ITSELF is not monotone in the ratio -- the exact refuting pair (1,9/10) ratio 9/10 c* = 19/200 against (10,19/2) ratio 19/20 c* = 39/8 = 975/200, integer comparison 975 > 19 over the denominator 200; the campaign normaliser is sigma_1^2/2 (row (FT) rank-one control); 3/3 claims verified
- the criterion discharged by: R1, R2, R3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 R1,R2,R3 frozen; G3 artifacts/out/MONOTONE.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 R1,R2,R3; G7 ar anchor --met

## What the run established

normalised law 1 - r^2 with its strictness set; the unnormalised refuting pair with both exact moduli; the campaign normaliser identified
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
