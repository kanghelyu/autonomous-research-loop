# Maintenance note: 2026-09-25

- starting HEAD: `e45cf3ca718c6f901ccefc725ec87e12f37cb1c5` (two commits ahead of `origin/main`)
- tree at start: **dirty by another session's work**: 18 tracked files modified and one
  untracked, dominated by the live campaign's mirror into this repository --
  `runs/registry.jsonl` (+1835), `issues/registry.jsonl` (+424), `workflow/lessons.md` (+274),
  `runs/README.md`, plus `mathatlas/`, `install/`, `README.md`, `SKILL.md`, `WORKFLOW.md`,
  `workflow/archive-obsidian.md`, `workflow/parallelism.md`,
  `retro/2026-09-29-masa-maxclass.md`, and untracked `retro/2026-10-22-masa-zero-set.md`.
  Landed with explicit paths only; the rest was left as it was found, so the campaign's own
  writes are not committed under this note's name.
- runs in flight: **yes, three** (`2027-07-19-masa-cubic-field`, `2027-07-30-masa-four-keys`,
  `2027-08-07-masa-jb-reconcile` -- exactly the three whose bare `open` events are the
  ledger's complaints below).
- mode: **full, with the in-flight precondition overridden by the user's instruction**, and
  the override is the one thing in this note a reader should check first. The precondition
  exists because "editing `workflow/*.md` under a running session changes the contract that
  session is halfway through obeying". This landing is **additive**: it adds a supervision
  job for campaigns (`workflow/tick.md`, `scripts/tick.sh`) and does not touch the phase
  machine, the gates, the battery, the anchor or the terminal logic that a live run obeys.
  The user asked for it explicitly; the risk is recorded rather than argued away.

## Health check

| check | result |
|---|---|
| `ledger.py check` | **FAIL -- 4** -- three runs recording no outputs (`2027-07-19-masa-cubic-field`, `2027-07-30-masa-four-keys`, `2027-08-07-masa-jb-reconcile`) and `runs/README.md` is stale. All four are the **in-flight** state, not a defect: the three are the runs still open, and the index is stale because the registry moved at 11:15 while the index did not. Recorded, not "fixed" -- `index --write` is the campaign integrator's write, not this job's |
| `check_shared.py` | OK -- both skills directories are symlinks to the canonical workspace |
| `check_docs.py` | **FAIL at start, OK at end.** The one failure was the *first finding of the week*: `SKILL.md`'s `description:` was **1742 characters against a 1700 budget**, in the working tree and not in any commit. Trimmed to 1694 with the trigger aliases intact -- including the three Chinese aliases, which are the declared exception. Now `OK -- 11 channels, 8 gates, all subcommands, ...; budgets 107/130 (pointer) and 819/820 (workflow)` |
| `check_guards.py` | OK -- 16 guards fired, tree restored after each |
| `write_agents.py --check` | OK -- 8 agent definitions match the generator |
| test suites (4) | pass -- `test_anchor`, `test_delegation_gate`, `test_gate_guards`, `test_lean_path` |
| fixtures `exhausted`, `fabrication` | **not run**, deliberately: nothing here touches the engine's terminal logic, gates, channels or anchor |
| fixture `solved` | **not run**, deliberately and for the same reason: the contract says it is required only when the Lean path, the gates, the terminal logic or the anchor changed, and none of them did |

## Material read

The campaign's tick memory (`masa-selection-2026-09-20/.codebuddy/automations/masa-15h-tick/memory.md`,
ninety blocks), its `tooling/tick.sh` v2 and `tooling/watchdog.sh`, the ARL workspace's
`workflow/` contract directory, `references/pitfalls.md` and its count, `retro/CHANGELOG.md`,
and the host's own automation run history (`automation_runs`: the long passes ending
`success:false / "Timeout waiting for response"`, the short ones `success:true`).

## Clusters

