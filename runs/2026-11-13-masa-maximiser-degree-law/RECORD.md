# Run 2026-11-13-masa-maximiser-degree-law

| | |
|---|---|
| opened | 2026-09-23T23:54:09+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-maximiser-degree-law` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T00:20:48+08:00 |

## The question, verbatim

> For the rank-one zz graph family V = sum_{i=1}^{N} h_i·sigma^(i) + sum_{e in E} c_e·(sigma^z_{e1}(x)sigma^z_{e2}) on an arbitrary edge set E at N sites, with the uniform field h_i = (beta,0,alpha) (alpha,beta>0, beta/alpha>3/4) and the total coupling datum C = sum_e c_e^2 = N·25(4beta-3alpha)(4alpha+3beta)/384, at the common diagonal axis n(t) = (t,0,1)/sqrt(1+t^2): is the per-site stationarity condition of the reduced functional at the certified tilt t*=3/4 exactly proportional to (2|E|/N - deg_i), so that the diagonal point is stationary if and only if the graph is regular, and does a site of degree 0 instead force t = beta/alpha, contributing the exact drop margin alpha^2+beta^2 - c* = (4beta-3alpha)(171beta-28alpha)/384 > 0 under the certified domain?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 4 assertion(s) passed every verification channel
- the criterion discharged by: K1, K2, K3, K4 (kernel scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 K1,K2,K3,K4 frozen; G3 artifacts/out/DEGREE.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 K1,K2,K3,K4; G7 ar anchor --met

## What the run established

The per-site stationarity of the rank-one zz graph family at the certified tilt 3/4 is exactly proportional to (2|E|/N - deg_i): with the datum the per-site derivative vanishes if and only if d = 2|E|/N, so the common diagonal point of the six earlier certificates is stationary exactly for the REGULAR graphs, and a site of degree 0 instead forces the field direction t = beta/alpha with the margin alpha^2+beta^2-c* = (4beta-3alpha)(171beta-28alpha)/384 > 0; an exact rational tilt tuple strictly above the diagonal point is exhibited for the chain and the star.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
