# Run 2026-10-04-masa-wall-boundary

| | |
|---|---|
| opened | 2026-10-04T01:32:18+08:00 |
| agent | trae |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/andy-lyu/TRAE/masa-selection-2026-09-20/records/q3-chain-q4/trae-wall-boundary` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-10-04T01:51:56+08:00 |

## The question, verbatim

> Use Skill: autonomous-research-loop continue researching according to plan

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **PARTIAL**
- terminal reason: (not yet fixed)
- the criterion discharged by: Wall-contact boundary: E(.,w_n)>A_n has a solution for every n<=13 (proved via the audited all-z local instability at k=w_n; independently re-verified), so the below-wall branch fails for every n<=13; the far-field threshold provably cannot reach the wall (A_n-3n^2=-2n)
- gates and the evidence cited for each: exact symbolic identities (E identity, tangent quadratic form via single-site Taylor, A_n-3n^2=-2n) + exact n=7 witness; tessellated numerical census/eigenvalue checks (labelled); independent disjoint-session audit P/O proved as written, C calibration with corner equality; explicit n>=14 counterexample hunt found none

## What the run established

Established the below-wall boundary: the wall slice E(.,w_n)<=A_n fails for every n<=13 (proof via the audited kappa_n classification; census margins +6.56..+0.0013) and no contact is found for n>=14 (OPEN). Proved the far-field inequality class cannot reach the wall. Independent audit: P,O proved as written; no n>=14 counterexample. Q3/M3 unchanged.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
