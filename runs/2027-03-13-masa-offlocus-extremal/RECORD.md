# Run 2027-03-13-masa-offlocus-extremal

| | |
|---|---|
| opened | 2026-09-25T02:18:43+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-offlocus-extremal-pair` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T02:26:32+08:00 |

## The question, verbatim

> Row (FG) (run ar-run-masa-oprh-drop-conjunct-named) exhibits the exact off-locus datum M0 = [[0,1,0],[1,0,0],[0,0,0]] and the pair x = ((3/5,4/5,0),(3/5,4/5,0)), y = ((0,1,0),(0,1,0)) at which the factorising route's substitute fails: t_a + t_b = 18/25 and Psi(x) - Psi(y) = 576/625, a failure by the exact factor 32/25. Question: is that pair the extremal one? For the declared two-site box of the same run, compute the exact ratio R(x,y) = [F(x) - F(y)] / [sum_i (1 - (x_i . y_i)^2)] over ALL pairs (x,y) with x in the maximiser set and y anywhere on the domain, and decide by symbolic and exact-rational means whether the pair above is the minimiser of that ratio, whether the displayed centre is the maximiser of the reduced functional at M0, and what the exact minimal ratio is. If the displayed centre is not the maximiser, the deliverable is the correct maximiser and the ratio at it. Report the minimising pair with exact coordinates, the exact ratio as a rational, and whether the ratio is attained or only approached (with the separating sequence if it is not attained). Deliverable: the exact extremal ratio and the pair attaining it, with the box.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: all four claims passed every verification channel: the displayed centre is not a maximiser and the displayed pair is not admissible; the exact minimal admissible ratio is 0 and is ATTAINED on the pairs of distinct maximisers; the exact range is [0,2) with the supremum 2 only APPROACHED along the exact family R = 2 cos^2(theta-pi/4); and the maximiser restriction is essential, the unconstrained ratio being unbounded with coefficient 504/2125
- the criterion discharged by: X1, X2, X3, X4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 X1-X4 frozen; G3 artifacts/out/EXTREMAL.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 X1-X4; G7 ar anchor --met

## What the run established

the displayed pair is not the extremiser (its centre is not a maximiser, F = 576/625 < 1); over the admissible pairs (x a maximiser, y anywhere) the exact range is [0,2), the minimum 0 ATTAINED on distinct maximisers and the supremum 2 only APPROACHED along R((u,u),(w,w)) = 2 cos^2(theta - pi/4); the maximiser restriction is essential (unconstrained ratio unbounded, coefficient 504/2125); and the value classes over boxes A and B give 64/17 and 18242/1441
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
