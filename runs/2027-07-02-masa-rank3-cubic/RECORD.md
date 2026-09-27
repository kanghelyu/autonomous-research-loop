# Run 2027-07-02-masa-rank3-cubic

| | |
|---|---|
| opened | 2026-09-25T09:22:21+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-rank3-cubic-stratum-census` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T09:26:17+08:00 |

## The question, verbatim

> FROZEN QUESTION — rank3-cubic-stratum-census
id: 2027-07-02-masa-rank3-cubic
Lane: symbolic (trust line).

WHY: run 2027-06-26-masa-rank3-field-canonical-census (note row (JI)) censused exactly the rational-or-
quadratic half of the rank-3 stratum — the declared sub-box R3Q of 6048 data, giving 337 field-canonical
against 328 sigma_1-free classes with the numeric fingerprint pinned at 79 at every tolerance — and named the
remaining 5760 CUBIC data as outside its sub-box. So half of the rank-3 stratum, the half whose fields are
genuinely cubic, has no exact census, and row (JB)'s rank-2 key definition was shown to be under-specified.
This is the natural completion of the same census.

DELIVERABLES:
(1) Extend the exact Q(sqrt d)-key census to the 5760 cubic data of the rank-3 stratum, using keys whose
    construction is FULLY SPECIFIED (state the canonical vector and how the top eigenspace enters, since the
    under-specification of exactly those two choices is what made row (JB)'s 412/290 unreproducible).
(2) Give the field-canonical and sigma_1-free counts on that sub-box, and sweep the numeric fingerprint over
    the same tolerances {3,4,5,6,8} to say whether its over-merging there is rounding or structural.
(3) MANDATORY CONTROLS: row (JI)'s R3Q numbers reproduced (6048 = 1440 + 4608, 337 field-canonical, 328
    sigma_1-free, numeric 79 at every tolerance); the rank split 1/338/7536/11808 recomputed; and the four
    constructible keys of row (JB)'s qualification reproduced (519/594, 107/166, 49/77, 49/77) so the
    under-specification is visible rather than asserted.

HONEST BOUNDARY: if the cubic keys cannot be made fully specified, SAY SO and give the family of counts the
candidate keys produce rather than choosing one -- an under-specified key reported as a single number is the
defect this question exists to avoid; a sub-box statement is a sub-box statement; thm:generic stays
conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the cubic half of the rank-3 stratum is censused with a FULLY SPECIFIED key: the field datum (tr,s,dd) together with the root-selection rule 'the largest real root' (necessary since a cubic with three real roots does not name a root), the top eigenspace as its canonical line in the power basis (1,alpha,alpha^2) with alpha^3 = tr alpha^2 - s alpha + dd, and the canonical positive ray of W = M times that line; the rank split 1/338/7536/11808 and the rank-3 split 6048 + 5760 = 11808 are recomputed; on the 5760 cubic data the counts are 720 field-canonical and 720 sigma_1-free real (the field datum separates nothing there, every cubic key being irrational, so the cross-field rule never fires -- contrast R3Q's 337 vs 328) and the numeric fingerprint is 120 at every tolerance 3,4,5,6,8, so its coarsening is structural; the stated limitation is that two defining cubics of one field are counted separately, making the field-canonical count an upper count; 4/4 claims verified at symbolic scope, gates G0--G7 closed, anchor discharged
- the criterion discharged by: C1, C2, C3, C4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1--C4 frozen; G3 artifacts/out/CUB.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 C1--C4; G7 ar anchor --met

## What the run established

the 5760 cubic rank-3 data censused exactly with a fully specified key: 720 field-canonical = 720 sigma_1-free real classes (the field datum separates nothing there) with the numeric fingerprint stable at 120 over five tolerances, and 11808 = 6048 + 5760
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
