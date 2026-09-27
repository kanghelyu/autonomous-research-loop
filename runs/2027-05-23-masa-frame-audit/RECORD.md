# Run 2027-05-23-masa-frame-audit

| | |
|---|---|
| opened | 2026-09-25T06:33:36+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-frame-using-rows-audit` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T06:39:20+08:00 |

## The question, verbatim

> FROZEN QUESTION — frame-using-rows-audit
id: 2027-05-23-masa-frame-audit
Lane: symbolic (trust / audit line; exact rational arithmetic only).

WHY: Row (HS) audited every landed row resting on a spectrum-only datum against a rule declared before the
audit and found ZERO rows needing re-reading -- but its own stated boundary is that the enumeration covers
rows which NAME the spectrum, so a row that USES the singular frames without naming the spectrum lies
outside that rule and would need its own audit. That is the complementary audit and it is unclaimed.

DELIVERABLES:
(1) Declare the rule before the audit: a row is FRAME-USING if its conclusion or its witness depends on the
    points, planes or identification of the SVD frames (U, V) rather than on the singular-value multiset.
(2) Enumerate every landed row that is FRAME-USING and classify each as SOUND or NEEDS RE-READING; give the
    exact rational datum for every row classified NEEDS RE-READING.
(3) MANDATORY CONTROLS: (HS)'s five spectrum-only rows reproduced as the complementary class; (HO)'s
    separating pair diag(1,1,0) -> {(a,a)} against M0 -> {(a, sigma_x a)} at (e1,e1); (GX)'s ambient first
    phrase and its separating pair; the census 2179872 / 0 above 1 / 1728 attaining 1.
HONEST BOUNDARY: classification is NOT refutation -- no landed row may be called a failure unless its own
claim is actually false; state explicitly that the two audits together cover only rows whose text names the
spectrum or the frames, and that a row naming neither is outside both.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the complementary frame-using audit: the rule declared before the reading yields exactly five frame-using rows, all sound, zero needing re-reading; the separating datum and the census reproduced exactly; one transcription defect found in the sibling audit's witness pair
- the criterion discharged by: F1, F2, F3, F4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 F1,F2,F3,F4 frozen; G3 artifacts/out/FRAME_AUDIT.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 F1,F2,F3,F4; G7 ar anchor --met

## What the run established

exactly five landed rows are frame-using (FV, HO, GX, GY, HU) and all are sound, with zero rows needing re-reading; the separating datum diag(1,1,0) vs M0 (same spectrum, different families, separated at (e1,e1), witness displacement 32/25, ratio 0) and the D1 census 2179872 / 0 above 1 / 1728 attaining 1 are reproduced exactly; the complementary audit found one transcription defect in the sibling audit's witness pair
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
