# Run 2026-11-14-masa-maximiser-two-degree

| | |
|---|---|
| opened | 2026-09-24T00:27:42+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-maximiser-two-degree` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T01:42:08+08:00 |

## The question, verbatim

> For the rank-one zz graph family on the certified uniform slice (common field (beta,0,alpha), 3alpha<4beta, common coupling square c2 = sum_e c_e^2/|E|, the total datum C = N*25(4beta-3alpha)(4alpha+3beta)/384), when the graph has exactly two distinct degrees (the two-bond chain with degrees 1,2,1, the star K_{1,3} with degrees 3,1,1,1, and disjoint unions of such): with phi(t) = (alpha+beta t)^2/(1+t^2), psi(t) = 1/(1+t^2) and W(t) = (alpha+beta t)(beta-alpha t)/(t(1+t^2)), is the stationarity of the reduced functional on the two-class symmetric ansatz (every site of one degree class with all its neighbours in the other class) equivalent to the relation W(s_{d1})/d1 = W(s_{d2})/d2 together with one scalar equation, so that the degree enters the tilt through W divided by the degree -- and does the common diagonal tilt s = 3/4 satisfy that relation exactly when the two degrees are equal or at the boundary 4beta = 3alpha?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertion(s) passed every verification channel
- the criterion discharged by: W1, W2, W3 (kernel scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 W1,W2,W3 frozen; G3 artifacts/out/TWODEGREE.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 W1,W2,W3; G7 ar anchor --met

## What the run established

The two-class stationarity of the reduced functional is the compatibility W(s_d1)/d1 = W(s_d2)/d2 with W(t) = (alpha+beta t)(beta-alpha t)/(t(1+t^2)) plus one scalar equation, so the degree enters the tilt only through W/d; at the common diagonal tilt the compatibility is 75(d2-d1)(4alpha+3beta)(4beta-3alpha)/1024, vanishing exactly when the degrees are equal or at the boundary 4beta = 3alpha where the certificates modulus vanishes; numerically the two-class root coincides with the independently located maximiser of the chain and the star and the drop at that maximiser holds with the certificates modulus c* = 1.4648 (optimal modulus 1.5168 chain, 1.6367 star).
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
