# Run 2027-02-10-masa-lean-batch-recheck

| | |
|---|---|
| opened | 2026-09-24T21:26:52+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-vline-lean-batch-recheck` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T21:41:35+08:00 |

## The question, verbatim

> Batch re-check of this window's KERNEL runs, by reading rather than trusting. Take the kernel-scope runs landed in this window (`klocal-product-class-drop`, `drop-half-unconditional`, `single-site-gap-regularity`, `per-site-n4-ladder`, `margin-at-true-maximiser`, `vline-audit-r2`, `modulus-optimality-general`, `kappa-half-sharpness`, `klocal-assembly-k3`, `sqrt-vs-linear-sharp`, `per-site-n5-ladder`, `drop-char-quantitative`, `klocal-k4-drop`, `elim-degree-kernel`, `drop-char-sharp-radius`, `ratio-R-general`) and for each: (a) re-compile `lean/round1/C1.lean` with `flock /tmp/masa-lean.lock lake env lean` and report the exact error count and `warning:` count; (b) report the number of declarations and check that no declaration is a renamed copy of another within the same file; (c) report any file whose last declaration is closeable by a weak tactic (the `too_weak` probe's target). Give a table of the sixteen, and file a `question`-layer issue for any file whose warnings are non-zero, so the note's "0 errors and 0 warnings" claims stay audited.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3/3 claims verified at symbolic scope; the anchored by-reading criterion is discharged with no finding
- the criterion discharged by: B1,B2,B3 (by-reading re-check: recompile counts, declaration census with duplicate check, weak-target report)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 B1..B3 frozen; G3 artifacts/out/LEANCHECK1.json; G4 ar verify 3/3 verified; G5 review/REVIEW.md; G6 B1..B3; G7 ar anchor --met

## What the run established

The sixteen declared kernel runs of this window re-checked by reading: 16/16 re-compile with 0 errors and 0 warnings, 85 declarations with no renamed copy within a file, and no file with a weak-closeable last declaration.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
