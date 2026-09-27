# Run 2027-03-30-masa-margin-convention

| | |
|---|---|
| opened | 2026-09-25T00:11:53+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-margin-convention-reconcile` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T00:23:26+08:00 |

## The question, verbatim

> Rows (CK) and (EW) disagree on the UNIQUE non-positive-margin cell at K = 3 -- 63 versus 3 -- while agreeing exactly on both multi-side cells (18 and 0); three later runs cite the disagreement (row (EW)'s ISSUE-1, runs klocal-k5 and klocal-k6) and none decides it. By the runs' own diagnosis the disagreement is "the margin constant and the incident-term definition". Question: fix the declared margin convention ONCE -- rho_i = A_i^2 - (2*sqrt(2) - 1) * S_i with S_i the incident squared-coupling sum over the DECLARED term set -- and decide, on the K = 3 box, which reading the number 3 and which the number 63 is produced by; state both readings' exact counts and the convention that separates them, and say which of the two rows used which reading (or that neither did, which is itself a finding). The two readings must be stated as exact formulas, not as descriptions; every count must be an exact integer with its per-datum list length as a cross-check. Deliverable: the two conventions as formulas, both exact counts at K = 3, the identification of (CK)'s and (EW)'s readings, and the one-line convention statement the note should carry.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the K=3 margin convention is decided: the declared term set S_i = coef gives 81 = 63 + 18 and row (CK) maximiser-resolved S_i = T_i gives 21 = 3 + 18, with both rows identified and their shared multi cells 18 and 0 reproduced
- the criterion discharged by: M1, M2, M3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 M1,M2,M3 frozen; G3 artifacts/out/MARGIN_RECONCILE.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 M1,M2,M3; G7 ar anchor --met

## What the run established

Decides the campaign s oldest open bookkeeping item: 63 is the declared term set (row (EW)) and 3 is the maximiser-resolved term (row (CK)); the separating factor is the incident-term definition alone.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
