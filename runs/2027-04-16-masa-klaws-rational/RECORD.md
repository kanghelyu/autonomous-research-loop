# Run 2027-04-16-masa-klaws-rational

| | |
|---|---|
| opened | 2026-09-25T01:40:07+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-klocal-laws-rational-weight` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T01:44:06+08:00 |

## The question, verbatim

> Both K-ladder laws of the campaign -- the number of data admitting no positive modulus, and the number with a non-positive declared margin -- are stated on a box whose coupling coefficient lies in {0,1} (rows (EW), (FE), (FH)). Question: what happens at a coefficient that is neither zero nor one -- i.e. on the declared box widened to coef in {0,1,2} and then to a declared rational weight coef in {0, 1/2, 1}? Give the exact counts for each rung of the ladder (at least K = 1..4, extend if cheap), state whether each law survives as a law (arithmetic in K, geometric in K, or neither), and identify the first rung and the first datum where a law departs, with the datum's exact data and exact margin. The two laws must be reported SEPARATELY -- the campaign has proved that "no positive modulus" and "non-positive declared margin" are different statements (rows (BK), (BL), (BQ)) and they may depart at different rungs; never report min_i rho_i <= 0 as a drop failure. Deliverable: the widened boxes, the exact per-rung counts for both laws, the first departing datum for each, and the surviving/refuted verdict per law with its exact sequence.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: both K-ladder laws decided on the widened coefficient boxes {0,1,2} and {0,1/2,1}: the rational weight changes nothing (6K and 3^(K+1) survive) while coef = 2 refutes both, the margin law at K = 1 (18 vs 9) and the multi law at K = 2 (24 vs 12); the first departing data are named with their exact data and exact margin 3 - 4 sqrt2 < 0
- the criterion discharged by: W1, W2, W3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 W1,W2,W3 frozen; G3 artifacts/out/KLAWSWEIGHT.json; G4 ar verify verified=3 failed=0 open=0; G5 review/REVIEW.md; G6 W1,W2,W3; G7 ar anchor --met

## What the run established

Widening the coupling coefficient, both K-ladder laws are a property of the box: on {0,1,2} the multi count is 6K + 12 C(K,2) = 6K^2 and the margin count is 2*3^(K+1), refuting BOTH laws (margin first at K = 1, multi first at K = 2, at different rungs), while the declared rational weight {0,1/2,1} leaves them unchanged at 6K and 3^(K+1); the {0,1} control reproduces the campaign rungs including 42 and 6561 at K = 7.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
