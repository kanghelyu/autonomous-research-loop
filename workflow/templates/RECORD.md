# Run {{id}}

| | |
|---|---|
| opened | {{opened}} |
| agent | {{agent}} |
| host | {{host}} |
| engine run directory | `{{run_dir}}` |
| status | {{status}} |
| terminal state | {{terminal}} |
| closed | {{closed}} |

## The question, verbatim

> {{question}}

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **{{terminal}}**
- terminal reason: {{terminal_reason}}
- the criterion discharged by: {{discharged_by}}
- gates and the evidence cited for each: {{gates}}

## What the run established

One paragraph, in the run's own words, stating what the verified claims show -- and, if
the terminal state is `PARTIAL`, which part of the criterion was never discharged.

## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
