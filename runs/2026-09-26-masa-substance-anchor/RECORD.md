# Run 2026-09-26-masa-substance-anchor

| | |
|---|---|
| opened | 2026-09-26T10:08:33+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/masa-selection-2026-09-20` |
| status | closed |
| terminal state | (not yet fixed) |
| closed | 2026-09-26T10:09:22+08:00 |

## The question, verbatim

> The campaign's runs must record the four substance sentences S1--S4 (non-triviality, depth, completeness, consequence) before the first claim exists, as WORKFLOW.md requires and as its SOLVED condition restates. Measured 2026-09-26: anchor.json carries S1--S4 in 0 of 381 runs; `ar anchor` has no flag for them (only --sharpened/--criterion/--scope/--met/--claims/--how); scripts/arlib/anchor.py writes only sharpened/criterion/criterion_scope/met; state.py decides SOLVED from channel verdicts alone; grep for substance|S1 in scripts/arlib/*.py returns no hits. So the workflow states a requirement with no authorised discharge channel. Establish the campaign-layer carrier and file the engine gap.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **(not yet fixed)**
- terminal reason: (not yet fixed)
- the criterion discharged by: (not yet discharged)
- gates and the evidence cited for each: (to be filled in)

## What the run established

One paragraph, in the run's own words, stating what the verified claims show -- and, if
the terminal state is `PARTIAL`, which part of the criterion was never discharged.

## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
