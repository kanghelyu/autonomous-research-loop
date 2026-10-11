# Optional campaign supervision tick

Use this optional procedure only when the current user scope authorizes supervision.
The host owns any separately authorized schedule; this file creates none. Its observations
do not govern campaign admission or closeout: those authorities are `parallelism.md` and
`references/autonomous-execution.md`. Historical hourly cadence and quiet windows below
are old campaign configurations, not universal requirements. A tick is not research.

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
- It aggregates campaign diagnostics. The active coordinator also maintains the whole ready
  frontier and owned resource table; a tick is not a prerequisite for that work.

## The contract

1. **Read-only by default, and that is not a limitation but the design.** The tick reports;
   a named single writer acts. The files it writes are its own report and its own log line.
   It never writes a run directory, the paper, the ledger registry, or a queue marker. The
   optional deliverable export (clause 10) needs current destination/publication authorization.
   Otherwise it reports only; do not treat a configured path as permission.
2. **Measure actual ownership and activity.** Use host session state, recorded PID/start
   identities, owned job groups and substantive evidence changes. A slug match, idle GUI,
   generic ALIVE token or no recent write alone proves neither activity nor death. Recheck
   ambiguous inactivity twice at least 90 seconds apart, using waits of at most 60 seconds.
   Do not fabricate activity markers or kill an owner from an unbound probe.
3. **The ACTION LIST is diagnostic evidence.** Interpret its exact scope with ownership,
   host state and source records; it is not a scientific or liveness oracle.
4. **Supervision does not launch by default.** The legacy idle-takeover flag conservatively
   refuses when any claimed marker exists; that applies only to that helper. The active
   coordinator admits disjoint READY nodes continuously under `parallelism.md`, without
   waiting for the whole campaign to be idle. Never preempt an existing writer.
5. **Time-box it, and prefer a recorded partial over a timed-out whole.** Roughly ten
   minutes and thirty tool calls. An unattended job that exceeds its own host timeout
   reports *nothing* -- the runs it was watching are then unobserved and the reason is
   invisible. If a cascade, a compile or an audit is bigger than the box, do the
   highest-value part, write precisely what remains into the tick log and the report, end.
6. **Never rebuild the bundle, `supplementary/` or `verification-repo` inside a tick.**
   Those are whole-tree regenerations; a crash inside one leaves a half-written tree that
   is worse than a stale one, and nothing a tick learns needs them.
7. **Every local process joins the shared budget.** Lean, symbolic Python, native numerical
   threads and builds all reserve their actual estimated/measured demand. A memory-heavy
   job may wait while fitting lighter work proceeds; use `workflow/parallelism.md`.
8. **One writer per shared artifact.** Inspect actual leases and owner identity; recent
   mtime alone is not ownership. A read-only tick does not modify paper, cascade or index.
   Any separately authorized writer holds the explicit lease before changing a shared artifact.
9. **Escalate at most one message, and only when a case below is true.** Otherwise the
   report in `assessments/` and the tick log line *are* the report.
10. **Export only to a currently authorized destination.** If export is not authorized,
   record NOT AUTHORIZED and copy nothing. For an approved same-name mirror, preserve
   these historical consistency rules; export is not a research completion gate. A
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
| **suspected inactive lane** | ambiguous claimed state requiring owned-job/session remeasurement | "it is compiling" -- the signature a crash leaves, since a lane does not resume itself |
| **no run directory** | a claim with nothing on disk | "the run is under way" -- for a claim that never became a run |
| **battery failed** | a battery line reading `failed > 0` | "the gate is closed, so the claim is verified" -- inspect the actual measured battery and consumed source bindings |
| **duplicate row id** | two rows sharing an id | "every landed run has exactly one row" |
| **citation with no directory** | a row citing a run that is not on disk | "this numeral is traceable" -- the citation resolves to nothing and no reader of the PDF can tell |
| **stale generated view** | a ledger table older than the registry | "this table is the ledger" |
| **ready frontier thin** | few meaningful READY nodes within current leases/resources | "the lanes have work" -- inspect missing prerequisites and alternative routes, not an arbitrary frozen-question count |
| **export missing or unwritable** | an authorized mirror is absent/unwritable | "the approved mirror is current" -- while its source differs or no approved copy exists |

The old campaign used two **quiet windows**: `12` minutes for "watch", `25` for escalation.
Neither is authoritative evidence that a current session is dead. A single threshold on write activity reports a compile that writes nothing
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

The tick is not the rolling scheduler. The legacy `--launch-if-idle` takeover helper needs
explicit takeover authorization, released ownership and actual inactivity evidence; its global
claimed-marker refusal must not be imported into the active READY-node coordinator.
