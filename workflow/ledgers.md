# The ledgers: what every agent must write, and where

A run that reaches `SOLVED` and leaves no record has taught the workflow nothing and
cannot be audited. Recording is therefore a **step of the loop**, not a courtesy, and it
happens in one place for every agent on the machine: the workspace `~/ARL`.

## The three directories

    ~/ARL/runs/<run-id>/        the record of one run
    ~/ARL/issues/registry.jsonl one line per issue, across all runs
    ~/ARL/retro/<run-id>.md     the retrospective of one run

`<run-id>` is `YYYY-MM-DD-<slug>`, unique across agents: two agents running on the same
day must not collide, and a slug derived from the question is what makes the ledger
readable a month later.

### `runs/<run-id>/`

| file | what goes in it |
|---|---|
| `RECORD.md` | the question verbatim, the anchored criterion, the terminal state, the gates and their evidence, where the engine run directory is |
| `ISSUES.md` | every issue the run found, one heading each, with the layer it belongs to and the evidence |
| `OUTPUTS.md` | every deliverable: path, sha256, one-line verdict -- the record of what was produced, not a copy of it |

### `runs/registry.jsonl` and `issues/registry.jsonl`

Append-only JSON lines; the human `README.md` tables in `runs/` and `issues/` are
**generated** from them and never edited by hand. A run event line:
`{"event","id","ts","agent","host",...}`. Append-only does not guarantee concurrent safety.
Use one actual append lock, or separate owned worker receipts ingested by one integrator;
that integrator owns index regeneration. Verify script locking rather than assume it.

## The commands

The ledger has one tool. Use it rather than editing the files by hand: the tool writes
the per-run markdown, the registry line and the index together, so they cannot disagree.

```sh
AL="$ARL_WORKSPACE/scripts/ledger.py"        # default workspace: ~/ARL

$AL open    --id 2026-09-20-lbg-hsmi --question "<the question, verbatim>" --run-dir /path/to/engine/run
$AL record  --id <run-id> --terminal-dir /path --summary "one line: what the run established"
$AL issue   --id <run-id> --title "<the defect>" --severity high --layer engine --evidence "<file:line or run path>"
$AL outputs --id <run-id> --path <deliverable> --note "verified, SOLVED"
$AL retro   --id <run-id>                  # create retro/<run-id>.md from the template
$AL close   --id <run-id>                  # mark the run closed in the index
$AL index   --write                        # regenerate runs/README.md and issues/README.md
$AL check                                  # exit 1 if any run is missing a record, an issue list or its retrospective
```

## When each one is written

The order is the point: the record is opened **before** the run, so the run id exists
when the questions start, and the gaps are visible if the run is interrupted.

1. `open` at `ar init`, in the same turn. The question is copied verbatim -- a retyped
   question is a paraphrase, which is the drift `anchor.json` exists to detect.
2. `issue` the moment a defect is seen. A defect observed during a run but written
   down afterwards is a defect that will be half-remembered; the evidence is the file
   that was open at the time.
3. `outputs` after `ar render`, with the hash.
4. `record` and `retro` after `ar finish` has fixed the terminal state.
5. `close` last. **A run is not finished until `close` has run**, in the same sense that
   `ar render` before `ar finish` is not a deliverable: the state it reports is not yet
   fixed.

## What `check` refuses

`$AL check` is the mechanism behind the requirement -- a ledger requirement nothing
enforces is a preference. It fails when:

- a run directory exists but is missing `RECORD.md`, `ISSUES.md` or `OUTPUTS.md`;
- a run is `closed` and has no `retro/<run-id>.md`;
- a line in `runs/registry.jsonl` names a run id with no directory, or a directory has
  no opening event;
- the generated `runs/README.md` / `issues/README.md` no longer match the registry
  (someone hand-edited the index, or ran `close` without `index --write`).

The weekly maintenance job runs `check` first, because a weekly review over an
incomplete ledger produces confident conclusions from missing data.

## Boundaries

- An agent writes **its own run's** record. It does not edit another run's record, ever:
  a run's account is evidence about the run, and evidence that can be edited afterwards
  is not evidence. (The one exception: a reviewer correcting a factual error, recorded
  as an appended correction line, not a rewrite.)
- The ledger is not a scratch pad. `decisions.md`, `progress.log`, `claims.jsonl` and
  the failure archive belong to the *engine run directory*; the ledger holds what a
  later reader or the weekly job needs, not the run's working state.
