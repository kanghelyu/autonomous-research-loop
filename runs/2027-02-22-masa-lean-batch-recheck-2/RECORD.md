# Run 2027-02-22-masa-lean-batch-recheck-2

| | |
|---|---|
| opened | 2026-09-24T20:58:58+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-vline-lean-batch-recheck-2` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T21:17:16+08:00 |

## The question, verbatim

> Batch re-check of the second wave of kernel runs, by reading rather than trusting. Take the kernel-scope runs landed after the first batch (`klocal-k4-drop`, `elim-degree-kernel`, `drop-char-sharp-radius`, `ratio-R-general`, `sigma-half-optimality`, `klocal-assembly-k3` if not already audited, `sqrt-vs-linear-sharp`, `per-site-n5-ladder`, `drop-char-quantitative`, `modulus-optimality-general`, `kappa-half-sharpness`, plus any kernel run landed since) and for each: (a) re-compile `lean/round1/C1.lean` with `flock /tmp/masa-lean.lock lake env lean` and report the exact error count and `warning:` count; (b) compare every claim's registered `lean.statement` with the declaration as written in the file and report mismatches; (c) report any claim whose prose asserts a class-level statement while its declaration decides a single datum (the border the first batch found in claim S1). Give a table, and file a `question`-layer issue for each finding.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3/3 claims verified at symbolic scope; the anchored by-reading criterion is discharged
- the criterion discharged by: R1,R2,R3 (by-reading re-check: recompile counts, statement fidelity, class-level scan)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 R1..R3 frozen; G3 artifacts/out/LEANCHECK2.json; G4 ar verify 3/3 verified; G5 review/REVIEW.md; G6 R1..R3; G7 ar anchor --met

## What the run established

The second kernel wave re-checked by reading: 11/11 runs re-compile with 0 errors and 0 warnings, 51/51 registered statements match their file declarations with 0 missing anchors, and the class-level border scan is an honest negative over the declared box.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
