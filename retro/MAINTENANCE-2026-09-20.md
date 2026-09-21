# Maintenance note: 2026-09-20

The first note in this directory, and the one that landed v3.0.0. It follows
`workflow/templates/MAINTENANCE.md`, because a format invented for the first note is a format
no later note can be compared with.

- starting HEAD: the last v2.1.0 tree (no working clone existed with history; the workspace was created by cloning `main`)
- tree at start: clean
- runs in flight: none
- mode: **full** -- no run was in flight, so landing was permitted

## Health check

| check | result |
|---|---|
| `ledger.py check` | OK -- 0 runs, 0 open |
| `check_shared.py` | OK after `attach.sh`; two forks were found and replaced before it (see below) |
| `check_guards.py` (16 guards fired, tree restored after each) | OK |
| `check_guards.py` (15 guards fired, tree restored after each) | OK |
| `check_docs.py` | OK -- 11 channels, 8 gates, all subcommands, the layout, the MathAtlas bridge, the pointer, the ledger contract; budgets 54/130 and 720/820 |
| `write_agents.py --check` | OK -- 8 agent definitions match the generator |
| test suites (3) | `test_anchor` all pass, `test_delegation_gate` all pass, `test_gate_guards` all pass |
| fixtures (`exhausted`, `fabrication`) | not re-run this note: the change touches neither the battery, the gates, the terminal logic nor the anchor |
| fixture `solved` | not run: the Lean path, the gates, the terminal logic and the anchor are untouched, which is the condition the contract sets |

## What was landed, and why

The change is architectural, not behavioural: the engine's verdicts are identical and no test
was changed to make anything pass. What changed is where the workflow lives and what a run is
required to leave behind.

| file | what changed | false verdict the old behaviour produced |
|---|---|---|
| `SKILL.md` | 629 lines of contract became a 54-line pointer to the workspace | — (the pointer is the change; its failure mode is covered by `check_pointers`) |
| `WORKFLOW.md` | new: the contract, moved out of `SKILL.md` and extended with the three obligations | the skill existed as a full copy per agent, so "the workflow was updated" was a claim about one copy |
| `workflow/workspace.md` | new: the one-copy architecture, `attach.sh`, fork detection | a copy per agent is a fork per agent, and nothing said so |
| `workflow/ledgers.md` | new: the mandatory record | a run that reached SOLVED and left no record taught the workflow nothing, and nothing noticed |
| `workflow/retrospective.md` | new: the post-run procedure and the layer boundary | "the workflow improved" had no mechanism, and the one that existed (editing the skill mid-run) is the conflict pitfall 51 records |
| `workflow/maintenance.md` | new: the weekly contract | a week of issues stayed a week of issues |
| `workflow/templates/` | new: RECORD, ISSUES, OUTPUTS, RETRO, MAINTENANCE | — |
| `scripts/ledger.py` | new: the ledger tool; `close` refuses without a retrospective | a ledger requirement nothing enforces is a preference |
| `scripts/check_shared.py` | new: the fork check | pitfall 51's divergence, one generation later |
| `scripts/check_docs.py` | the pointer, the ledger, portability; the run-layout block is located by its marker; two size budgets instead of one | a checker that passed while checking nothing (twice -- see below) |
| `scripts/tests/test_anchor.py` | five hardcoded interpreter paths became `sys.executable` | "the anchor suite passes" was true on one machine, about the guard that decides whether a run answered its question |
| `.gitignore` | the ledger is tracked; run artifacts, `LOCAL.md` and fork backups are not | `/runs/` would have made the ledger uncommittable, and the ledger is the point |
| `README.md`, `RELEASING.md`, `install/` | the one-copy install, the ledger in the quick start, the portability rule, the weekly prompt | a documented command spelled with a real absolute path reads as verified and works on exactly one machine |
| `references/pitfalls.md` | defects 56 and 57; the spelled-out count in `README.md` followed | a defect log that grows while the count the docs state does not is pitfall 44 again |

## The two forks, and what they were

`check_shared.py` found the skill present as a full copy in both `~/.workbuddy/skills/` and
`~/.workbuddy-ai/skills/` -- the arrangement pitfall 51 describes, still in place. Both copies
were byte-identical to the last release when this note was written, which is precisely why the
check exists: they were identical *then*. `attach.sh` moved both aside to
`.arl-fork-backup-<date>/` inside their skills directories (nothing was deleted) and replaced
them with symlinks to the canonical workspace.

## New guard demonstration

Sixteen faults are injected one at a time by `scripts/check_guards.py`, each confirmed
refused, and the whole tree confirmed restored after each -- the harness rolls the tree back from
a snapshot and asserts the rollback, because a fault that renames or deletes a file leaves a trace
that restoring one file's content does not remove:

