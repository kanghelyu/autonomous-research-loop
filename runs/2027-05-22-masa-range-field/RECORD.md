# Run 2027-05-22-masa-range-field

| | |
|---|---|
| opened | 2026-09-25T06:45:19+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-range-general-with-field` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T06:49:20+08:00 |

## The question, verbatim

> FROZEN QUESTION — range-general-with-field
id: 2027-05-22-masa-range-field
Lane: symbolic.

WHY: Row (HR) decided the range of R for a GENERAL coupling M in SVD normal form (inf R = 0 attained iff
s_1 = s_2; sup R = s_1(s_1+s_2) attained iff s_2 = 0, otherwise approached at the puncture), and its own
stated boundary is that NO FIELD DATA is carried, so row (HA)'s field weighted identity is not combined with
that normal form. The combination is the natural next rung and is unclaimed.

DELIVERABLES:
(1) Decide the exact range of R for a general coupling M in SVD normal form WITH the field terms of row
    (HA)'s weighted identity present, on a declared box of magnitudes and spectra.
(2) Give the exact supremum/infimum as a function of the spectrum and the field weights, or the exact datum
    exhibiting a new extremal value; state whether the (HR) formula is recovered as the field -> 0 slice.
(3) MANDATORY CONTROLS: (HR)'s inf/sup pair with its attainment conditions; the declared spectrum
    (13/10, 4/5, 1/3) with bound 273/100; (HA)'s weighted identity reproduced as the pure-field slice; the
    M0 spectrum s = (1,1,0) giving 2.
HONEST BOUNDARY: min_i rho_i <= 0 is never reported as a drop failure; if the combination is only decidable
on a sub-box, name the sub-box and the excluded directions.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: combining row (HA)'s fielded functional F = (p^T M q)^2 + (h_a.p)^2 + (h_b.q)^2 with row (HR)'s normal form: (HR) is recovered exactly as the tau = 0 slice; at M0 with equal strengths the planar maximiser circle survives exactly while tau <= 1/sqrt2 along e_z (where the field term vanishes on the circle) and is beaten for tau > 1/sqrt2, while an in-plane axis beats it at every tau > 0; beyond the threshold the bound F <= (1-p3^2)(1-q3^2) + tau^2(p3^2+q3^2) is saturated only at p3^2 = q3^2 = 1, so the maximiser set collapses to the four axis points (+-e_z,+-e_z), every pair of which has D = 0, and hence R = 0 is NOT attained: the drop HOLDS with a positive modulus where (HR) had an attained infimum
- the criterion discharged by: K1, K2, K3, K4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 K1,K2,K3,K4 frozen; G3 artifacts/out/FIELDRANGE.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 K1,K2,K3,K4; G7 ar anchor --met

## What the run established

The field's axis and strength decide whether (HR)'s attained infimum 0 survives (e_z, tau <= 1/sqrt2: the circle is untouched) or is converted into a positive modulus (tau > 1/sqrt2, or any in-plane axis at tau > 0, where the maximiser set collapses to four axis points at mutual D = 0); the general (spectrum, weights) formula is not obtained and the freeze's alternative exact datum is delivered
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
