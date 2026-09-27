# Run 2027-06-26-masa-rank3-field

| | |
|---|---|
| opened | 2026-09-25T08:53:25+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-rank3-field-canonical-census` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-09-25T08:58:03+08:00 |

## The question, verbatim

> FROZEN QUESTION — rank3-field-canonical-census
id: 2027-06-26-masa-rank3-field
Lane: symbolic.

WHY: run 2027-06-21-masa-numeric-excess (note row (JB)) excluded rounding as the cause of the numeric
route's 1120 excess merges on the rank-2 sub-box, and its own boundary names exactly what is missing to
finish the job: "deciding the 1120 needs a rank-3 sub-box sweep ... neither exists in the campaign". So this
question is the missing instrument, not a new direction: the same sweep that settled the rank-2 part, applied
where the excess actually lives.

DELIVERABLES:
(1) On the declared rank-3 sub-box of D = {-1,0,1}^{3x3} (state the exact sub-box and its size), give the
    field-canonical count and the sigma_1-free count with EXACT Q(sqrt d) style keys, as the rank-2 sweep did
    (412 vs 290 there).
(2) Sweep the numeric route's tolerance at the same settings used before (3, 4, 5, 6 and 8 decimals) and state
    whether the numeric count is stable on the rank-3 sub-box -- i.e. whether the 1120 excess is a rounding
    artefact THERE as it was excluded on rank 2, or survives every tolerance.
(3) MANDATORY CONTROLS: row (JB)'s rank-2 numbers reproduced (sub-box 7536 matrices, field-canonical 412,
    sigma_1-free 290, numeric 290 at every tolerance); the full-box relation 12291 = 12323 - 32 and
    1152 = 12291 - 11139 = 32 + 1120 reproduced; and the rank split 1/338/7536/11808.

HONEST BOUNDARY: a sub-box statement is a sub-box statement -- say explicitly that this bounds the excess
where it was measured rather than explaining it in general; do not promote a numeric count to a verdict at any
tolerance; state the key convention (minimal polynomial of alpha plus a canonical vector) rather than assuming
it; min_i rho_i <= 0 is never reported as a drop failure; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **PARTIAL**
- terminal reason: the run's own deliverables (1) and (2) are delivered exactly: the declared rank-3 Q(sqrt d) sub-box R3Q (6048 of 11808) is censused with exact keys (337 field-canonical vs 328 real classes) and the numeric fingerprint sweeps stably at 79 over 3,4,5,6,8 decimals; the rank split 1/338/7536/11808 and the arithmetic 12291 = 12323 - 32, 1152 = 12291 - 11139, 1120 = 1152 - 32 are reproduced. PARTIAL because the freeze's mandatory control -- row (JB)'s rank-2 numbers (7536, 412, 290, numeric 290 at every tolerance) reproduced -- is NOT met: no canonical key constructible from the recorded definition reproduces them (this run's rank-2 real count is 519 and its numeric fingerprint 107 at every tolerance), and the recorded definition does not determine the key; the residue is named and the ISSUE is filed by the companion run 2027-06-27-masa-crossfield-test
- the criterion discharged by: L1, L2, L3, L4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 L1--L4 frozen; G3 artifacts/out/R3C.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 L1--L4; G7 ar anchor --met

## What the run established

the rank-3 stratum's Q(sqrt d) sub-box (6048 of 11808) is censused exactly -- 337 field-canonical vs 328 real classes, the cubic-root 5760 and the two-dimensional 960 named and excluded -- and the numeric fingerprint is stable at five tolerances, so the excess is not rounding on the rank-3 part either; the cited (JB) rank-2 control is not reproducible and is named as the residue
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
