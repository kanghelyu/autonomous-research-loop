# Run 2026-09-21-masa-k1-multisite

| | |
|---|---|
| opened | 2026-09-21T15:10:21+08:00 |
| agent | unknown |
| host | Anlab |
| engine run directory | `E:\Andy Lv\TRAE SOLO CN\6ab0d4b1a90d7a89d0792494\ar-run-k1-multisite` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-21T15:52:35+08:00 |

## The question, verbatim

> K=1 multi-site tangent-value core: prove at kernel grade (Lean, 0 sorry, no user axioms) the Fin-n generalization of the C43 tangent-value identity for the diagonal-mass functional on n qubits, i.e. the algebraic kernel of the K=1 unique-maximizer / nondegenerate-Hessian claim on (RP^2)^n.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertion(s) passed every verification channel (kernel scope); supersedes the earlier EXHAUSTED labeling caused by engine ISSUE-1 (DIAG regex rejected Windows paths) -- fixed in v3.2.3, battery re-run green after clearing the stale compile cache
- the criterion discharged by: (not yet discharged)
- gates and the evidence cited for each: (to be filled in)

## What the run established

C1-C3 kernel-verified after ISSUE-1 fix: Fin-n tangent-value identity, stacked k-site identity, strict off-axis decrease; anchor discharged at kernel scope; terminal SOLVED; compile-cache staleness (cache not keyed on engine version) recorded as follow-up engine finding
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
