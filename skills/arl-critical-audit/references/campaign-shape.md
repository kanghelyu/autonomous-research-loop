# Campaign shape — the orchestration numbers, and what actually stops a campaign

A single run answers a single question. A **campaign** is many runs against one target, and its
characteristic failure is not a wrong answer: it is an **orchestration shape that produces nothing
while looking busy**.

## The measurement (one project, one afternoon, same questions)

| shape | window | runs landed | host crashes |
|---|---|---|---|
| one lead + four delegates (fan-out) | 67 min | **0** | **6** |
| three independent agents, each a serial queue | 26 min | **6** (5 SOLVED / 1 PARTIAL, 26 claims) | **0** |
| five delegates, one serial queue each, five held concurrently | 464 min | **98** (ledger 76 → 174 runs) | 4 (SIGILL) |

**Choose the shape from the task's decomposability, not from the number of hands.**

| task shape | shape | why |
|---|---|---|
| breadth-first, sub-tasks independent, information exceeds one context window | orchestrator–worker fan-out | independent context windows are the entire purchase |
| serial dependency: a proof chain, the two halves of one inequality, "B needs A's formula first", or any two runs that would touch one file | **serial queue per agent, one writer per run, questions frozen in advance** | there is nothing to parallelise; fan-out multiplies coordination and adds no capacity |

## What a campaign writes down before it starts

1. **Frozen questions, one file per run**, sent to the ledger **verbatim** by a launcher that reads
   the file and never retypes it. The launcher holds the single-writer lock across `open` and `init`,
   and refuses to initialise a run directory that already exists. Template:
   `templates/frozen-question.txt`.
2. **An ownership table**: which agent owns which slug, for the whole campaign. A delegate may read
   another run's record but never write it.
3. **Shared resources, each with exactly one writer**; everyone else is read-only. The target
   document, the ledger index, the git repository and the archive belong to the integrator; each run
   directory to that run's writer; the cascade queue is append-only with a single consumer.
4. **A stop condition, in the brief, in these words**: *"run N questions or exhaust the budget,
   whichever comes first; when one run closes, launch the next; do not stop to report, and do not
   wait for me."* A route table without this sentence is read as a checklist — and both queues in the
   measurement above stopped a third of the way in for exactly this reason.
5. **A restart procedure.** Resume from disk; never relaunch over an existing run directory.
6. **A scheduled tick**: a read-only pass, roughly hourly, that reads liveness off the disk, computes
   an ACTION LIST, and writes exactly one block to its log. The reason it belongs to *preparation*
   rather than aftermath: **a crashed lane does not report itself**, so without a whole-campaign pass
   a dead lane and a compiling lane are indistinguishable until someone happens to read the queue.
   Two thresholds are needed, not one — a liveness check carrying a single threshold once reported
   three live runs as dead and called a twenty-minute compile a hang.
7. **The deliverable export**, if a reader outside this machine opens the paper: publish the rendered
   PDF to the shared folder, **overwriting the file of the same name**, compared **by `cmp` and never
   by mtime**. The clock is the second half of this rule: a shared folder's mtimes belong to whoever
   last synced it, so "newer than" is a coin toss there.

## What actually ends a campaign

**A drained queue, not a crash.** Measured twice in one window: the campaign stopped at 17:15 and
again at 22:59, and each time the fix was *writing the next wave*, not restarting anything.

So: **the bottleneck is the frozen-question inventory.** Freeze 30–50 questions before a wave; a
queue of frozen questions drains faster than a person writes them. Size a work package **in runs, not
in hours**.

## The drift failure the shape does not fix

A campaign can keep every gate green and still drift, because **every gate is local to a claim**. The
signature is a range extension presented as progress. The only defence is a role whose single job is
to ask, at the start of each round: *does this round advance the gate that is actually unmet?* — and
to answer `on-target` or `off-target`, with no "partially".

If the honest answer is that the sequence of rounds is closing residues of the campaign's own table,
the correct action is **to stop and aim at a named sentence of the target**, not to write wave 40.

## The publication shape — when the deliverable is a product set, not a claim set

Same host, same measurement, and it ends the same way: **a drained queue, not a crash.** But the queue is
now a **five-row work table** (merge the companion in; convert the letter's document class; raise Lean
coverage; write the one physical sentence; and nothing else), and the failure mode is no longer a dead
lane. It is a **full queue of the wrong work**.

| | claim-production shape | publication shape |
|---|---|---|
| the unit of progress | one verified claim | **one row of the table closed, and every product rebuilt** |
| what a round ends with | a longer document | **three re-printed numbers per product, unchanged or explained** |
| the acceptance test | `verified=N failed=M open=K` printed | `pages / errors / undefined` re-printed, and `STALE? = no` |
| the aim question | "does this round advance the unmet gate?" | **"does this round advance a row of the table?" — and a round that is not on the table is `off-target`** |
| the characteristic drift | a range extension reported as progress | **a new companion, a new volume, a new research line — each one locally excellent and none of them a paper** |
| what actually ends it | the frozen-question inventory drains | **the table's rows run out, or every remaining row is the author's** |

**The stop condition, in the shape's own words:** *"work the first unfinished row of the table; when a row
closes, rebuild every product and re-print its three numbers; do not start a row that is not on the table;
do not stop to report."* A route table without that sentence is read as a checklist.

**Measured consequence of getting the shape wrong:** a campaign with every gate green and 341
machine-checked rows ended with the deliverable the author asked for — *"能投的几篇和一篇 prl"* — still
not existing. The rows were all correct. They were also all cheap, and none of them was a paper.

## Host reality

On the measured host the binding constraint was memory, and lane deaths coincided with editor-host
crashes. The mitigation that worked was not a bigger machine: it was **state on disk after every step
and commands under 60 seconds**, so a successor lane can resume the run from the disk rather than
losing it. Resume, never relaunch.
