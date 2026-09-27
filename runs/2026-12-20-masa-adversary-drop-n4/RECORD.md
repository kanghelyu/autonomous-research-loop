# Run 2026-12-20-masa-adversary-drop-n4

| | |
|---|---|
| opened | 2026-09-24T16:55:36+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-adversary-drop-n4` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T18:52:31+08:00 |

## The question, verbatim

> Declare the box first, then search for one thing only: a drop-failure witness -- a datum together with a point `y` at which `F(y) > F(x) - c sum_i (1 - (x_i . y_i)^2)` for a maximiser `x` and the largest constant `c` that datum admits. Box: `n = 4` sites, general traceless pairwise couplings with entries in `{0,1,2}`, field components in `{0,1,2}`, exact rational arithmetic. Report, for the box: the box itself, the exact number of maximisers inspected, the largest `c` attained at each, and every witness with its exact rational margin. A negative result is a result: state the box and the counts, and do not write 'no counterexample exists' beyond them.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 4 assertion(s) passed every verification channel
- the criterion discharged by: D1,D2,D3,D4
- gates and the evidence cited for each: G0,G1,G2,G3,G4,G5,G6,G7

## What the run established

n=4 drop-failure census: star 3497904/8889264 and path 3663792/8889264 data have c_adm(x)=0 with explicit witnesses; all failures inside min rho<=0, none of the 10530/17010 rho>0 data fail; reverse containment fails by 5380830/5208462
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
