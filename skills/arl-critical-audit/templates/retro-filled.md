# Retrospective: run <run-id>

- run closed: <ISO 8601>
- terminal state: <SOLVED | PARTIAL | EXHAUSTED>
- written by: <the run's orchestrator, inline | a separate session>
- written: <YYYY-MM-DD>
- material read: `ISSUES.md`, `RECORD.md`, `decisions.md`, `progress.log`, `archive/failures.jsonl`,
  `claims.jsonl`, the deliverable

> **A retro that still reads like this template is not a record.** Measured on one corpus: 312 of 378
> `retro/*.md` were unfilled templates, while the workflow claimed a run without a record "has taught
> it nothing". If there is genuinely no retrospective, say so in `OUTPUTS.md` — say "there is no
> retrospective", not "the retrospective is pending".

## 1. What the run established

<One or two sentences. Then the question that matters, and answer it honestly: **would the claims the
run verified answer the criterion as it was written before those claims existed?** If not, say so
here — it is the most important thing this retrospective can report. Name each narrowing relative to
the original question and say whether it was written at SCOPE (a declared narrowing) or discovered
later (a surprise, which is an ISSUE).>

## 2. Where the workflow cost time

<Phase by phase, only where there was a cost: a phase that produced nothing, a gate closed twice, a
repair round a better brief would have avoided, a failed lemma retrieval, a sub-agent dispatched with
the wrong fan-out, a compile round lost to a toolchain fact. Durations from `progress.log`.>

## 3. What the run got wrong

<For each defect: what happened, and **the false verdict it would have produced**. An entry without a
false verdict is left unlanded — that column is what makes the entry usable a year later.>

| # | what happened | the false verdict it would have produced | caught by |
|---|---|---|---|
| | | | |

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| | engine / workflow / brief / ledger / question | |

<Default is *question* — most findings are a hard question, not a wrong workflow.>

## 5. Would the amendment have been right *before* this run?

<For each proposed amendment: yes or no, and why. A *no* means the change is fitted to this run
rather than learned from it, and it stays in the issue ledger.>

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| | | |

## Deliberately not landed

| finding | why not |
|---|---|
| | |

## For the weekly job

<What to cluster with other runs: the issue ids, with the layer that has to land them.>
