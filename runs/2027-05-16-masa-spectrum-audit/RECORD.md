# Run 2027-05-16-masa-spectrum-audit

| | |
|---|---|
| opened | 2026-09-25T06:22:07+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-spectrum-only-rows-audit` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T06:24:52+08:00 |

## The question, verbatim

> FROZEN QUESTION — spectrum-only-rows-audit
id: 2027-05-16-masa-spectrum-audit
Lane: symbolic (trust / audit line; exact rational arithmetic only).

WHY: Row (HO) proved that the maximiser family of the two-site functional is exactly {(Mb,b) : b in
rowspace(M)} and that the true invariant is the pair (rowspace, colspace) with the isometry — the singular
frames — NOT the spectrum; 72 matrices with identical spectral invariants carry 72 distinct families. (HO)'s
own declared consequence is that "any row reading a family's shape off a spectrum needs re-reading". This
question is that re-reading, and it is the trust line the window requires.

DELIVERABLES:
(1) Enumerate every landed row whose conclusion rests on a spectrum-only datum (the value sigma_1, the
    multiplicity k, the dimension k-1) and classify each as UNAFFECTED or NEEDS RE-READING.
(2) For every row classified NEEDS RE-READING, give the exact separating datum: two couplings with equal
    spectrum and DIFFERENT maximiser families, with the exact rational points.
(3) MANDATORY CONTROLS: (HO)'s diag(1,1,0) -> {(a,a)} against M0 -> {(a,sigma_x a)} separated at (e1,e1);
    row (GU)'s dim = k-1 law reproduced; the census 2179872 exact evaluations, 0 above 1, 1728 attaining 1.
HONEST BOUNDARY: an audit may NOT call a landed row a failure unless that row's own claim is actually false;
classification is not refutation, and a row that only states a shared value or dimension is unaffected.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 4 claims verified at symbolic scope: the spectrum-only rows are audited and all five are unaffected, with zero rows needing re-reading and one phrase-level caveat with its exact separating datum
- the criterion discharged by: S1,S2,S3,S4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 S1-S4 frozen; G3 artifacts/out/SPECTRUM_AUDIT.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 S1-S4; G7 ar anchor --met

## What the run established

Trust-line audit: FT, FU, GA, GU, GX all UNAFFECTED by run (HO); 0 rows need re-reading; one phrase-level caveat (GX ambient phrase) with the separating datum diag(1,1,0) vs M0 at (e1,e1); controls recomputed: D1 = 72, M0 = sigma_x on the plane, dim = k-1, census 2179872 / 0 / 1728
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
