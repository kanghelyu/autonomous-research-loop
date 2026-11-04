# Campaigns: dependency-ready work, owned queues and recoverable state

A single run answers a single question. A **campaign** is many runs against one target,
and the characteristic failure of a campaign is not a wrong answer — it is an
**orchestration shape that produces nothing while looking busy**. This file records the
shape that worked, the shape that did not, and the numbers behind both. It changes nothing
about how a run is verified; it is about how runs are *driven*.

## 1. Choose the shape from the task's decomposability, not from the number of hands

| task shape | shape to use | why |
|---|---|---|
| breadth-first, sub-tasks independent, the information exceeds one context window | **orchestrator-worker fan-out** (one lead, N delegates in parallel) | independent context windows are the entire purchase |
| dependency DAG: B consumes A, with independent siblings or routes | **parallel ready frontier, one writer per run, frozen interfaces** | only dependency edges wait; accepted interfaces release successors immediately |
| the same mutable file or run state | **one owner or explicit write lease** | workers may still produce disjoint artifacts in parallel |

Use [parallelism](parallelism.md) for the current joint agent/Lean/Python/GPU policy.
Use [GPU workload selection](../references/gpu-compute.md) for measured offload, batch
memory and leases; CPU verification should consume GPU candidates at a sustainable rate.
The older measurements below describe one IDE/host, not a portable concurrency cap.
They justify ownership and recovery, not serializing an entire mathematical programme.

## 2. The measurement (one project, one afternoon, same questions)

| shape | window | runs landed | host crashes |
|---|---|---|---|
| one lead + four delegates (fan-out) | 12:28 – 13:35 (67 min) | **0** | **6** |
| three independent agents, each a serial queue | 13:48 – 14:14 (26 min) | **6** (5 SOLVED / 1 PARTIAL, 26 claims) | **0** |
| **five** delegates, one serial queue each, five held concurrently | 15:46 – 23:30 (464 min) | **98** (window total; ledger 76 → 174 runs) | **4** SIGILL |

Per-run wall clock in the second window: **3–16 minutes** (median ≈ 9). The questions were
already frozen, so no worker spent time deciding what to ask; the verification is exact
arithmetic plus the Lean kernel against a warm Mathlib, and that is where the minutes go.

Two consequences that are easy to get wrong:

* **Size a work package in runs, not in hours.** `--budget-min` is a ceiling, not an
  estimate: `240` minutes does not mean the run will take four hours. Measured here, a
  frozen verification question costs 3–16 minutes. Budgeting "ten hours per agent"
  produced three runs of work.
* **The old campaign's bottleneck was its frozen-question inventory.** It prepared
  30–50 questions; this is historical, not a launch threshold. Prepare useful ready
  implications and conditional branches at the current frontier's granularity, then
  refill as results arrive. Do not invent helper questions to meet a quantity target.

The 8-hour window is the same shape at campaign scale: eight freeze waves (82 questions written
during the window, on top of 24 frozen beforehand), 98 runs landed, a median close of minutes per
run, and **a drained queue — not a crash — was what actually ended it**, twice: once at 17:15 and
once at 22:59, each time fixed by writing the next wave rather than by restarting anything.

## 3. What a campaign writes down before it starts

1. **Frozen questions, one file per run**, sent to the ledger *verbatim* by a launcher that
   reads the file and never retypes it (`tooling/freeze/<slug>.txt` +
   `tooling/launch-run.sh <slug>` is the reference implementation). The launcher holds the
   single-writer lock across `ledger.py open` and `ar init`, and refuses to initialise a run
   directory that already exists.
2. **An ownership table**: which agent advances each slug's authoritative run state.
   A run has one state owner. Artifact/probe workers may write explicitly assigned,
   disjoint paths inside it; they never mutate another owner's claims, phase or ledger.
3. **Shared resources, each with exactly one writer** — everyone else is read-only:

| resource | single writer |
|---|---|
| the paper/note source, the ledger index (`ledger.py index --write`), the git repository, the archive | the integrator agent |
| each run's authoritative phase/claims/record state | that run's owner, inside `tooling/run-lock.sh <slug>`; artifact/probe workers own disjoint declared paths |
| the cascade queue | locked appends or per-producer receipts; only the integrator consumes and marks |
| any *other* shared document (a next-window draft file, a report, a handoff) | **one** writer — collect the blocks, write once |

