# Run 2026-10-04-masa-farfield-threshold

| | |
|---|---|
| opened | 2026-10-04T00:05:53+08:00 |
| agent | trae |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/andy-lyu/TRAE/masa-selection-2026-09-20/records/q3-chain-q4/trae-farfield` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-10-04T00:20:33+08:00 |

## The question, verbatim

> continue

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **PARTIAL**
- terminal reason: Far-field explicit-threshold theorem proved, exactly certified and independently audited; the odd-n slice remains OPEN with the prefix route as the leading next step; original Q3/M3 untouched.
- the criterion discharged by: (not yet discharged)
- gates and the evidence cited for each: (to be filled in)

## What the run established

Route review of the odd-n slice (four reduction routes refuted; prefix route refuted only at n=7, clean on the grid for n>=9); delivered the far-field explicit threshold theorem: every configuration with D1 = B_n - 3q^2 + 2 sum b^4 >= delta satisfies E <= B_n k^2 for k >= K_n(delta) = (C1+sqrt(C1^2+4 delta C2))/(2 delta), C1=6n(n-1)+24(n-2), C2=3n^2; certification 12/12 incl. the control that the accepted n=13 winner is near-all-z (D1~0.0006) below its own threshold; disjoint-session audit 'proved as written' (793 exact tests, min slack 306.8).
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
