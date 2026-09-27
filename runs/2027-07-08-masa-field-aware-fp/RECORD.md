# Run 2027-07-08-masa-field-aware-fp

| | |
|---|---|
| opened | 2026-09-25T10:56:32+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-field-aware-fingerprint-census` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T11:00:46+08:00 |

## The question, verbatim

> FROZEN QUESTION — field-aware-fingerprint-census
id: 2027-07-08-masa-field-aware-fp
Lane: symbolic (trust line).

WHY: run 2027-06-26-masa-rank3-field-canonical-census (note row (JI)) settled WHY the numeric route over-merges
-- on the R3Q sub-box its fingerprint gives 79 classes at EVERY tolerance while the exact keys give 328, so the
merges are exact coincidences and the over-merging is STRUCTURAL (field-blindness), not numerical. That is a
diagnosis of the existing route. The constructive half -- a fingerprint that carries the field datum, and the
counts it produces -- has never been built, yet row (JB) and row (JI) both point at it.

DELIVERABLES:
(1) Define a numeric fingerprint that carries a field datum (a field-aware refinement of the recorded one),
    state its exact input and its tolerance behaviour, and give the counts it produces on a declared sub-box.
(2) Compare its counts against the EXACT counts on the same sub-box and against the recorded fingerprint's,
    so the reader can see which merges are removed and which remain; state whether it recovers the exact count
    or only narrows the gap.
(3) MANDATORY CONTROLS: row (JI)'s numbers reproduced (R3Q = 6048 = 1440 + 4608, exact 337 field-canonical
    against 328 sigma_1-free, recorded fingerprint 79 at every tau in {3,4,5,6,8}); the full-box arithmetic
    12291 = 12323 - 32 and 1152 = 12291 - 11139 = 32 + 1120 reproduced; and row (JH)'s REAL_EQ cited as the
    exact instrument this fingerprint is measured against.

HONEST BOUNDARY: a fingerprint is a heuristic, so NO count it produces may be promoted to a verdict -- the
exact counts are the verdict and this question is about how close a field-aware numeric route gets to them;
state the tolerance and never report a fingerprint count as determined; avoid naming any claim parameter after
a sympy singleton (a known trap this window); thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the recorded box, key and fingerprint reproduce and the field-aware and whole-key fingerprints are measured against them: the field tag removes 0 merges, the whole-key fingerprint gives 328 at every tau (exactly the exact sigma1-free real count), and it remains 9 short of the field-canonical 337 because that reading carries the (d, lambda) datum
- the criterion discharged by: A1, A2, A3, A4, A5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 A1,A2,A3,A4,A5 frozen; G3 artifacts/out/FAFC.json; G4 ar verify 5/5; G5 review/REVIEW.md; G6 A1-A5; G7 ar anchor --met

## What the run established

a field-aware fingerprint built and measured on row JIs box: the field datum removes 0 merges, the whole-key fingerprint reaches the exact sigma1-free real count 328 at every tau, and it is 9 short of the field-canonical 337; the over-merging is the missing line, not field-blindness
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