4. **A worker-package bound and a campaign continuation rule.** A bounded worker route
   returns its evidence or first gap and releases resources; the coordinator refills the
   useful ready frontier. A route's N questions/time budget is not a campaign stop condition.
   The campaign ends only at the current user's scope-defined stop or acceptance gate;
   authorized full-plan execution follows `references/autonomous-execution.md`.
5. **A restart procedure** (§4).
6. **Document language.** The user's current requirement is English for all documents:
   briefs, plans, handoffs, records, reports and memory. Preserve identifiers and quotation
   provenance; historical raw sources remain evidence rather than rewritten translations.
7. **Supervision within authorized scope.** A scheduler, detached watchdog, restart or
   automatic export requires authorization covering that action; campaign execution alone
   does not create it. The following tick arrangement is a historical option, not a
   prerequisite. An unattended campaign with authorized scheduling is supervised by a
   **tick**: a read-only pass, roughly hourly, that reads liveness off the disk, computes an
   ACTION LIST, and writes exactly one block to `retro/TICKS.md`
   (`workflow/tick.md`). The reason it is part of the campaign's *preparation* rather than
   its aftermath is the failure it prevents: a crashed lane does not report itself, so
   without a pass that looks at the campaign as a whole, a dead lane and a compiling lane
   are indistinguishable until someone happens to read the queue. Name the campaign's knobs
   in `arl-tick.conf` -- including **`PDF_EXPORT_DIR`, the folder where a reader outside this
   machine opens the paper** if export to that destination is independently authorized. Only
   then does the integrator refresh the approved same-name copy, because a folder holding `paper-v3.pdf`
   beside `paper.pdf` is how a reader comes to cite a superseded result while believing it is
   current. Give the schedule an end -- a campaign that is over should stop ticking, and its
   last act should be to leave the shared copy current.

**A shared document is a write, and a write needs an owner — even when it looks too small to need one.**
Learned at cost: in the last twenty minutes of the 8-hour window, three lanes appended their next-window
draft questions to the *same* file with no lock, and the later writers silently truncated the earlier
ones. One lane's three drafts were destroyed outright (its slugs never reached any other file); another's
three slugs survived only because that lane had mentioned them in a different artefact. The campaign's
**science** lost nothing — every run had already landed, been recorded and been cascaded — but a fifth of
the next window's question inventory was gone. The rule that already covered run directories (one writer
per resource, inside a lock) simply had not been applied to a file that felt like a note. Appending is
not exempt: either name one writer for the document, or give each producer its own file and let the
orchestrator concatenate.

## 4. Historical host instability and containment measurements

The following dated observations and recipes concern the old IDE host. They are inactive as
portable scheduling instructions: use `parallelism.md` for current rolling admission, supported
job sessions and warm LSP; use `references/autonomous-execution.md` for continuation. Current
authorization and explicit ownership are required for any recovery, restart or schedule.

On the IDE host measured here the extension **host process crashes natively**:
`Crash-Log/crash-report-main-*.json` records `childProcess.name=extensionHost-N`,
`exitCode=132` (SIGILL), every 5–16 minutes under fan-out. A crash **destroys the
in-flight turn** — the tool result is lost (`Tool execution failed / No result found`), and
a delegated agent goes quiet without finishing: its session survives, it does not resume
itself. Hence these rules:

* **Keep the orchestrator's own commands short (≤60 s).** A crash inside a long command
  destroys that whole command; the same crash inside a 5-second command costs one step.
* **Never put the critical path behind a long-lived connection** (an MCP session, a
  `tail -f`, a blocking wait). The critical path is: write a file, run a bounded command,
  read the file back.
* **One file lands every ≤20 minutes** per agent, so a crash costs at most one step.
* **State lives on disk, not in messages.** After a restart, position is reconstructed from
  `ar status --run $RUN`, `ls $RUN/review`, the tail of `progress.log`, and the campaign's
  launch table. An orchestrator that knows its state only from delegates' messages has no
  state after a crash.
* **Prefer a fresh agent with a handoff over a long-lived agent.** A delegate restarted
  twice is cheaper to replace than to rehydrate: give it the paths, the current phase, what
  is done, what is next, and the lock command.

