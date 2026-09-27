# Run 2026-11-20-masa-onebond-all-axes-b

| | |
|---|---|
| opened | 2026-09-24T14:02:41+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-onebond-all-axes-b` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T14:10:38+08:00 |

## The question, verbatim

> For the one-bond family at `N = 2` on the certified slice at the tilted maximiser, does `eq:drop` hold with the same modulus `c*` for EVERY pair of axes — with `y`-components allowed — and not only for the in-plane pairs of the previous certificate?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the reduction, the sign source, the optimality of c* and R55's in-plane identity were all decided over Q(alpha,beta) and passed the battery
- the criterion discharged by: A1,A2,A3,A4 at symbolic scope on the certified slice of the one-bond family at N=2
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 A1..A4 frozen; G3 artifacts/out/AA.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 A1..A4; G7 ar anchor --met

## What the run established

the all-axes drop holds with the same c* for the one-bond family at N=2: the deficit is separately concave in the in-plane components (-(4b-3a)(41b+12a)/64), so y-axes cannot bind, and c* is the exact optimal modulus
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
