# Run 2026-11-16-masa-diagonal-dominated

| | |
|---|---|
| opened | 2026-09-24T11:41:34+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-diagonal-dominated` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T12:04:42+08:00 |

## The question, verbatim

> For the two-degree members of the certified uniform slice of the rank-one zz graph family (the two-bond chain with degrees 1,2,1 and the star K_{1,3} with degrees 3,1,1,1) at the certified datum and (alpha, beta) = (1, 3/2): is the common diagonal tilt point (3/4,...,3/4) of the certificates strictly dominated by an explicit rational tilt tuple, at kernel grade rather than as a numeric witness -- F_chain(4/5, 11/20, 4/5) > F_chain(3/4,3/4,3/4) and F_star(2/5, 4/5,4/5,4/5) > F_star(3/4,...,3/4) -- and is the chain middle site (degree 2, average degree 4/3) not even a critical point at the certified tilt, its cleared per-site derivative taking the exact value -10200/15625?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertion(s) passed every verification channel
- the criterion discharged by: N1, N2, N3 (kernel scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 N1,N2,N3 frozen; G3 artifacts/out/DOMINATED.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 N1,N2,N3; G7 ar anchor --met

## What the run established

The diagonal point of the two-degree members of the certified slice is strictly dominated at kernel grade: at (alpha,beta) = (1,3/2) the chain's reduced diagonal mass at the tilt tuple (4/5,11/20,4/5) exceeds its value at the common diagonal tilt by exactly 693051/8544400 and the star's at (2/5,4/5) by exactly 515953/1902400; and 15625 times the cleared per-site derivative at the certified tilt is -10200 on the chain's middle site (degree 2 against the average 2|E|/N = 4/3) and +5100 on an end site (degree 1), so the two degree classes want opposite directions. The witnesses that the earlier runs carried as numeric evidence are kernel facts.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
