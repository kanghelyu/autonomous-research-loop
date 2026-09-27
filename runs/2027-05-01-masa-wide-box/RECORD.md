# Run 2027-05-01-masa-wide-box

| | |
|---|---|
| opened | 2026-09-25T02:07:13+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-klocal-wide-box-structure` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T02:13:08+08:00 |

## The question, verbatim

> The K-ladder's two laws are now known to be a property of the BOX and not of K: on {0,1,2} both are refuted (row (GK): the multi count is exactly 6K + 12*C(K,2) = 6K^2 at 6,24,54,96,150,216,294 and the margin count exactly 2*3^(K+1) at 18,54,162,486,1458,4374,13122, with margin departing first at K = 1 and multi first at K = 2), while on the declared rational weight {0,1/2,1} both survive unchanged (a tie would need t(a) = K - 1/2, no integer solution, and (3/2)^2 = 9/4 > 2 = 8*(1/2)^2); and on the declared one-term box both counts are STRUCTURAL at every rung (row (GI): multi = {coef=1, m=1, #{i : a_i = sigma} = K-1} with tie-set exactly {sigma^K, a}, count 6K; margin = {coef=1, m=1}, count 3^(K+1), K = 8 included). Question: (i) on the widened box {0,1,2}, decide whether the REFUTING counts 6K^2 and 2*3^(K+1) are themselves structural at every rung, by DERIVING the exact predicate sets rather than enumerating the rungs -- and if they are not single structural sets, name the departing rung and the datum; (ii) decide the general WEIGHT-SET criterion: for which declared weight sets W (finite sets of exact rationals containing 0 and 1, say, over a declared family) is the one-term law preserved, and for which is it refuted -- a complete criterion or an exact refuting weight set for each failed case. Mandatory controls: the one-term box {0,1} must reproduce 6K and 3^(K+1) at every rung; (GK)'s K = 1 and K = 2 departure witnesses must be reproduced exactly (including the unique maximiser in the margin case); and {0,1/2,1} must reproduce "both preserved". Deliverable: the structural characterisation or the named departure, the derived counts, the weight-set criterion or the exact refuting weight sets, and the three controls.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: both K-ladder counts derived as single structural expressions in the coefficient weight set (3*sum C(K,c)2^c and 3^(K+1)*N(W), giving 6K^2 and 2*3^(K+1) for {0,1,2}), with the complete weight-set criterion for each law and the exact thresholds lambda_1, lambda_2; verified on twelve declared weight sets and against literal vertex enumeration on K = 1..4
- the criterion discharged by: Y1, Y2, Y3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 Y1,Y2,Y3 frozen; G3 artifacts/out/WIDEBOX.json; G4 ar verify verified=3 failed=0 open=0 (after a repair cycle); G5 review/REVIEW.md; G6 Y1,Y2,Y3; G7 ar anchor --met

## What the run established

Both K-ladder counts are single structural expressions in the weight set -- 3*sum_{c in W, c integer <= K} C(K,c)2^c (so 6K^2 for {0,1,2}) and 3^(K+1)*N(W) (so 2*3^(K+1)) -- and the criterion is "no positive integer >= 2 in W" for the first law versus "exactly one admissible pair" for the second, with lambda_1 = (2 sqrt2+1)/7 and lambda_2 = 4(2 sqrt2+1)/7; five of twelve declared sets preserve one law and refute the other.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
