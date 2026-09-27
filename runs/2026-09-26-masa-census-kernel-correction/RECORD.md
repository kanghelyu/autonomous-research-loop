# Run 2026-09-26-masa-census-kernel-correction

| | |
|---|---|
| opened | 2026-09-26T10:59:54+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/masa-selection-2026-09-20/workspaces/census-family-kernel` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-26T10:59:55+08:00 |

## The question, verbatim

> Withdrawal and correction of ISSUE-1 filed by 2026-09-26-masa-census-kernel, which claimed the census as delivered uses four rank-1 projections while the reading specifies two rank-2, so that the census triple and the kernel file concern different families. Check the claim against the run's own record before leaving it standing.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the claim was checked against the run's own record on three independent points and is false; the withdrawal is recorded and the residue is filed as a low-severity ledger defect with its false verdict
- the criterion discharged by: the absence of the disputed phrase (0 hits in claims.jsonl and criteria.freeze.json), the reconciliation recorded at UG-FINAL-DELIVERY line 284, and the reading stated in the claims themselves
- gates and the evidence cited for each: no engine gates; light check against frozen and published files only

## What the run established

WITHDRAWN: the census family's operators ARE the two rank-2 spectral projections of V_int, so lean/CensusFamily.lean is aimed at the census family and caveat 1 is closed for the census family, not merely for a reading. Residue: one mislabelled key in the audit artifact, filed low severity.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
