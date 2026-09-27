# Run 2027-01-30-masa-drop-char-multisite

| | |
|---|---|
| opened | 2026-09-24T18:54:28+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-drop-char-multisite` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T19:10:03+08:00 |

## The question, verbatim

> Extend row (DE) (run `ar-run-masa-drop-char-quantitative`), which proves `c_opt(x) = gamma` exactly for a single site and the openness radius `c_opt/2`, to a two-site term: give the exact `c_opt` for a conditional functional that is the sum of two site forms coupled by one term, the exact radius of the open condition, and the exact datum and direction at which the radius is attained. Decide whether the radius scales as `c_opt/2` for a `k`-site term or with a different constant, and give the exact general form or the named obstruction. State which part is kernel.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: kernel IsGreatest for the two-site constant 25/2 and the general k-site constant 25/k, plus the discriminant-derived perturbed gap 25 + 2 eps whose root -25/2 fixes the radius gamma/2 for every k; 5/5 claims verified, 0 failures
- the criterion discharged by: C1, C2, C3, C4, C5 (kernel scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1,C2,C3,C4,C5 frozen; G3 artifacts/out/DCM.json; G4 ar verify verified=5 failed=0; G5 review/REVIEW.md; G6 C1,C2,C3,C4,C5; G7 ar anchor --met

## What the run established

Two-site c_opt = gamma/2 exactly for every coupling tau>=0 (IsGreatest); k-site c_opt = gamma/k (IsGreatest over Fin k); the perturbed gap is 25 + 2 eps (sign DERIVED), so the open condition's radius is gamma/2 for EVERY k, not c_opt^(k)/2 = 25/(2k); row (DE)'s 25 - 2 eps reading refuted.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
