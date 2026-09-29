# The working window: the prompt

The schedule belongs to the host, not to this repository. This file is what to paste into whatever runs a
**working** window — as opposed to `install/TICK-PROMPT.md`, which drives the **read-only supervision**
pass and is boxed at ten minutes. The contract is `workflow/window.md`; read it, do not re-derive it here.

## The prompt

> Run a working window for the campaign in `<CAMPAIGN_DIR>`.
>
> Workspace: `$ARL_WORKSPACE` (default `$HOME/ARL`). Read `$ARL_WORKSPACE/workflow/window.md` and follow it
> exactly — it is the contract.
>
> The step comes from the campaign's **plan of record**: run
> `python3 <CAMPAIGN_DIR>/tooling/night15h.py next` and take the step it prints, or read the plan's own
> next-step section yourself. The handoff files and any residue table are **not** the plan. Do not work
> their head just because it is there; if a residue has to be closed, it is closed **as part of** the step
> it belongs to, and you say which step that is.
>
> Then work that step for **at least one hour of real work** — the author's words: *"注意不是单纯凑时长，
> 是真的高效干了1h以上"*. `python3 <CAMPAIGN_DIR>/tooling/night15h.py window` prints the elapsed time and is
> the measurement; it exits non-zero while the hour is unspent. Beat every 20 minutes.
>
> **THIS REPLY OWES ONE HOUR OF WORK, AND THE REPLY COMES AFTER IT.** The author's words:
> *"我说的一小时不是一个session总的一小时，是每次回复一小时"*. Chain the steps inside this reply: step,
> `beat --step ALIVE` receipt, next step, receipt — until `window` prints `RELEASED`. He must not have to
> type `continue` to get your second item; a reply that returns after one item is the defect this prompt
> exists to prevent, and it is counted (`EARLY-YIELDS` in `status`). `beat --step YIELD` means **this reply
> is ending**, and is allowed only when the hour is spent or a blocker is named in the note.
>
> If the step closes before the hour is spent, take the next open step from the plan and keep going. If the
> step is bigger than the hour, carry the highest-value part and write exactly what remains into the plan's
> record.
>
> A `Stop` hook (`~/.codebuddy/hooks/arl-hour-gate.py`) **refuses the stop** while this session's window is
> fresh and the hour is unspent, so ending early does not work; if you are genuinely blocked, put it on the
> beacon — `beat --step BLOCKED --note "<the blocker>"` — which is the one early exit that is allowed through.
>
> End with `beat --step YIELD --note "<what was carried; what was named and not done; the next open step>"`,
> and put a carried step into the plan's record in the same window.
>
> Two things this window must not do: write a record whose only content is that the window ran, and
> re-derive a number the tree already prints.

## Why the prompt is this short

The same reason `install/TICK-PROMPT.md` is short: the prompt names a file, and the file is the contract. A
prompt that restated the checks would be a second copy of the workflow — the drift this architecture exists
to remove — and it would go stale silently the first time the contract changed. The weekly prompt made that
mistake once and its restatement had drifted within a day, while the file it restated had not.

Two knobs stay in the campaign, never here: which file is the plan of record, and which tool measures the
window. Both are named by the campaign's `records/WORKING-CHARTER.md`, so a campaign that renames its plan
does not have to rewrite a prompt that lives on another machine.

## Scheduling it

A working window is **not** an hourly cron entry, and it must not be scheduled beside the tick with the same
cadence semantics:

- Schedule it **at most once per hour**, and only when the campaign's beacon says the previous window has
  ended (`step YIELD`, or a stale timestamp). Two working windows over one campaign is two writers.
- The tick may keep running hourly on top of it: the tick is read-only, it will see a live beacon and stand
  down, and that is the cheap path working as designed.
- Give the schedule an end. A campaign that is over should stop launching windows, or the window becomes a
  job that reports on a corpse.