**The 8-hour window (2026-09-24): four crashes, zero runs lost.** What the window adds to this
section is a correction and a procedure. The correction first, because this file's own earlier
reading was too confident: `tooling/crash-ledger.py` records the live utility-process count beside
every crash, and the full ledger puts `exitCode=132` events at counts **2, 13, 14, 16, 17, 19, 22 and
25 — including at 2**. Inside the window the four crashes (15:51, 16:07, 19:13, 20:04 local) sat at
25, 13, 16 and 19, and the last of them was followed by **3.5 crash-free hours with two lanes running
flat out**. So the crash is **bursty and not predicted by concurrency or by process count**; the
earlier "correlates with the number of live utility processes" statement in this file's history does
not survive the data. Do not buy throughput with a causal theory of the crash.

The old host used the following containment layers. Detached and scheduled actions need
current authorization; do not launch them merely by reading these examples:

1. **A detached heartbeat.** `setsid nohup sh tooling/watchdog.sh &` — not in the extension host's
   process tree, so it keeps running when the host dies: one line every 300 s to `WATCHDOG.log`, a
   state file, and an alert to `ALERTS.md` beyond any of three thresholds (`claimed>0 & 25 min no
   writes`, `MemAvailable` low, queue drained). It launches nothing and writes no run directory.
2. **A scheduled tick** (`tooling/tick.sh`, read-only by default) driven by the IDE's automation at
   `FREQ=HOURLY;INTERVAL=1` with a `validUntil` that expires with the window. It recomputes its
   recommendation from disk and re-spawns only when the claimed markers say nothing is in flight.
   **Exactly one working directory per schedule entry** — a second entry means the trigger fires twice
   per hour and you get an extra writer, which is what happened in the ninth wave.
3. **A stateless orchestrator.** Every command ≤60 s; position reconstructed from `tooling/tick.sh`,
   `tooling/queue/{OPEN,CLAIMED,DONE}`, and `run-lock.sh --list`. A crash then costs one poll. The
   window's *one* stoppage had a single cause, and it was here: the orchestrator drove the schedule
   with `sleep 880` inside one tool call, so the whole 8-hour schedule sat inside one crash-exposed
   turn. The engine was fine; five runs were advancing at that moment.

Two more rules the window earned:

* **Reconcile `OPEN` against `DONE` before every spawn wave.** A slug that has landed but still sits
  in `OPEN/` will be claimed by a lane, refused by the launcher (the run directory exists) and then
  stall the lane. Three such stale markers had to be cleared by hand before the final wave.
* **Pre-declare the degradation rule.** If the same lane dies twice inside 30 minutes, do not spawn
  it a third time: move its claimed markers back to `OPEN/` and let the surviving lanes steal them.
  Fewer, longer lanes beat a crash loop.

## 5. The delegation contract, campaign additions

`references/dispatch.md` is the delegation contract in full. A campaign adds four clauses to
every delegate prompt:

1. **The run is already launched.** `ar init` has run; do not re-init, do not re-open the
   question, and never retype it — read it out of the record.
2. **Refill after each bounded assignment.** Phase completion alone is not campaign closeout;
   unit-run close records that unit only. Whole-plan execution follows `autonomous-execution.md`.
3. **Hold the single-writer lock for authoritative run-state writes**
   (`tooling/run-lock.sh <slug>`); if held, choose disjoint ready work, never preempt.
   Artifact/probe workers use their declared exclusive paths; verification reads completed
   immutable inputs. Shared appends need locks or per-worker receipts.
4. **Context discipline**: locate relevant sections with targeted search, then read the evidence
   actually consumed. Bound routine output; complete source reading is appropriate where needed
   for faithful audit. Preserve full owned logs on disk rather than flood worker context.

Two further rules, both paid for:

* **A delegate must be spawned with a tool set that can do the work.** A read-only agent
  type (no shell, no file write) fails at its first action and reports nothing; four
  delegates lost 30 minutes this way. Verify shell and write access first, and verify
  progress by reading the run directory — not by waiting for a message.
* **A delegate's report is a claim about the work, not evidence of it.** The integrator
  reads the run directory, the claims, the artifacts and the ledger; where the prose and the
  record disagree, the record wins and the disagreement is an issue.

## 6. Handoff back, and cascade

