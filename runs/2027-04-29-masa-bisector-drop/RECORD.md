# Run 2027-04-29-masa-bisector-drop

| | |
|---|---|
| opened | 2026-09-25T02:12:22+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-bisector-drop-profile` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T02:15:45+08:00 |

## The question, verbatim

> Rows (GO) and (GP) identify ONE object behind two facts: the bisector {sigma_1 = sigma_2 > 0} is both the failure locus of the drop (row (GO): it is the repeated-top-singular-value variety, meeting the rank-one locus only at the origin, and no rank-one-distance radius separates it from the drop) and the ONLY off-locus place where a maximiser set can be degenerate (row (GP): dim = 2 on the rank-one locus, 1 on the bisector, 0 isolated iff sigma_1 > sigma_2). Row (FQ) decided the extreme bisector datum M0 (spectrum (1,1,0)) with no field: c* = 0 at every maximiser, and the certified field repairs it above a threshold. Question: DECIDE THE DROP ALONG THE WHOLE BISECTOR. On a declared box covering the bisector interior -- diagonal couplings diag(s,s,0) with s ranging over declared exact values, and where the box allows it general bisector data -- decide per datum (i) whether some maximiser admits a positive modulus and its exact value, or whether the modulus is identically zero; (ii) whether the FIELD repairs the bisector, i.e. whether there is a bisector analogue of the M0 threshold (a condition of the form sigma >= S(s), or a proof that no such single condition exists), with the exact values; and (iii) whether the repairing threshold is continuous as the datum tends to the rank-one locus, with the limit stated exactly. Mandatory controls: M0 must reproduce c* = 0 with no field and its own repairing threshold with the field; the rank-one limit must reproduce the campaign's positive result c* = t/2; and any bisector datum lying in the (FX)/(GJ) box must reproduce their thresholds. A negative answer -- the modulus identically zero along an interval of the bisector, with its exact parametrisation -- is the more valuable result and must carry the parametrisation. Deliverable: the declared box, the per-datum verdicts along the bisector, the exact values, the fielded condition or its refutation, the continuity statement, and the three controls.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: NEGATIVE ANSWER with parametrisation: on the bisector {sigma_1 = sigma_2} the maximiser set is the family {+-(a,a)}, so two distinct members share the value s^2 at positive displacement and the modulus is IDENTICALLY ZERO along the whole bisector (witness a=(1,0,0) against a=(3/5,4/5,0), value s^2 each, displacement 32/25, ratio 0); the FIELD repairs it by the single condition sigma >= S(s) = s^2 S0 (M0 control at (alpha,beta)=(1,3): S0 = 9/5, certificate closes on 289 points, sigma = 10 >= 9/5); and the threshold is CONTINUOUS at the rank-one limit with exact limit 0; 3/3 claims verified
- the criterion discharged by: B1, B2, B3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 B1,B2,B3 frozen; G3 artifacts/out/BISECTOR.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 B1,B2,B3; G7 ar anchor --met

## What the run established

bisector modulus identically zero with its parametrisation; fielded single condition sigma >= s^2 S0; threshold continuous at the rank-one limit
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
