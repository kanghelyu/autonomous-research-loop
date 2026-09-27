# Run 2027-05-28-masa-traceless-general

| | |
|---|---|
| opened | 2026-09-25T06:51:04+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-traceless-general-coupling` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T06:54:48+08:00 |

## The question, verbatim

> FROZEN QUESTION — traceless-general-coupling
id: 2027-05-28-masa-traceless-general
Lane: symbolic.

WHY: Row (HV) decided the traceless direction only at M0 (its second named residue is traceless deformations
of the GENERAL off-locus coupling). The mechanism it used -- trace 0 with det -(1+t^2), hence a REPEATED top
singular value -- is a spectral statement, so whether it transfers to a general M is the natural widening, and
it is unclaimed.

DELIVERABLES:
(1) Declare a box of traceless deformations of a general off-locus coupling M (for example
    M(t) = M + t(e1 e1^T - e2 e2^T) with M in SVD normal form or on the declared census), and decide for
    every datum whether the drop fails, with the exact modulus and maximiser set.
(2) Decide the spectral condition under which the mechanism transfers: is a repeated top singular value
    NECESSARY (as (HV)'s reading suggests) or only sufficient? Give the exact separating datum either way.
(3) MANDATORY CONTROLS: (HV)'s M0 verdict reproduced; row (HR)'s general bound s_1(s_1 + s_2) cited, not
    re-derived; the M0 spectrum (1,1,0); row (FT)/(GA)/(GM)'s {sigma_1 = sigma_2} failure locus.
HONEST BOUNDARY: min_i rho_i <= 0 is never a drop failure; name the box and do not generalise past it.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: for the physical-frame traceless deformation M(t) = M + t(e1 e1^T - e2 e2^T): on the class diagonal in the physical frame the singular values are exactly (|s_1+t|, |s_2-t|, |s_3|), so the drop fails exactly at the level crossing t = (s_2-s_1)/2 whenever (s_1+s_2)/2 >= |s_3| (and on the whole axis iff s_1+s_2 = 0) -- a SINGLE failing strength per datum, not an interval; the same spectrum (1,1,0) fails for EVERY t at M0 (sigma^2 = (1+t^2,1+t^2,0), reproducing (HV)) and only at t = 0 in the aligned frame, so (HV)'s trace/det mechanism is frame-specific and what transfers is the crossing of the two largest singular values; over all 169 declared data (aligned, rotated and M0) the failure test coincides with the repeated-top-singular-value test (20 failing, 149 holding), so the repetition is NECESSARY as well as sufficient on the box and the freeze's separating datum does not exist
- the criterion discharged by: L1, L2, L3, L4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 L1,L2,L3,L4 frozen; G3 artifacts/out/TRACELESSGENERAL.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 L1,L2,L3,L4; G7 ar anchor --met

## What the run established

The traceless widening: (HV)'s mechanism does not transfer as stated -- the frame decides, not the spectrum -- while the level crossing of the two largest singular values does, with the exact crossing strength (s_2-s_1)/2 on the aligned class; and a repeated top singular value is necessary and sufficient on the declared box
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
