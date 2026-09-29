# The working window: the pass that carries the campaign's work

`workflow/tick.md` is the **read-only supervision** pass. It reports, it opens no question, and its clause 5
boxes it at ten minutes and thirty tool calls — correctly, because that is what observation costs.

This file is the other pass: the one that **writes the campaign forward**. In ordinary speech both are
called "a tick". They are opposite contracts, and applying the supervision box to a working window is
exactly how a campaign comes to do four minutes of work an hour and call it a session. The campaign this
was measured on ran **33 windows in three hours** (median gap between window commits: about four minutes)
while its products — the paper, the note — went **38 hours** without a commit.

## What a working window is

- It **takes a step**, from the campaign's own plan of record and from nowhere else. The plan carries the
  dependency order and the completion standards; a **handoff file is a residue table** — what a given
  carrier does not carry, which instrument has lied. A defect list is not a plan, and a window that works
  the head of a residue table every firing is off the plan however green its numbers are.
- Its **unit of accounting is the plan's step** and its **unit of time is the hour**. Those are two
  different things. The second is the one that was missing.
- A **carrier-engineering queue is not a step.** Where the plan says of it *"它是每一步的收尾动作，不是独立项目"*,
  it attaches to the step it closes; it does not become a window of its own.

## The contract

1. **One hour of real work, measured, minimum.** The author's ruling of 2026-09-29, verbatim:
   *"我是想一次1小时以上"*, with the qualification *"注意不是单纯凑时长，是真的高效干了1h以上"*. The window's
   own tool measures it — the beacon carries `started`, and the campaign's liveness instrument prints
   `ELAPSED n / 60 min` and exits non-zero while the hour is unspent. So "I worked an hour" is a **printed
   number**, not a claim, and the honest way to raise it is to do more work, never to wait longer.
2. **ONE REPLY IS ONE WINDOW, AND THE REPLY IS WRITTEN ONLY WHEN THE HOUR IS SPENT.** The author's second
   ruling, same day, verbatim: *"我说的一小时不是一个session总的一小时，是每次回复一小时"* — the hour is
   **per reply**, not per session. So each message he sends buys one hour of work: the window opens when the
   turn begins (`beat --open`), the steps chain inside the turn — step, receipt, next step, receipt — and
   the closing reply is produced only when `night15h.py window` prints `RELEASED`, or a genuine blocker is
   named. **Ending the turn after one item is the failure**: the author then types `continue` for the second
   item, and eight items become eight prompts and eight three-minute replies. Measured 2026-09-29: a
   window's receipts sat ~4 minutes apart across 56 minutes of wall clock, and the author was typing
   `continue` between every one of them — so **wall clock cannot be read as "the session worked for an
   hour"**. What he experiences is the return of the reply, and the instrument now counts it
   (`early_yields`, printed by `status` and by `window`).

   **The three beats, and the `step` field says it — not the prose of the note.** `beat --open --step ALIVE`
   opens the window and stamps the clock; `beat --step ALIVE --note "ITEM DONE: …"` is a **receipt** (one
   item done, *and this turn is continuing*); `beat --step YIELD` means **this turn is ending**, and is
   allowed only once the hour is spent or a blocker is named. The clock is carried by every beat and moved
   only by `--open`, so no beat pattern can reset it. Two defects lived in the old rule, and both were the
   same mistake: the re-stamp test was the SUBSTRING `"YIELD" in note` — so a note that merely narrated the
   previous beacon (*"window 67 OPEN … prior beacon was YIELD (window 66 closed …)"*) silently reset a clock
   that was still running, ten minutes of work made unmeasurable; and `step == "YIELD"` re-stamped it too,
   so a YIELD written as an **item receipt** zeroed the clock — measured 16:25–16:56: six consecutive
   windows at 0.0 / 2.4 / 2.5 / 4.3 / 4.5 / 5.1 minutes. A YIELD before the hour is now **counted as an
   early hand-back**, never honoured as a new window.
3. **When the step closes early, take the next one.** The hour is the unit, not the step. A window that
   closes a step in twenty minutes and yields has spent a third of its budget; it takes the next open step
   from the plan's own next-step section and keeps going.
4. **A recorded partial beats a padded hour.** If the step is larger than the window, carry the
   highest-value part, write **exactly what remains** into the plan's record, and end. Same reasoning as the
   tick's clause 5: an unattended job that overruns its host timeout reports nothing at all.
5. **`YIELD` is a receipt, not an exit.** It may be written when the hour is spent, when the plan's
   next-step table is empty, or on a genuine blocker — and in the last two cases the note names which.
   Yielding at the first clean commit is the defect this file exists to prevent. A genuine blocker is
   written as a **named state**: `beat --step BLOCKED --note "<the blocker>"`, which is the one early exit
   that is not counted as a hand-back and that the window predicate lets through.

   **And a stop hook enforces it from outside the model.** `~/.codebuddy/hooks/arl-hour-gate.py` runs on
   the `Stop` event and returns `continue:false` while the window this session owns is fresh and the hour
   is unspent — so the reply does not go out. A contract, a warning and a counter all live inside the
   thing that decides to answer; the hook does not. Its scope is narrow on purpose: it gates only the
   session that owns the beacon (`session` field), and an allowed stop consumes the window so one window
   cannot cover two replies.
6. **What counts as the hour's work, and what does not.** Counts: a step carried into the plan's record; a
   carrier or a product rebuilt with its numbers re-printed; an instrument re-run and its failures read; a
   defect found, named and repaired; a criterion shown to still fire. Does **not** count: re-reading a state
   file; re-summarising what a handoff already says; re-deriving a number the tree already prints; writing a
   record whose only content is that the window ran. The plan's own guard stands: *"不为\"看起来完整\"去补
   不承重的引理"*.
7. **The window changes no state it does not own.** Not the beacon's other fields, not a frozen artefact,
   not another writer's file. One writer per artefact, as in the tick.

## The two commands that make this checkable

```sh
python3 <campaign>/tooling/night15h.py window    # ELAPSED n / 60 min, exit 1 while unspent
python3 <campaign>/tooling/night15h.py next      # the first OPEN step of the plan of record
```

A campaign whose `next` prints `ALL STEPS DONE` while its plan still has open sections has a **stale
pointer**, not a finished plan. That mis-reading is how a window comes to work a residue table instead.

## Why this file did not exist before, and why that was the whole bug

The engine shipped one host prompt (`install/TICK-PROMPT.md`), one contract (`workflow/tick.md`), and one
cadence (hourly). Nothing described the pass that does the work, so the working session inherited the
supervision pass's ten-minute box, and the campaign's own tool kept counting against a window that had
closed three days earlier. The fix is not a bigger number in the tick: it is that the **working** pass now
has its own contract, its own host prompt (`install/WINDOW-PROMPT.md`), and a printed measurement.
