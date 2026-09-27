# Run 2027-03-24-masa-klaws-general

| | |
|---|---|
| opened | 2026-09-25T01:23:36+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-klocal-laws-general-term` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T01:28:13+08:00 |

## The question, verbatim

> Both K-ladder laws of the campaign -- the number of data admitting no positive modulus, and the number with a non-positive declared margin -- are stated for ONE K-site term (rows (EW), (FE), (FH); runs ar-run-masa-klocal-k5, -k6, -klocal-k-laws-proof). The campaign's own rows (BP) and (BN) show that a general K-local charge need not factorise per site, so the one-term restriction is not obviously removable. Question: on a declared box widened to a SUM of K-site terms (begin with two terms at K = 2, then three at K = 2, then two at K = 3), do the two laws survive, and if not, what is the exact count at each K? Declare the widened box explicitly (the coefficient set, the direction tuples, the field, and the tie rule at the 3^K axis tuples), give the exact per-datum verdicts and the exact counts, and compare against the one-term law term by term -- naming the first rung where the count departs and the datum that departs. A negative answer is the point and is a complete delivery. Never report min_i rho_i <= 0 as a drop failure (rows (BK), (BL), (BQ)). Deliverable: the widened box, the exact counts at each rung, the first departing datum with its exact data, and the surviving/refuted verdict for each of the two laws separately.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: both K-ladder laws are refuted on a sum of K-site terms, with exact counts, the departing rung and the departing datum; the one-term control is reproduced exactly; ar verify verified=3 failed=0 open=0
- the criterion discharged by: C1, C2, C3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1,C2,C3 frozen; G3 artifacts/out/KLAW_C2.json; G4 ar verify verified=3 failed=0 open=0; G5 review/REVIEW.md; G6 C1,C2,C3; G7 ar anchor --met

## What the run established

On the widened box (two terms K=1/2, three terms K=2, two terms K=3): no-positive-modulus counts 42/216, 360/1944, 8028/34992, 1818/17496 vs the law 6K = 6,12,12,18; margin counts 81/216, 729/1944, 17496/34992, 6561/17496 vs 3^(K+1) = 9,27,27,81; first departure at two terms K=2 with datum a1=a2=(0,0), coef=(1,1), m=1, sigma=1; margin reads only (m, sum coef) giving npos pairs 3/8 and 8/16 vs one-term 1/4; one-term control exact at K=1,2,3 (6,12,18 and 9,27,81)
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
