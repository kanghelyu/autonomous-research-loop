# The campaign tick: the scheduled pass that keeps a live campaign honest

A run retrospects itself (`workflow/retrospective.md`). A week of runs is read at once by
the scheduled maintenance job (`workflow/maintenance.md`). A **campaign** -- many runs
against one target, driven through two or more lanes -- has a third cadence, and it is
shorter than either: the hour. **The tick** is that pass. It is a supervision job, not a
run.

Everything below is a defect a campaign actually emitted, not a precaution. Each item
carries the false verdict the check exists to prevent, because that is what makes a check
worth its line.

## What a tick is, and what it is not

- It **is not a run**. It opens no question, freezes nothing, produces no claim, no verdict
  and no artifact of mathematics. If a tick has produced a claim, it has done the wrong job.
- It **is not the retrospective** either. A run's retrospective asks what the *workflow*
  cost and got wrong, after the run is closed, in the same session. A tick asks one
  question about the campaign as a whole, **is anything visibly inconsistent right now**,
  and it asks it in ten minutes, not in a session.
- It is the only thing in this architecture that looks at a campaign *as a whole* while it
  is still moving: the lanes each see their own queue, and the ledger sees the record.

## The contract

1. **Read-only by default, and that is not a limitation but the design.** The tick reports;
   a named single writer acts. The files it writes are its own report and its own log line.
   It never writes a run directory, the paper, the ledger registry, or a queue marker. The
   one write that leaves the campaign is the **deliverable export** (clause 10), and it is
   confined on purpose.
2. **Liveness is read off the disk, never asked.** For each claimed marker: does the run
   directory exist, was any file in it written inside the window, and does a process match
   the slug. A claimed run with no recent write and no process is dead. A sub-agent's own
   report is not evidence about the sub-agent.
3. **The ACTION LIST is the first authority**, ahead of anything a lane says. It is computed,
   not narrated; the classes are enumerated below.
4. **Never launch while a claim exists.** One writer per run is the single incident this
   shape has already paid for. A launch pass refuses when any claim is present, and the
   default mode does not launch at all.
5. **Time-box it, and prefer a recorded partial over a timed-out whole.** Roughly ten
   minutes and thirty tool calls. An unattended job that exceeds its own host timeout
   reports *nothing* -- the runs it was watching are then unobserved and the reason is
   invisible. If a cascade, a compile or an audit is bigger than the box, do the
   highest-value part, write precisely what remains into the tick log and the report, end.
6. **Never rebuild the bundle, `supplementary/` or `verification-repo` inside a tick.**
   Those are whole-tree regenerations; a crash inside one leaves a half-written tree that
   is worse than a stale one, and nothing a tick learns needs them.
7. **Resources are per-scope.** A memory headroom figure gates a wide `import Mathlib` pass
   and *only* that. A symbolic run declares no Lean block and holds no warm LSP, so no
   memory threshold applies to it. One global threshold idles work that is safe -- the
   rule is in `workflow/parallelism.md`.
8. **One writer per shared artifact.** If the paper, the cascade queue or the ledger index
   was written in the last few minutes, the tick does not write it: another session is the
   writer, and a second writer's cascade row is the duplicate that makes the invariant look
   broken when it is not.
9. **Escalate at most one message, and only when a case below is true.** Otherwise the
   report in `assessments/` and the tick log line *are* the report.
10. **Publish the rendered deliverable, and overwrite it rather than versioning it.** A
   campaign's paper is read somewhere other than the machine that builds it -- a shared
   folder, a synced directory, a colleague's desktop -- and that copy is **the only version
   the reader ever sees**. So the campaign names the folder (`PDF_EXPORT_DIR`, clause-shaped
   in `arl-tick.conf`; unset means no export and the tick says so rather than guessing) and
   the tick publishes the rendered PDF there, **overwriting the file of the same name in
   place**. Four constraints, each a defect this shape has already produced:

   - **By content, never by clock.** The comparison is `cmp`, not an mtime. A shared folder
     is where files arrive by hand and by syncing tools, so its clock is not the build
     machine's, and an mtime test is a coin toss there. Byte-identical means no rewrite.
   - **One name, overwritten -- never a version suffix, never a second copy, never a
     delete.** `paper-v3.pdf` beside `paper.pdf` is how a reader comes to hold a superseded
     result while believing it is the current one.
   - **The workspace copy stays the source of truth**, and the export is never read back.
     If the shared copy exists and the rendered source does not, that is a *finding*: the
     tick reports it and copies nothing backwards.
   - **A missing or unwritable export is an ACTION LIST item** even when every counter is
     clean -- which is precisely when it will be skipped, because everyone is looking at the
     campaign and nobody is looking at what the reader holds. A copy that merely had to be
     **updated** is cured by that write and is recorded rather than escalated.

   The export is a **publication, not a state change**: it feeds nothing back into the
   campaign, and a campaign whose export fails keeps working -- one whose *reader* is behind
   does not know it.

