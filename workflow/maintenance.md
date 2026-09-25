# The weekly maintenance job

The retrospective improves the workflow one run at a time. This is the other half: a
scheduled session that reads a week of ledgers at once, clusters what the runs
independently found, and lands the changes a single run may not -- above all the engine
changes, which no run in flight is allowed to make.

Nothing in this repository schedules anything. This file is the **contract** the
scheduled session follows; the schedule itself belongs to the host that runs it. A
self-contained prompt for that host is in `install/WEEKLY-PROMPT.md`.

## Preconditions

The job is unattended and must not be able to wedge a run:

- **Is a run in flight?** Check the registry for a run that is not `closed`, and the
  run directory's `progress.log` for a `start` beat with no matching `done`. If one is
  in flight, the job is **read-only** this week: it produces the maintenance note and
  the issue triage, and lands nothing. Editing `workflow/*.md` under a running session
  changes the contract that session is halfway through obeying, which is the failure
  this rule exists to prevent.
- **Starting point.** Record `git rev-parse HEAD` and `git status --porcelain`. A dirty
  tree is not a reason to stop; it is a reason to say so in the note.
- **The job is bounded, and it records its partial.** It runs on a host that will kill it at
  some timeout, and a killed pass reports *nothing* -- so an unobserved week is
  indistinguishable from a quiet one. Do the health check and the sweep first, then cluster,
  then land in decreasing order of value; if the box closes before the landing is done, write
  what was established, what was rejected and what is left into the maintenance note and end.
  A recorded partial is a week's work; a timeout is not.

## Step 1 -- the health check, before reading anything

```sh
AL="$ARL_WORKSPACE/scripts/ledger.py"
$AL check                     # ledgers complete?  exit 1 = the week's data has holes
$AL index --write             # regenerate the human tables from the registry
python3 scripts/check_shared.py   # does every agent still point at this workspace?
python3 scripts/check_docs.py     # do the docs still agree with the engine?
python3 scripts/check_guards.py   # does every guard still refuse what it was written to?
python3 scripts/write_agents.py --check
python3 scripts/tests/test_anchor.py
python3 scripts/tests/test_delegation_gate.py
python3 scripts/tests/test_gate_guards.py
python3 scripts/tests/test_lean_path.py   # the compile cache, on a stub: needs no toolchain
```

A failure here is the first finding of the week and is fixed before the review
proceeds: a weekly review over an incomplete ledger, or over docs that no longer match
the engine, produces confident conclusions from missing data.

## Step 2 -- read the week, and then the whole corpus

Material, in this order:

1. runs opened or closed since the last maintenance note -- `runs/registry.jsonl`,
   then the run records themselves;
2. `issues/registry.jsonl`, by layer and severity;
3. `retro/*.md` from the week, including the amendments they proposed and did not land;
4. `retro/CHANGELOG.md` -- what has already been landed, so a finding is not re-landed;
5. for every run closed this week that carries a headline result: `review/POSITIONING-RECHECK.md`
   must exist and its first line's date must lie inside that run's lifetime
   (`positioning re-checked <YYYY-MM-DD>`). A missing one, or one dated before the run opened, is a
   finding of the week -- it means a positioning claim went out with an inherited date
   (`references/pitfalls.md` item 61);
