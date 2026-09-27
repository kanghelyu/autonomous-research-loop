# Run 2027-03-27-masa-klaws-margin

| | |
|---|---|
| opened | 2026-09-25T01:44:26+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-klocal-margin-structure` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T01:48:13+08:00 |

## The question, verbatim

> The note's row (FJ) states, for the K = 6 rung of the ladder, that the margin condition margin <= 0 holds if and only if coef = 1 and m = 1, and that the multi-point condition is that exactly K-1 components of the direction tuple lie on the field axis (whence the count 6K); the K = 1..6 structural counts agreed with brute force with zero disagreements, and K = 1 gives 6 and 9 with no small-K exception. Question: test that structural characterisation rather than restating it. On the declared K-site box for K = 2..6 at least, decide independently whether (a) margin <= 0 is equivalent to (coef = 1 and m = 1) for every datum, (b) the multi-point set is exactly the described set, and (c) the count 6K holds as a count of data (not of configurations) -- and report the exact exceptions if any exists at any rung, with the datum and the exact margin. Also state, for the rung where the note's prose exponent and its numeral disagree, which reading your structural test produces, and whether the two readings' counts differ by a factor or by an offset. Deliverable: the per-rung verdicts for (a), (b), (c), every exception with its exact data, and the exponent reading with its exact count.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: row (FJ) tested rather than restated: the margin predicate agrees with two independent exact sign routes on all 13104 data of K = 1..6 with zero exceptions, the multi set agrees with literal enumeration of all 3^K axis tuples with zero disagreements and argmax sets exactly {sigma^K, a}, 6K confirmed as a data count, and the structural exponent reading decided as 3^(K+1) with the prose exponent 3^(K-1) off by the factor 9, not an offset
- the criterion discharged by: M1, M2, M3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 M1,M2,M3 frozen; G3 artifacts/out/KLAWSMARGIN.json; G4 ar verify verified=3 failed=0 open=0; G5 review/REVIEW.md; G6 M1,M2,M3; G7 ar anchor --met

## What the run established

Row (FJ) independently tested at K = 1..6 with zero exceptions: margin <= 0 iff (coef,m) = (1,1) by two exact routes on 13104 data, the multi set by literal 3^K enumeration with argmax exactly {sigma^K, a}, 6K a data count equal to the (sigma,a) configuration count, and the structural margin count 3^(K+1) (2187 at K = 6) with the prose exponent 3^(K-1) differing by the factor 9.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