Delegates write `$RUN/REPORT-to-orchestrator.md` and send the integrator a **lightweight
reference** (run id, terminal state, N/N claims, paths) rather than prose — the same rule
the multi-agent literature arrives at from the token side: the sub-agent's output goes to
the filesystem, and only a reference travels. The integrator then performs the cascade, by
the list in `WORKFLOW.md` and `workflow/ledgers.md`, on the record rather than on the
message.

## 7. Evaluation

Judge a campaign at its **end state**, not by its step log: which questions reached a
terminal state, with how many claims at which scope, and which of them moved the target.
A campaign that lands twenty verification runs without moving the target's hypothesis has
produced twenty records and one honest paragraph — and the paragraph is the deliverable.
Score the paragraph, not the queue.

## 8. What this file is not

It is not a licence to weaken a question so that a run can close. Frozen questions are
frozen for the reasons in `references/protocol.md`; shrinking a claim is legal and recorded,
but it is recorded as a shrink, with the issue that names what was not answered. And a
campaign does not make a theorem unconditional: the target's hypothesis disappears only
when the runs that discharge it have closed, not when the campaign around them has.

## 9. Two clauses of the battery a lane reads wrong (landed from `run-example`)

**The falsification channel cannot make a claim verified.** `counterexample_search` is
deliberately outside the set of channels that satisfy the battery's independent requirement: it
is read only to force `failed`. So a claim whose whole evidence is a search stays `open` however
many points the search checked and however many teeth fired — the search is what would refute it,
and one of the listed independent channels (or a `lean` block) is what must establish it. A lane
that finds itself there has a **missing channel**, not a false claim, and the repair is to give
the claim a channel the battery counts. Measured: this run's first battery was
`verified=2 failed=1 open=2`, and the two `open` claims had every structural channel `PASS` and a
search with three firing teeth each.

**A claim whose evidence is a *pair of routes* states the resolution at which they are compared.**
When a claim is that two computations agree, the agreement is only as strong as the coarsest grid
in either route, and the lane chooses both grids. Name the resolution in the claim, and make it
finer than any displacement the lane's own grids can produce — otherwise the reported agreement
measures the grid, not the mathematics. Measured: this run's two routes first disagreed by `2e-7`
at `p = 4` because the definition route's interior grid contained the corner at which the two
coincide, and the coarse argmax landed on the corner; the grid was corrected and the routes then
agreed to below `1e-45`.


## 10. What makes a wave worth running: substance, not residue

A campaign's own success measure is a trap. `SOLVED` counts verified claims, and a verified claim is
cheap when the question is small -- so a queue left to itself fills with questions that are cheap
*because* they are small, and every one of them is individually honest. The drift is invisible at the
level of any single run, which is why the counter-pressure has to live here rather than in a channel.

**The measurement that produced this section.** One campaign reached 377 run directories, 1447
registered claims and 341 machine-checked rows in its deliverable. At the end of that: the headline
theorem was still conditional on a single unproved hypothesis, and the class in its central negative
claim had never been defined. The rows were not wrong. The *question* had drifted into the space where
rows are cheap.

Two rules.

1. **Aim at a sentence of the target.** A question is worth freezing only if its answer, if true, would
   make a reader stop believing or stop computing something, and the freeze file names *which* sentence
   of which artefact it moves. "It closes a residue of an earlier table" is a reason to **stop**, not a
   reason to freeze -- closing residues is what an instrument does, not what a question does.
2. **The four substance sentences go in the freeze, not in the paper.** Non-triviality, depth,
   completeness and consequence (`WORKFLOW.md`, *The substance test*) are written at `SCOPE`. Written
   then they constrain the work; written at `PAPER` they only describe it, and a description produced
   after the fact always fits.

The pressure to watch is **the queue's own momentum**: a fast, well-instrumented lane produces markers
faster than it produces results, so an empty `CLAIMED/` feels like failure and a full table feels like
progress. Neither is evidence. The only thing that distinguishes a substance-bearing wave from a
residue-closing one at launch time is the `Moves:` line, which is why the freeze template requires it
and why a wave that cannot fill it should not be launched.

The queue-level counterpart of that drift is owned by
[generalization](../references/generalization.md): a wave that adds another instance to a family while
no family-level implication moved is the same defect the `Moves:` line refuses. Escalating the family,
or transferring a published technique into a stalled route, is a legitimate answer to "what makes this
wave worth running"; another instance is not.
