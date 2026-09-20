# Retrospectives

One file per closed run, plus the weekly maintenance notes. Written by `scripts/ledger.py
retro --id <run-id>` from `workflow/templates/RETRO.md` and filled in by the orchestrator
that ran the run, in the same session, once `ar finish` has fixed the terminal state.

The procedure, and the boundary between what a run may amend and what it may only report
on, is `workflow/retrospective.md`. Read it before writing one.

| file | what it is |
|---|---|
| `<run-id>.md` | the retrospective of one run: the five questions, what was landed, what was deferred |
| `MAINTENANCE-<date>.md` | the weekly maintenance note: the health check, the clusters, what was landed and why |
| `CHANGELOG.md` | one line per change to the workflow layer, with the run that demonstrated it |

## Why the retrospective lives here and not in the run directory

The run directory belongs to the engine and is a working state: `claims.jsonl`,
`progress.log`, the failure archive. The retrospective is about the *workflow*, it is read
with the other retrospectives, and it is the input the weekly job clusters. Keeping it
next to them is what makes a week of runs reviewable at once.

A retrospective may be incomplete. An incomplete one is still evidence; a missing one is
what `scripts/ledger.py check` refuses.
