# Run 2026-09-27-dream-rsi-replay

| | |
|---|---|
| opened | 2026-09-27T14:48:39+08:00 |
| agent | lead |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/ARL` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-27T20:18:52+08:00 |

## The question, verbatim

> Port Dream-RSI's replay-simulator loop into the engine: a recorded discovery tree, a prefix-only replay evaluator, the V objective, and an incumbent-protected selection rule, so that a change to how the engine allocates exploration can be measured on recorded history instead of adopted on judgement.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: Every clause K1-K11 of the criterion in force (Q3.md + ERRATUM-Q3.md + ERRATUM-Q3-BOUNDARY.md) is discharged on the tree as it now stands, re-measured at this sitting rather than copied from R.md: 382 run directories yield 376 non-empty trees and 6776 nodes; the empty six and the ten pool-excluded runs are named as member sets; node ids are collision-free with 4 ordinals resolved over the 2 runs the criterion names; the score is the PASS count with unscored carried as its own field and excluded from best; the objective prints the true coefficient b2/max(1,kbar)-b1 with the criterion-named form beside it labelled a defect; replay is prefix-only; rounds are derived and disclosed; the incumbent-protected comparison runs on the real pool (incumbent serial mean 1859/186, adopted False, six challengers refused) and prints the pool-bias line; the improvement path is gated and its two teeth fire; the gate is green with no budget raised. The one still-false sentence the attacker named as the loop's closing condition (R.md's tree-size bound) now carries the erratum's 372 / <= 43 in both documents.
- the criterion discharged by: scripts/replay.py corpus | predicts | compare --corpus | sweep; scripts/tests/test_replay.py (64 PASS); the five gate commands; the three fixtures; py_compile
- gates and the evidence cited for each: check_docs.py rc 0 (budgets 125/130, 817/820); write_agents.py --check rc 0; ledger.py check rc 0; check_shared.py rc 0; check_guards.py rc 0 (17 guards fired, tree restored); the five suites rc 0; py_compile rc 0; fixtures exhausted/fabrication/solved rc 0 -- solved ran the Lean kernel on this host in 16 s and reached terminal SOLVED, so the declared solved SKIP did not apply here and is not claimed as a pass

## What the run established

The Dream-RSI replay loop is ported into the engine as executable code with its own document and 64 teeth: a run's discovery tree reconstructed from three recorded logs, a prefix-only evaluator that returns recorded children and regenerates nothing, the V objective with its true coefficient and both forms printed, grid planning, a batch rule with at most one recovery, and an incumbent-protected comparison that refuses a strictly worse challenger and prints the pool bias. A change to how the engine allocates exploration can now be scored on recorded history before adoption. Not established and said in words: no policy is better in general; the pool holds only what the incumbent's trajectories reached, so no-worse-on-the-pool is not no-worse-in-the-future; the engine's magnitudes (372 trees, <= 43 nodes) are not comparable to the paper's. The product is the engine itself, so this unit has no separate engine run directory; the run-dir field names the bundle the port landed in.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
