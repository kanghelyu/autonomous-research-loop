# Run 2026-12-16-masa-degeneracy-two-degree

| | |
|---|---|
| opened | 2026-09-24T16:54:41+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-degeneracy-locus-two-degree` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T16:58:00+08:00 |

## The question, verbatim

> On the two-degree classes of `maximiser-two-degree` (rows (BJ)/(BQ), whose compatibility factorises by `(d_2 - d_1)(4 beta - 3 alpha)`), is the degeneracy locus `Z(P)` -- the zero set of `P = 12 beta^2 - 25 alpha beta - 12 alpha^2`, which on the six certified families is exactly the two branches `beta/alpha = (25 +- sqrt(1201))/24` (row (BO)) -- still one codimension-one curve with exactly those two branches? Give the exact branch set for the two-degree classes, in exact arithmetic, and decide whether the two-degree classes acquire any new branch. A new branch is a result: report it with the exact datum.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertions (D1,D2,D3) passed every verification channel at symbolic strength; the question's halves are answered: Z(P) is unchanged on the two-degree classes (exactly the two irrational branches, P being free of every class datum), the two-degree system acquires the new RATIONAL branch beta = 3 alpha/4 at the common diagonal tilt (solvability with d1 != d2 forces c2 = 0 and then K = 0), and the object vanishing there is the total datum C, not the margin (at (alpha,beta) = (4,3): P = -384, C = 0, c* = 25)
- the criterion discharged by: D1, D2, D3 (symbolic scope; exact-rational channel scripts/deg_check.py)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 D1,D2,D3 frozen; G3 artifacts/out/DEG.json; G4 ar verify 3/3 verified at symbolic; G5 review/REVIEW.md; G6 D1,D2,D3; G7 ar anchor --met

## What the run established

Degeneracy locus on the two-degree classes of maximiser-two-degree: Z(P) with P = 12 beta^2 - 25 alpha beta - 12 alpha^2 is UNCHANGED -- exactly the two irrational branches beta/alpha = (25 +- sqrt 1201)/24, disc_beta(P) = 1201 alpha^2 with 1201 non-square -- because P contains no degree, coupling or class datum; but the two-degree stationarity system acquires the NEW RATIONAL branch beta = 3 alpha/4 (the factor 4 beta - 3 alpha of the compatibility), where solvability with d1 != d2 forces c2 = 0. The object vanishing on that branch is the total datum C = 25(4beta-3alpha)(4alpha+3beta)/192, NOT the margin: at (alpha,beta) = (4,3), P = -384, C = 0 and c* = 25
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