| injected | refused |
|---|---|
| the pointer aimed at a workspace that does not exist | `SKILL.md points at .../ARL-nope, which does not exist` |
| a relative path the pointer names that does not exist | `SKILL.md names workflow/ledger.md, which does not exist` |
| a ledger template renamed without the tool following | `scripts/ledger.py uses template RETRO.md, which is missing` |
| a home directory hardcoded into a document | `docs hardcode a home directory /Users/someone/` |
| a home directory hardcoded into a script | `scripts/ledger.py hardcodes a home directory` |
| the pointer grown past its budget | `SKILL.md is 135 lines, over the 130-line budget` |
| the run-layout block deleted from `WORKFLOW.md` | `WORKFLOW.md documents no run directory` |
| a promise about a run file `init` does not create | `docs promise ghost_artifact.jsonl ...` |
| a run closed with no retrospective | `REFUSED: ... has no retrospective` |
| a row hand-written into the generated index | `runs/README.md is stale` |
| a second copy of the workflow in a skills directory | `fork ...: a second copy of the workflow lives here` |

**Three of the fifteen were found by the injection and not before it**, which is the reason
the contract requires a demonstration rather than a test that passes:

- the pointer-path check was anchored at the backtick, so every path written as `$WS/...`
  matched nothing. The check passed while checking nothing, in the release whose whole point
  was that an indirection must resolve.
- the run-layout check accepted a `<run>/` block in *any* document, so deleting it from the
  contract left the check green on the strength of a copy in `README.md`.

- the index regenerator *appended* a second generated table when the markers were damaged
  instead of repairing the file, and the checker read the first table -- so it validated a stale
  block while the live one sat below it, and reported "the index is current" about the wrong
  table. Found because a case **did not fire**, which is the loudest kind of demonstration there
  is. `splice` now rebuilds the file down to one block, `check` reports a second block, and a
  table row on either side of the block is a failure.

All four are fixed, and they are recorded as pitfalls 56, 57, 58 and 59.

## Rejected, and why

- **Letting a run amend the engine in its own retrospective.** The argument for it is real: the
  run has the context, and the retrospective happens after the terminal state is fixed. Rejected
  because one run's evidence is a thin basis for changing a verification criterion, and because
  the engine is the instrument -- the same conflict as *the adversary is never the builder*.
  Engine findings go to the ledger with `--layer engine` and are landed here, in a session with
  no run in flight.
- **Committing the engine run directories into `runs/`.** The ledger needs the record, not the
  artifacts: Lean sources and artifact tables make the repository heavy and the diff unreadable,
  and the paths plus hashes in `OUTPUTS.md` are what make a record auditable.
- **Making `SKILL.md` a symlink to `WORKFLOW.md`.** A pointer that is *read* can say what to read
  next; a symlink silently makes the loaded surface 720 lines again, which is the budget the
  split exists to respect.

## Deferred

| issue | why | what would unblock it |
|---|---|---|
| the `solved` fixture was not re-run | the change touches no verdict path, which is the stated condition for skipping it | any change to the Lean path, the gates, the terminal logic or the anchor |
| `install/install-check.sh` was syntax-checked, not executed end to end | it is the acceptance test for a *bundle* layout on another machine; running it here would test the clone layout it already covers | the next bundle, or a fresh machine |

## Correction, before the release was a day old

The v3.0.0 commit contained one file it should not have: `workflow/templates/RETRO.md.hidden`, left behind by the injection harness.
The harness renamed the template to demonstrate the renamed-template guard and restored it by writing the original bytes back -- which recreated `RETRO.md` and left the renamed copy in place. The guard fired correctly; the *harness* was the defect, and `git add -A` staged the leftover.

It was caught by listing the workspace tree, not by the checks: every check was green, and the file list had been read through `head -30` while the stray was line 31.

**Then the harness made the same mistake twice more.** Its first version restored a renamed
file's *content* and left the new name behind (`RETRO.md.gone`, then `MAINTENANCE.md.gone`). And
the run after that had the leftover *inside its baseline*, so its "the tree was restored"
assertion passed while the file sat in the tree for the rest of the session -- an assertion that
had absorbed the very junk it was meant to detect. Three fixes: the rollback sweeps the names the
faults create, the harness **refuses to start** if one is already present, and the final assertion
compares `git status --porcelain` before and after instead of hashing only the files it knows
about. The strengthened harness then failed on its first run, on `MAINTENANCE.md.gone` -- which is
the only recommendation a guard needs.

**The general rule.** An injected fault that *renames* or *deletes* something leaves a trace that restoring the content does not remove. A demonstration has to assert the tree, not just the file it touched -- and a release has to read the whole staged list, because every check can be green over a tree carrying rubbish.

## Addendum, 2026-09-21: the discovery was itself a list of names