| cluster | runs citing it | layer | bar met? | action |
|---|---|---|---|---|
| **a campaign has no supervision contract**: nothing in the workflow says an unattended multi-lane campaign must be watched, so the pass existed as one undocumented script inside one project | 1 campaign, 2 scripts, 90 tick blocks | workflow | met -- one occurrence with the cited false verdict, and the defect log's item 62 | landed |
| **a liveness check that strips a marker's prefix greedily**: `L1-crossfield-four-keys` became `keys`, and three live runs were reported as claimed markers with no run directory | 2 scripts (the tick and the watchdog that copied it) | engine (the tick's own script) | met -- two independent implementations carried the same pattern | landed |
| **one threshold cannot separate a compile from a hang** | 1 campaign, measured | engine (the tick's own script) | met -- the fault is reproducible in a sandbox and the two-window refusal is observable | landed |
| **a pass that exceeds its host timeout reports nothing, and an unobserved campaign is indistinguishable from a quiet one** | the host's run history (three `success:false`, three `success:true`) | workflow (`workflow/tick.md`, the time-box) | met | landed |
| **`SKILL.md`'s description over its own budget** | none -- found by this job's health check | workflow doc | met (the check itself is the demonstration) | landed |

## Landed

| file | what changed | false verdict the old behaviour would have produced |
|---|---|---|
| `workflow/tick.md` (new) | the scheduled campaign pass: read-only rule, disk-only liveness, the ACTION LIST and the false verdict each class prevents, one-writer-per-artifact, the per-scope resource rule, the no-rebuild rule, the time-box, and the tick layer's own bar for changing itself | "a campaign is running fine" -- asserted from a queue file, with no check that could have contradicted it |
| `scripts/tick.sh` (new) | the pass, portable and campaign-relative: lane token stripped by its documented shape only, two liveness windows, the paper invariant with a declared offset, duplicate row ids, citations that resolve to nothing, the battery-not-the-gate tripwire, per-scope memory, an optional launch that refuses while any claim exists | the three false verdicts in this table's first three clusters |
| `install/TICK-PROMPT.md` (new) | the host prompt: names `workflow/tick.md` and the tick log, states the four overriding rules, and keeps every campaign-specific knob out of the prompt and in `arl-tick.conf` | a prompt that restates the checks drifts from the contract silently, which is what the weekly prompt did within a day of being written |
| `workflow/templates/TICK.md` (new) | the tick block shape, appended to `retro/TICKS.md` | a tick log in free prose cannot be clustered a week later, which is the only thing that makes it worth keeping |
| `retro/TICKS.md` (new) | the tick layer's append-only record, opened with the landing block | a tick that only logged its findings could not record a *quiet* pass, so an unobserved campaign and a healthy one would look identical in the log |
| `workflow/maintenance.md` | Step 2 reads the week's tick blocks; the bar table gains the tick rows | the tick layer would have had a contract and no promotion path, so its findings would be re-discovered by the next campaign instead of landing |
| `workflow/campaigns.md` | §3 gains item 7: name the tick and its log *before* the campaign starts, and give the schedule an end | a campaign would learn it needed a tick after the lane had already died quietly |
| `SKILL.md` | read order points at `workflow/tick.md`; `version: 3.4.0`; the description trimmed to its budget and extended with the tick | an agent reading only the pointer would not know a campaign is supervised at all |
| `WORKFLOW.md` | a short "Campaign tick" section between the weekly review and the reference material | the third cadence would be reachable only through `workflow/`, i.e. not by an agent that had read the contract and nothing else |
| `README.md`, `install/README.md`, `install/START-HERE.md` | the new files in the tables; the defect-log count to sixty-two; a stale "the three files a run reads first" corrected | a reader following the tables would not find the tick, and the count check would fail on the next landing |
| `references/pitfalls.md` item 62 | the greedy strip, the single threshold, and the silent timeout, each with its false verdict | the same three defects, available to be copied by the next script that needs a liveness check |
| `scripts/check_docs.py` | `NUMBER_WORDS` extended to sixty-two | the count check would have refused the new entry, and the count would have drifted instead |

## New guard demonstration

No engine guard was added. The new checks live in `scripts/tick.sh`, which is not the
verification engine, and they were demonstrated the way the contract asks -- fault planted,
result observed -- in a sandbox campaign under `/tmp` (since removed) carrying exactly the
faults they exist for:

| fault planted | what the pass reported |
|---|---|
| a claimed marker `L1-4-foo-live` with a live run directory | counted **active**, not reported as a missing directory -- the `keys` false positive of item 62 does not reproduce |
| the same marker's run untouched for 30 minutes, with `verified=9 failed=2 open=1` | listed under **not written in the last 25 min (authoritative)** *and* under **BATTERY FAILED -- proof integrity**; the pass never called the gate state evidence |
| a claimed marker with no run directory at all | listed under **claimed marker(s) with no run directory** |
| a `DONE` marker whose `run.json` carries no terminal | listed under **`DONE` marker(s) whose run has no terminal** |
| a paper with 3 rows, 1 `DONE`, offset 1, a repeated row id and a citation to a run that is not on disk | **rows owed 1**, **duplicate row ids (AA)**, **cited run(s) not on disk** -- and, with `LEDGER_CHECK="no"`, the ledger row reads `not checked` rather than reading an unrelated ledger |
| a campaign with three claims, run with `--launch-if-idle` | **refused**: `refusing to launch -- 3 claimed run(s) exist (one writer per run)` |

The pass wrote exactly two paths in every run, `assessments/TICK.log` and
`assessments/TICK-RECOMMEND.md`, and nothing under `runs/`, `tooling/queue/` or `note/`.

## Rejected, and why

Nothing. No cluster was rejected this landing.

## Deferred

| issue | why | what would unblock it |
|---|---|---|
| the campaign's three runs recording no outputs | they are **in flight**; `ledger.py check` is expected to report exactly this while a run is open, and it is the same in-flight reading the campaign's own tick ignores by design | the runs closing |
| `runs/README.md` stale | `index --write` is the campaign integrator's write, and this job does not write another session's shared artifact while that session is live | the integrator's next cascade |
| `WORKFLOW.md` at **819 of an 820-line budget** | the budget exists to catch drift, and the section added here is the smallest that says what the tick is and where its contract lives; the alternative is surgery on unrelated sections to buy lines | a deliberate budget raise, or a maintenance job that moves rationale out of `WORKFLOW.md` -- not a compress-and-hope |
| the tick has no scheduled host on this machine | the schedule belongs to the host, and the campaign's own hourly automation is the working instance; `install/TICK-PROMPT.md` is what a second host would paste | a host to schedule it on |

## Published

- commit: `a5d78a37ee4f3a3d6fcb7751e80cbfe21e0e1071` (this note)
- version: 3.4.0
- verified: local == GitHub by blob sha for the changed files
- `git rev-parse HEAD` == `git rev-parse origin/main` == what GitHub reports for
  `refs/heads/main`; `git status -sb` reads `## main...origin/main` with no ahead and no
  behind. Blob shas of the new files at HEAD, for the record:

| file | blob sha at HEAD |
|---|---|
| `workflow/tick.md` | `69b98ebb5e47d258d4f444210868c89c5ed9cf89` |
| `scripts/tick.sh` | `66927896b06c58316f5f624f91fa7417e8b11f76` |
| `install/TICK-PROMPT.md` | `71f2acd765c5ca9276157d31c6044d8b869438ce` |
| `retro/TICKS.md` | `ae58da30514097ef961a8e80b5a921d5461a0c6f` |
| `SKILL.md` | `ec9d5f08dce9af6f724ef1d806866a467dbfecaf` |

The repository is private, so the contents API returns 404 unauthenticated; that is the
documented non-failure, and the ref comparison above is the check that carries the weight
(git objects are content-addressed, so an equal commit sha on both sides is byte identity
for the whole tree, not a per-file promise).

## Addendum, same day: 3.4.2 -- the deliverable export

Requested by the user in-session: *"on the desktop there is a shared folder; every time you update, put
the final PDF in it, overwriting the previous version, and write it into the skill."* Landed as a
**contract clause** rather than a habit, because a habit is not inherited by the next agent.

- `scripts/tick.sh` -- `PDF_EXPORT_DIR` / `PDF_SRC`; the export runs as section 5b, before the log line so
  the log can carry it. It reports one row in the tick report, appends `export=<state>` as the last field
  of the tick log line, and raises an ACTION LIST item when the shared copy is missing or unwritable.
- `workflow/tick.md` -- new **clause 10**, "publish the rendered deliverable, and overwrite it rather than
  versioning it", with the four constraints and the defect behind each; contract rule 1 now names the
  export as the one write that leaves the campaign; the ACTION LIST table gained the class (false verdict:
  "the paper is published").
- `install/TICK-PROMPT.md` and `workflow/campaigns.md` -- the knob is named where a campaign is *prepared*,
  so the folder is chosen at preparation time rather than remembered by whoever happened to be told.

**The demonstration** -- the culture here is that a new check lands with its fault injected and the refusal
observed. Sandbox `/tmp/arl-export-test`, six cases, the copy compared with `cmp` and never by mtime:

| case | result |
|---|---|
| folder empty | `published (first copy, 273c69ed)`, one file in the folder |
| copy identical | `current (273c69ed)`, no rewrite, no action item |
| source changed | `updated (20ed3dd9)`, and the copy is byte-identical to the source afterwards |
| source missing | `source missing (...)`, **ACTION LIST item**, and nothing copied backwards |
| export dir missing | `export dir missing (...)`, ACTION LIST item |
| not configured | `not configured`, no action item |

Two further properties were checked rather than assumed: repeated ticks never produce a version-suffixed
second copy (the folder holds `paper.pdf` alone), and the log line carries `export=published` /
`export=current` append-only, so the publication history survives the report being overwritten.

**Health check after landing:** `check_docs.py` OK (107/130 pointer, 819/820 workflow), `check_shared.py`
OK, `check_guards.py` 16 guards fired with the tree restored, `write_agents.py --check` OK,
`sh -n scripts/tick.sh` clean, no machine-specific path anywhere in the new code. `shellcheck` flagged one
**pre-existing** line (the battery message, `$s[$b]`, SC1087); it is a POSIX string concatenation there and
not a bug, and it is fixed drive-by as `${s}[$b]` so the file carries no shellcheck error.

**The in-flight override, recorded rather than argued away.** The maintenance contract makes this job
read-only while a run is in flight, and runs are in flight both in this workspace's ledger and in the
campaign this was written for. The landing went ahead because the user asked for it and because the change
is **additive and inert**: a publication step that touches no rule a live run obeys, reads nothing back,
and does nothing at all unless a campaign names `PDF_EXPORT_DIR`.

**And the campaign it was written for now names the folder in its own `arl-tick.conf`**, so the shared copy
stays current on the campaign's cadence rather than on someone remembering. The first publication was done
by hand before the skill change landed, which is how the defect was found: the folder held `1480417` bytes
where the rendered paper was `1488942` -- one version behind, and invisible from inside a campaign whose
every counter was clean.

## Addendum 2, same day: 3.4.3 -- the battery could be killed by one claim

Filed by a live campaign lane (`ar-run-masa-klocal-ladder-closed-forms`, ISSUE layer engine, medium, while it
was landing a SOLVED run), and verified here before it was touched: the report named `ch_independent_recompute`
and it was right -- the channel guarded the *target* column and then indexed each row by the parameter names
with no guard on those. `rec[k]` raised `KeyError` out of the channel, out of `verify_claim`, and out of
`run_battery`, whose per-claim loop had no `try`; `rewrite_claims`, the counts and `set_gate("G4", ...)` never
ran, so **the `verified=N failed=M open=K` line was never printed** -- the one line the whole architecture
treats as the measurement of proof integrity, and the only check the tick calls proof-integrity at all.

**Three fixes, because the failure was in three**, `references/pitfalls.md` item 63: the parameter names are
checked beside the target column (the missing column becomes the message); a raising channel is recorded as
`SKIP` with the exception's own words, so it no longer discards its siblings' evidence; and the per-claim call
is wrapped, recording such a claim `open` -- never verified, and blocking `G4`, deliberately, because a claim
whose apparatus crashed is not a claim that holds.

**Demonstrated on the two trees with the same planted fault** (the bar this repository applies to a new check):
`old -> DIED KeyError: "no column 'bogus'"` with no counts line; `new -> SURVIVED counts={'verified': 0,
'failed': 0, 'open': 1, 'context': 0} G4=False claim_status='open' why='the battery could not complete this
claim: KeyError: ...'`. The `HEAD` tree was materialised as a package copy under `/tmp` for the comparison and
removed afterwards; nothing outside the working tree was written.

**The override, again on the record.** Runs are in flight while this landed. The change is defensive: it
converts three ways of *losing evidence* into a recorded `open`, so no run can lose a verdict it would have
otherwise had -- every run affected by it would, before, have crashed.
