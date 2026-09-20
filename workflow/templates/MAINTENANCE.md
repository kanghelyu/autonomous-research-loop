# Maintenance note: {{date}}

- starting HEAD: `{{head}}`
- tree at start: {{tree}}
- runs in flight: {{in_flight}}
- mode: {{mode}}   <!-- full | read-only (a run was in flight) -->

## Health check

| check | result |
|---|---|
| `ledger.py check` | |
| `check_shared.py` | |
| `check_docs.py` | |
| `check_guards.py` (every guard fired, tree restored) | |
| `write_agents.py --check` | |
| test suites (3) | |
| fixtures (`exhausted`, `fabrication`) | |
| fixture `solved` (only if the Lean path, gates, terminal logic or anchor changed) | |

## Material read

Runs since the last note; issues by layer and severity; retrospectives; the CHANGELOG.

## Clusters

| cluster | runs citing it | layer | bar met? | action |
|---|---|---|---|---|
| | | | | landed / deferred / needs the user |

## Landed

| file | what changed | false verdict the old behaviour would have produced |
|---|---|---|
| | | |

## New guard demonstration

For every guard landed this week: the fault injected, the exact refusal observed, and
the fact that the tree was restored. A guard that has never been seen to fire is not a
guard.

## Rejected, and why

## Deferred

| issue | why | what would unblock it |
|---|---|---|
| | | |

## Published

- commit: `{{commit}}`
- version: {{version}}
- verified: local == GitHub by blob sha for the changed files