6. `retro/TICKS.md` -- the week's campaign tick blocks. A tick is the one pass that sees a
   campaign as a whole while it is still moving, so its blocks carry the defects a single run
   could not see: a dead lane nobody reported, a marker whose run already had a terminal, a
   citation that resolves to no directory. Cluster them by cause like any other material and
   apply the tick layer's own bar (`workflow/tick.md`). A week of blocks all saying `ACTION
   LIST: empty` is a finding too -- it is the healthy case, and it is recorded rather than
   treated as a job that failed to do anything.

### The standing sweep, which is not the week

The bar in Step 3 asks for **two independent runs** citing the same defect, and a week
rarely contains two: the second occurrence is usually months old, in a run that closed
before the last note. A review that reads only the week can therefore never meet its own
bar for the changes that matter most, and it will land the cheap ones instead. So read
these in full, every time:

7. **every `retro/*.md`**, not only the week's. Reach back into the archive *by grep*, for
   the finding you are currently holding -- a defect seen once this week and once eight
   months ago is one finding with two pieces of evidence, and that is the bar met, with the
   second citation being the thing you could not have had from the week alone;
8. **`workflow/lessons.md` in full** -- the wave-by-wave cost log, and the place a defect
   lands when it never produced a per-run finding of its own;
9. **every tick log there is**: `retro/TICKS.md`, plus the logs of campaigns that keep
   their own outside this workspace (the observed shape is
   `<campaign>/.codebuddy/automations/<automation-id>/memory.md`, and it can be large --
   grep it, do not read it end to end), plus **the scheduled host's own run history** where
   the host exposes it. The last one is the one most often missed and it answers a question
   no run record can: a scheduled pass that ended `success:false` at the host's own timeout
   reported *nothing*, so a job that has been silently reporting nothing looks exactly like
   a job with nothing to report;
10. **`runs/registry.jsonl` as a whole**, not the week's slice: counts by terminal state,
    and the distribution of the reason on `close`. A cluster of one reason is a finding
    about the workflow even when no single run filed an issue about it, and the counts the
    documents claim (a spelled-out total, a channel count, a defect-log count) are generated
    from here rather than maintained by hand -- `check_docs.py` compares some of them, and
    the ones it does not compare are the ones that drift.

**Reading is global; landing is not.** The sweep exists so that a finding can be *justified*
by the whole record, not so that the job has more to do. Every change still has to clear the
Step 3 bar on its own, and "the sweep read a great deal and this looks like an improvement"
is not a bar -- it is the failure mode named at the end of this file, arriving through a
larger door.

## Step 3 -- cluster, and apply the bar

Group the issues by *cause*, not by wording: the same defect reported by three runs in
three vocabularies is one finding with three pieces of evidence.

| the change | the bar |
|---|---|
| a workflow-doc or brief change | one run that demonstrates it, with a cited false verdict |
| a new guard in the engine | **two independent runs** citing the same defect, or one run plus a replayed historical case |
| a change to what counts as a verified result (a channel, a gate, the anchor, the battery) | the user decides. Present it; do not land it |
| a change to the tick contract or its script (`workflow/tick.md`, `scripts/tick.sh`) | **two tick blocks** naming the same defect with the false verdict it produced, or one block plus a replayed historical case; a new check inside the script also needs its fault injected and its refusal observed |
| a change to what the tick counts as healthy (a threshold, a liveness window, the invariant offset) | the user decides. Present it; do not land it |

A guard that has never been seen to fire is not a guard. Before landing a new one,
**demonstrate it**: add a case to `scripts/check_guards.py`, which injects the fault, asserts
the refusal and rolls the whole tree back -- then paste the run into the maintenance note. A
guard that cannot be demonstrated this way is not ready to land, and a case that does not fire
is itself a finding: two of the v3.0.0 checks passed while checking nothing, and only the
harness said so.

## Step 4 -- land it, in the layer it belongs to

- **Every layer is in scope, and each has its own battery.** This job is the only one that
  may land in all of them, so it is the only one that can fix a finding where it belongs:
  the engine (`scripts/arlib/**`, the gates, the channels, `check_docs.py`, the tests), the
  workflow documents (`WORKFLOW.md`, `workflow/*.md`), the agent briefs (`agents/`,
  regenerated by `scripts/write_agents.py` and never edited by hand), the tick layer
  (`workflow/tick.md`, `scripts/tick.sh`, `retro/TICKS.md`), the install and host surface
  (`install/*`, `README.md`, `references/*`, including the counts the documents spell out),
  and the ledger contract (`workflow/ledgers.md`, `scripts/ledger.py`). Take the layer from
  the *cause* rather than from where the fix is easiest: a finding landed one layer away
  from its cause is re-discovered by the next run that hits it, and the next landing then
  looks like a regression.
- **Engine changes**: edit `scripts/arlib/**`, regenerate the agent briefs, extend
  `check_docs.py` where the change is checkable, run the full battery --
  `check_docs.py`, the three test suites, the `exhausted` and `fabrication` fixtures,
  and the `solved` fixture (~8.5 min with Lean) whenever the change touches the Lean
  path, the gates, the terminal logic or the anchor. Bump `version:` in `SKILL.md`; bump
  `description:` too when the change alters what the skill does rather than how it is
  worded.
- **Workflow-doc changes** the retrospective could have landed but did not: same
  procedure, smaller battery.
- **Deferred findings** stay in the issue ledger with a note saying why. An issue that
  is neither landed nor explicitly deferred is the one that gets re-discovered.
- **A new defect entry** in `references/pitfalls.md` carries its false verdict, and then
  the spelled-out count in `README.md` must be extended in the same commit --
  `check_docs.py` compares the two.

## Step 5 -- publish and record

```sh
git add -A && git commit -m "vX.Y.Z: <one-line claim>" -m "<what changed, and the false
verdict the old behaviour would have produced>"
git push origin main
```

Mirroring rule: **the clone and GitHub are byte-identical**, verified by blob sha rather
than by URL (`git rev-parse HEAD:<file>` against the contents API). The repository is
private, so an unauthenticated fetch returning 404 is not a failure.

Then write `retro/MAINTENANCE-<date>.md` from `workflow/templates/MAINTENANCE.md`: the
starting HEAD, the health check results, the clusters, what was landed, what was
rejected and why, what was deferred, the version bump, and the commit sha. Append its
one-line entry to `retro/CHANGELOG.md`.

## Step 6 -- escalate exactly one message

Send the user a short message -- conclusion first, no process narrative -- only when one
of these is true:

- a change to what counts as a verified result is waiting on their decision;
- a boundary or licence question (the vendored snapshot is the standing example);
- a durable convention changed, so it belongs in their memory rather than in a diff;
- the job could not land it because a run was in flight, and the finding is severe.

Otherwise the note in `retro/` **is** the report. A weekly job that always needs a human
is a weekly interruption with a cron expression.

## The failure mode to avoid

A maintenance job that always lands something. The ledger's value is that it makes a
*silent* week visible; a week in which nothing was found and nothing was changed is a
valid outcome and is recorded as one, in the same place and the same format. The
temptation to justify the schedule retroactively is how a workflow acquires rules that
no run asked for. **The standing sweep returns the same temptation through a larger
door**: a job that reads the whole corpus will always be able to *find* something, and
finding is not the bar. The sweep buys better *evidence* for a finding, never a licence
to land a finding of its own.
