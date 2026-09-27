# Run 2027-04-28-masa-fielded-general

| | |
|---|---|
| opened | 2026-09-25T02:16:31+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-offlocus-fielded-locus-general-sigma` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T02:19:19+08:00 |

## The question, verbatim

> Row (FV) proved the identity F(x) - F(y) = sigma*D(x,y) + Psi(x) - Psi(y) at the field tuple for EQUAL field magnitudes (sigma = |h_a|^2 = |h_b|^2), hence the exact criterion "x is a maximiser iff S_centred <= sigma, and then c* = sigma - S_centred"; and it named its own boundary explicitly: with UNEQUAL field strengths the identity becomes a WEIGHTED displacement, so the single-modulus form is sharp only for equal magnitudes, and the per-site form is named rather than claimed. Rows (FX) and (GJ) then decided the equal-magnitude threshold surface exactly (c*(lambda) = max(0, lambda^2 - 1/2) along e_z; the in-plane closed form S = 2c^2 for s <= c and 1/(2 s^2) for s >= c; the switch exactly at s = c). Question: CLOSE (FV)'s NAMED BOUNDARY -- decide the drop for UNEQUAL field strengths. On a declared box (two sites, a declared coupling set, field vectors h_a, h_b of unequal declared magnitudes and declared rational axes), decide per datum whether the field tuple is a maximiser and what the exact maximal modulus is; produce either the exact criterion in the weighted-displacement case or an exact REFUTATION that no single-modulus form exists there (with the datum and both candidate values). Mandatory controls: the equal-magnitude case must reproduce c* = sigma - S_centred; the (FX)/(GJ) thresholds 1/sqrt(2) at e_z and 1 at (1,0,1)/sqrt(2) must be reproduced as the equal-magnitude slice; and off the stopping loci the field point must fail exactly as (GJ) has it. Deliverable: the declared box, the exact criterion or the exact refutation, the per-datum table, and the three mandatory controls.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the unequal-strength boundary is closed: the weighted identity F(x)-F(y) = sum_i |h_i|^2 d_i + Psi(x)-Psi(y) holds for ARBITRARY field vectors (so the unweighted single-c form is the equal-strength special case); with the declared zz coupling the per-site moduli are the exact constants |h_i|^2+1; and the single-c form EXISTS and is exact but is NOT SHARP there -- at (|h_a|^2,|h_b|^2) = (25,9) the per-site pair is (26,10) against the single 10, a deficit of exactly 16; 3/3 claims verified
- the criterion discharged by: F1, F2, F3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 F1,F2,F3 frozen; G3 artifacts/out/FIELDED.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 F1,F2,F3; G7 ar anchor --met

## What the run established

weighted identity for arbitrary strengths; per-site pair exact; the single-c form is exact but not sharp, with both candidate values and the deficit 16
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
