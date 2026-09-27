# Run 2027-06-06-masa-family-normalised

| | |
|---|---|
| opened | 2026-09-25T07:06:07+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-family-normalised-census` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T07:25:22+08:00 |

## The question, verbatim

> FROZEN QUESTION — family-normalised-census
id: 2027-06-06-masa-family-normalised
Lane: symbolic (declared finite box; exact rational arithmetic).

WHY: Row (IB) classified the maximiser family on D2 by the top-block frames and counted 10032 distinct
families (class sizes 1:6747 ... 384:6), and its own stated boundary is that this is the UNNORMALISED
reading {(Mb, b)} while the NORMALISED reading is "a different and coarser object", with the two counts
different numbers of which only the unnormalised one is claimed. The normalised census is undecided.

DELIVERABLES:
(1) On the same D2 box decide the NORMALISED census: the number of distinct maximiser families for the
    normalised reading, with its exact class-size histogram, and prove the map between the two readings.
(2) Decide the classification in the normalised reading -- is it still exactly by the top-block frames, or
    coarser -- and give the exact separating datum if it differs from (IB)'s.
(3) MANDATORY CONTROLS: (IB)'s 10032 and its full class-size list reproduced as the unnormalised reading;
    (IB)'s matrices = size x classes recomputation; (HO)'s D1 census 72/72; the separating pair
    diag(1,1,0) against M0 at (e1,e1).
HONEST BOUNDARY: the count is the declared box's; state both readings' numbers side by side and never mix
them; a coarser object must not be reported as a refinement.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the unnormalised census is corrected to 12323 with the defect in row (IB) named (an incomplete sign test in the factor selection), the normalised reading is shown sigma_1-free, and the normalised count is bounded and its cross-field obstruction named
- the criterion discharged by: N1, N2, N3, N4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 N1,N2,N3,N4 frozen; G3 artifacts/out/FNORM.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 N1,N2,N3,N4; G7 ar anchor --met

## What the run established

row (IB)'s 10032 is refuted: the unnormalised maximiser-family census on D2 is 12323 (histogram 1:9051, 2:1440, 3:1512, 5:72, 6:32, 7:96, 13:48, 19:72) because (IB)'s channel used an incomplete sign test when choosing the irreducible factor of charpoly(M^T M) for singular couplings with irrational nonzero eigenvalues; the normalised reading is shown sigma_1-free, N(M) = (B(M), class of M|_B mod positive scalars); and the exact normalised count is bounded 11139 <= N <= 12291 with the cross-field obstruction named
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
