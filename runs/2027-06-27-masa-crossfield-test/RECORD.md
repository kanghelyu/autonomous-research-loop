# Run 2027-06-27-masa-crossfield-test

| | |
|---|---|
| opened | 2026-09-25T08:43:54+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-cross-field-real-equality-test` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T08:52:49+08:00 |

## The question, verbatim

> FROZEN QUESTION — cross-field-real-equality-test
id: 2027-06-27-masa-crossfield-test
Lane: symbolic.

WHY: run 2027-06-21-masa-numeric-excess (note row (JB)) names this instrument as the second half of what is
missing: "deciding the 1120 needs ... an exact cross-field real-equality test -- neither exists in the
campaign". The campaign already knows how to decide a cross-field merge when both sides are given by their
own fields (row (IR) did it for 32 classes with exact rational keys); what it lacks is a general test that
decides whether two data with DIFFERENT fields give the same REAL maximiser -- the question the numeric route
answers only by rounding, which is why it is not evidence.

DELIVERABLES:
(1) State and implement an exact test that, given two data with possibly different number fields, decides
    whether their maximiser families agree as real objects -- and say what it returns when the fields are
    different and the agreement is accidental.
(2) Apply it to the rank-2 sub-box sweep's candidates, or to a declared sub-box where the numeric route
    over-merges, and state whether the excess survives the exact test.
(3) MANDATORY CONTROLS: row (IR)'s 32 cross-field merge classes reproduced as merges by the test; the
    full-box exact value 12291 and its inputs 12323 and 32 reproduced; and row (JB)'s witness sqrt2/2 = 1/sqrt2
    reproduced as an ACCIDENTAL agreement the test must handle correctly.

HONEST BOUNDARY: this is an instrument, so state its exact domain and what it does NOT decide; an accidental
real agreement is not a merge in the field-canonical sense, and conflating the two is precisely the numeric
route's error -- keep the two readings separate and never mix their numbers; thm:generic stays conditional on
(RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the exact cross-field real-equality test is stated and implemented on the campaign's quadratic key class with its domain and refusals explicit; row (IR)'s 32 merge classes are reproduced by an independent census; the rank-2 application and the arithmetic controls are delivered; 4/4 claims verified at symbolic scope, gates G0--G7 closed, anchor discharged
- the criterion discharged by: K1, K2, K3, K4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 K1--K4 frozen; G3 artifacts/out/XFT.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 K1--K4; G7 ar anchor --met

## What the run established

an exact test decides real agreement of two maximiser-family keys across different quadratic number fields (different fields agree iff both are rational), row (IR)'s 32 merge classes are reproduced, and the cited 412/290 on the rank-2 sub-box are shown not to be reproducible from the recorded key definition
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