The question that produced this was "which workspace does the skill point to, and why does it
behave differently on Windows?" -- and chasing the Windows half found a defect of exactly the
kind the workspace arrangement exists to remove, in the code that arranges it.

`check_shared.py` and `attach.sh` found the skills directories by **product name**:
`.workbuddy*`, `.claude*`, `.codex*`, `.agents`, `.config/*`. That list was blind twice:

- on a Windows machine it misses `.trae-cn/skills`, which is where that machine's agent keeps
  its skills -- so the one machine whose arrangement most needed checking was the one it could
  not see;
- on this machine it misses five of ten: `.agent-flow`, `.codebuddy`, `.hermes`, `.omni-flow`
  and `.zcode` all hold a `skills/` directory, and none of them was examined. The check said
  "every entry points at the one workspace" while having looked at half of them.

**False verdict it would have produced.** "every agent on this machine reads the same workflow",
from a check that had enumerated the agents it knew about. It is the same defect as a copy of a
skill that somebody has to remember to update, and it was in the tool written to detect exactly
that.

**Fix.** Discovery by shape: any hidden directory in `$HOME` with a `skills/` subdirectory, plus
`~/.config/*/skills` and `~/skills`. `attach.sh` notes a discovered directory that holds no other
skill, so an unexpected target is visible in the output rather than attached to in silence. All
ten directories on this machine now hold a symlink to the workspace. A new demonstration case
plants a fork under a *fake* `$HOME` at `.trae-cn/skills` and asserts that the check finds it,
which is the only way to test a discovery rule that is supposed to work on a machine this one
cannot see.

`workflow/workspace.md` gained a **Two machines** section: the unit of the design is one machine
and one workspace, what crosses machines is the repository (workflow in by `git pull`, runs out by
push), `LOCAL.md` is per machine and must stay so, and a merge conflict in an append-only registry
is resolved by the union of both sides -- never by choosing, because both machines' runs happened.

## Addendum 2, 2026-09-21: what a Lean compile actually costs, and how many of them the engine paid

The question was "does every compile rebuild Mathlib, can that be optimised, or is that Lean's
design?". The premise is two mistakes in one sentence, and the corrections decide what to do:

- **It is not a rebuild.** Mathlib is precompiled to oleans; `lake env lean f.lean` deserialises
  them. A rebuild happens only when they are stale or absent: a changed toolchain, a deleted
  `.lake/build`, edited Mathlib sources, or a fresh clone that never ran `lake exe cache get`.
- **It is per process, and that is the design.** Lean's incremental machinery lives in a
  long-lived process. A one-shot `lean` invocation starts from the oleans every time, because an
  elaboration environment is not serialisable across processes. So the cost that dominates is the
  **load**, and the unit to economise on is the **invocation**, not the file.

Three sub-costs, with three different cures: build (hours, once, `lake exe cache get`) / load
(seconds to minutes, per invocation, reduced by narrow imports) / elaborate (milliseconds, the
file). The engine paid two invocations per claim per verification pass -- the claim's file and the
generated weak-tactic probe -- and **a fresh process per pass**, so nothing was ever reused.

| landed | what it changes |
|---|---|
| `arlib/lean.py`: the compile cache is persisted in the run's `lean/.compile-cache.jsonl` | a repair round pays for what it changed, not for what the run contains. Previously the cache was in-process and died when `ar verify` exited |
| the cache key gained the **toolchain identity** (toolchain file, olean-tree mtime, lake path) | a result can no longer be served across a rebuilt Mathlib or a changed toolchain |
| the channel evidence gained `compile_cache: hit|miss`, `compile_seconds`, `compile_at` | a reader of the deliverable can tell a compiler run from a reuse, and the reused compile's own duration is what gets printed |
| `references/protocol.md`: **Lean verification granularity and cost** | the five levers, cheapest first, and the one that is not a fix (deleting `.olean`s to "clean") |
| the formalizer's brief: **two costs, three orders of magnitude apart** | the language server is the drafting instrument at seconds per question; `lake env lean` is the battery's instrument at minutes per invocation, and a delegate that spends one on a question the LSP can answer has wasted the run's budget |
| `scripts/tests/test_lean_path.py` (new, 17 assertions + a scenario) | the cache and its invalidation rules, driven by a **stub `lake`** -- so it runs on a machine with no toolchain at all, which is this one |

**Measured, in the unit that matters.** Three verification passes over six files (three claims ×
claim file + probe), two files rewritten in pass 2 and one in pass 3, each pass a fresh process --
the real shape of a repair loop:

| | invocations |
|---|---|
| without the persisted cache | **18** |
| with it | **9** |

At minutes per invocation that is the difference between a repair round costing an hour and
costing half of one, and it grows with the number of claims and the number of rounds.