## The ACTION LIST, and the false verdict each class prevents

| class | what it means | the false verdict without it |
|---|---|---|
| **rows owed** | the paper's row count is short of `DONE + offset` | "everything landed is written up" -- while a landed run's result is in no deliverable |
| **marker not moved** | the run reached a terminal while its marker is still claimed | "the lane is still working" -- it finished and its bookkeeping step stalled |
| **terminal missing** | a `DONE` marker whose run directory has no terminal state | "it completed" -- for a run that stopped without a verdict |
| **dead lane** | claimed, no write past the stall window, no process | "it is compiling" -- the signature a crash leaves, since a lane does not resume itself |
| **no run directory** | a claim with nothing on disk | "the run is under way" -- for a claim that never became a run |
| **battery failed** | a battery line reading `failed > 0` | "the gate is closed, so the claim is verified" -- gate state is an assertion, the battery is the measurement, and the tick is the only place this is checked |
| **duplicate row id** | two rows sharing an id | "every landed run has exactly one row" |
| **citation with no directory** | a row citing a run that is not on disk | "this numeral is traceable" -- the citation resolves to nothing and no reader of the PDF can tell |
| **stale generated view** | a ledger table older than the registry | "this table is the ledger" |
| **inventory thin** | `OPEN` small while lanes are still claimed | "the lanes have work to do" -- the frozen-question count, not compute, is a campaign's usual binding constraint (`workflow/campaigns.md`) |
| **export missing or unwritable** | the shared copy of the deliverable is absent, or the tick could not write it | "the paper is published" -- while the only copy a reader off this machine can open is an older one, or there is none |

The **quiet window** is deliberately two numbers: `12` minutes is "watch", `25` is
"authoritative". A single threshold on write activity reports a compile that writes nothing
for twenty minutes as a hang, and it was measured doing exactly that
(`references/pitfalls.md` 62).

## The tick's own record, and how the tick improves itself

The tick improves the same way a run does, one layer at a time, and it is the same two
layers:

1. **Per tick.** Every tick appends one block to `retro/TICKS.md` -- the shape is
   `workflow/templates/TICK.md`: the counters, what the tick did, what it saw that the
   counters do not carry, and **one standing correction it applied**. A tick that reads the
   previous blocks and repeats a mistake one of them recorded has not done the job. The log
   is append-only; a tick never rewrites an earlier block.
2. **Per week.** The maintenance job reads the week's tick blocks as material
   (`workflow/maintenance.md`, Step 2), clusters them by cause, and promotes what recurs.

**The bar**, which is the maintenance job's bar applied to the tick layer:

| the change | the bar |
|---|---|
| a change to this file, or to the host prompt | **two tick blocks** naming the same defect with the false verdict it produced, or one block plus a replayed historical case |
| a new check inside `scripts/tick.sh` | the same, plus the injected fault demonstrated: the fault planted, the refusal observed, the tree restored |
| a change to what the tick counts as *healthy* (a threshold, the liveness window, the offset) | the user decides. Present it; do not land it |
| a one-off campaign-specific knob | not a change at all -- it goes in that campaign's `arl-tick.conf`, never in the script |

A new defect goes to `references/pitfalls.md` with the false verdict the old behaviour
would have produced, and the count in `README.md` is extended in the same commit.

**The failure mode to avoid** is the one the maintenance contract names for itself: a tick
that always finds something. "The counters are clean, no lane is dead, and nothing in this
pass needed a change" is a valid tick and is recorded as one, in the same place and the
same format. A scheduled job whose value is measured by how much it says is a job that
invents findings.

## Setting it up

The schedule belongs to the host, not to this repository. Two artifacts:

- `scripts/tick.sh` -- the read-only pass and its ACTION LIST. Campaign-relative, no
  machine-specific path, and it takes the campaign directory as an argument:
  `sh scripts/tick.sh "$CAMPAIGN"`. Optional knobs (`RUN_PREFIX`, `RUN_ROOT`,
  `QUEUE_DIR`, `NOTE`, `OFFSET`, `PDF_EXPORT_DIR` and `PDF_SRC` for the deliverable export,
  the two liveness windows) come from
  `$CAMPAIGN/arl-tick.conf`. **An `OFFSET` is how the invariant becomes a check**: rows
  must equal `DONE + OFFSET`, and a campaign that does not declare one gets the two
  counters reported and no verdict, which is honest.
- `install/TICK-PROMPT.md` -- the sentence to paste into the scheduled host. It names this
  file and the tick log rather than restating either.

The tick is *not* the launcher. Launching is a lane's job; a tick may carry a
`--launch-if-idle` flag for a campaign that has no lane left, and that flag refuses the
moment any claim exists.
