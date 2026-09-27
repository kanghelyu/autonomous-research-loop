# Run 2027-02-25-masa-margin-sign-2d

| | |
|---|---|
| opened | 2026-09-24T21:59:09+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-margin-sign-slice-2d` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T22:05:55+08:00 |

## The question, verbatim

> Row (ES) (run `ar-run-masa-margin-sign-measure`) measures the `min_i rho_i > 0` stratum on a DECLARED one-dimensional slice, getting exactly `26 of 11664` slices for the star (`0.00098484994440695642719`) and for the path (`0.0010277995610391116862`). Extend the measurement to a genuinely 2-dimensional declared region (state it: two couplings free on a rectangle, other data as row (DS) declares), give the exact area or exact rational bounds on it in each of the two margin readings of rows (BK)/(BL), and decide whether the stratum's measure is positive in both readings or only in one. The measurement must be exact, not sampled.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3/3 claims verified at symbolic: the corrected sign test, the cap identity, and the two-reading two-dimensional measurement with the exact naive fraction and the bracketed corrected areas
- the criterion discharged by: S1, S2, S3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 criteria frozen (S1..S3); G3 artifacts/out/MS2.json (+MS2.probe); G4 ar verify verified=3 failed=0 open=0; G5 review/REVIEW.md; G6 S1..S3; G7 anchor --met S1..S3

## What the run established

on the declared rectangle the {min_i rho_i > 0} stratum has positive measure in BOTH readings of rows (BK)/(BL): exactly 1/16 for the coupling-independent naive reading, and in [0.0029555,0.0029832] (star) / [0.0030837,0.0031121] (path) for the corrected one, about twenty times smaller
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