**Two defects found while building it, one by the suite and one by reading.** The suite's own
"the result says it was a hit" assertion failed: an in-process hit returned the stored dict
unchanged, so the evidence said `cached: False` for a compile nobody had performed -- the line
existed to distinguish exactly that, and it was reporting the opposite. The second was a hole in
the design rather than in the code: the toolchain id was memoised per process, so a Mathlib
rebuilt *while a run was in progress* would have left the process serving verdicts against the
tree that had just been replaced. It is now recomputed per call; microseconds against minutes.

**Not landed, and why.** Batch several claims into one invocation and bisect on failure: the
policy is in `references/protocol.md`, and it is the right answer to "too fine is slow, too coarse
hides the error" -- but the batch file becomes a *derived artifact* standing between the per-claim
file and the verdict, and the per-claim file is the unit of evidence. That deserves a real run
demonstrating it rather than a maintenance release reasoning about it, so it is recorded here as
the proposal it is, with its measurement: a batch of k claims turns k invocations into 1 plus the
bisection walk, `2·log2(k)` on the failing path.

**Machine state.** This machine has no Lean toolchain -- it was uninstalled on 2026-09-20 (the
directory is in the Trash as `.elan-lean-uninstall-20260920`) and the user's instruction is not to
install one here. So `solved`, the only end-to-end exercise of the Lean path, **was not run**: it
cannot be. Every other check in the battery ran, and the changed code path is covered by the new
suite, which was built to need no toolchain for exactly this reason. The Lean channels correctly
report `SKIP` here, and `WORKFLOW.md`'s prerequisites now say that this is a statement about the
machine, not about the claim, and not something a run may repair by installing 6-10 GB.

### Same day, second pass: the kernel channel had no outcome classes, and one of them was a crash

Reading the Lean cost model against the engine turned up two things that were not cost questions at
all.

**A compile that never finishes killed the run.** `compile_file` raises on `TimeoutExpired`, and the
kernel channel was a one-line passthrough -- `ch_lean_kernel(run, claim) -> leanch.check(...)` -- with
no handler, and the battery's per-claim loop has no handler either. So the exception left the
channel, left the battery and left the CLI: the most expensive case in the whole engine, a proof that
does not finish, was the one case that produced a traceback instead of a verdict, after possibly an
hour of work, and recorded nothing. It is a **`SKIP`** now, with the measurement, and with the reason
stated in the refusal: a wall-clock bound is a property of the machine, so it is not a refutation and
must not look like one.

**Five failures were reported as one.** `sorry`, an ordinary error, an exhausted heartbeat budget, a
reached recursion bound and a wall-clock timeout all arrived as "Lean compilation failed (exit code
1, N error(s))" -- and they have four different repairs between them. The verdict now carries
`evidence.outcome`, and an exhausted budget says so in its own words and routes the repair to
`ar triage --cause threshold` rather than inviting a re-run of the same file. The engine also passes
`-DmaxHeartbeats=200000` explicitly (Lean's own default, stated rather than inherited) and records it
in the evidence, so a verification log says which budget produced its verdict; and `scan_source`
refuses `set_option maxHeartbeats 0` the way it refuses `sorry`, because removing the bound is not a
wider proof, it is the one setting that makes elaboration unable to stop.

**Two rules were missing from the briefs, not from the code.** The formalizer now looks a lemma name
up with `ripgrep` over the local Mathlib tree before asking the elaborator -- milliseconds and exact,
against a load per failed guess -- and is told never to run `lake build` as a way of checking, which
compiles everything downstream of the edit to learn nothing about the claim. The install runbook
gained the trap that cost this session an hour: **a sandbox does not show `~/.elan` or `~/mathlib4`
to the process it runs**, so the three Lean channels `SKIP` together and it looks like Lean is not
installed. The cure is `AR_LAKE`/`AR_MATHLIB` pointed at a tree the sandbox can see -- **not a
toolchain copied into the shared workspace**, which holds knowledge and history rather than
environment (the first version of this paragraph said the opposite, and `workflow/workspace.md` now
states the boundary) -- and the diagnosis has to be made with `ls` from the same process.

**Measured, not asserted.** `AR_LEAN_BASELINE=1` makes the engine compile a file containing exactly
the target's import lines and record it as `evidence.import_baseline_s`, next to the compile's own
duration, with the difference as `evidence.elaboration_s` -- so "is my proof slow or is my import
slow?" has a number instead of an opinion. It is off by default: one extra invocation per import set
per run is not worth paying for a diagnostic nobody asked for.

The suite grew from a cache test to the whole Lean path and was renamed `test_lean_path.py`: 26
assertions, every one of them driving the engine through a **stub `lake`**, including the regression
above (a compile that never finishes must return `SKIP`, not raise) and the outcome classes. It runs
on a machine with no toolchain, which is this one.

## Published

- commit: `main` after v3.0.1
- version: 3.0.1
- verified: local == GitHub by blob sha for the changed files
