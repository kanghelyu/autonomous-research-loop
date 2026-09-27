# Run 2026-10-31-masa-two-qubit-coupled

| | |
|---|---|
| opened | 2026-09-23T17:33:49+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-two-qubit-coupled` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-23T17:45:55+08:00 |

## The question, verbatim

> Does the coupled two-qubit case (alpha, beta nonzero) admit a kernel characterisation: is every maximiser a per-site top eigenvector of M1(n2) = alpha alpha^T + G n2 n2^T G^T and M2(n1) = beta beta^T + G^T n1 n1^T G; is the joint maximum the supremum of lambda_max(M1(n)) + (beta.n)^2 over the unit sphere, attained; and when the maximiser is not unique up to the site signs, does one of two named degeneracies hold?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertion(s) passed every verification channel
- the criterion discharged by: C1,C2,C3
- gates and the evidence cited for each: G0,G1,G2,G3,G4,G5,G6,G7

## What the run established

The coupled two-qubit case has a kernel characterisation: every maximiser is a per-site top eigenvector of M1(n2)=alpha alpha^T + G n2 n2^T G^T and M2(n1)=beta beta^T + G^T n1 n1^T G, the joint maximum is the attained supremum of topEig(Mmat alpha (G n)) + (beta.n)^2, and non-uniqueness up to the site signs forces a repeated first-site top eigenvalue or a multiplied reduced maximiser; no classification is claimed.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
