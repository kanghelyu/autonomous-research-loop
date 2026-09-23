# Run 2026-10-21-masa-poly

| | |
|---|---|
| opened | 2026-09-23T11:23:31+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-poly` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-23T11:23:31+08:00 |

## The question, verbatim

> Run 31 closed the counting half of the thinness of the tie set: it has empty interior, because a single field component breaks the tie along the line that varies it. What remains is the algebraic half, and its first ingredient is to say what the tie set IS. Is the tie condition for two assignments the vanishing of an explicit polynomial in the interaction data; is that polynomial nonzero whenever the two assignments differ; and is run 31's slice argument the concrete instance of the general statement that a nonzero real polynomial has no interval in its zero set?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertion(s) passed every verification channel
- the criterion discharged by: X1,X2,X3
- gates and the evidence cited for each: G0,G1,G2,G3,G4,G5,G6

## What the run established

The tie set is now an explicit algebraic object. X1 poly_zero_set_no_interval (a nonzero real polynomial has no interval in its zero set -- the general form of the earlier slice argument), X2 tiePoly_eval (the difference of the two vertex functionals IS an explicit polynomial in the field components and the couplings), X3 tiePoly_ne_zero (that polynomial is nonzero whenever the two assignments differ). 3/3 at kernel grade, 0 errors and 0 warnings. The algebraic half of the thinness is NOT closed: non-vanishing is not codimension one, and the semialgebraic dimension statement is what dim L < dim V consumes; it is recorded as ISSUE-1.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
