# Tick: {{date}} {{time}}

One block per tick, appended to `retro/TICKS.md`. Newest last. The shape is fixed so the
maintenance job can cluster blocks across a week without reading prose; the fourth line is
the one that makes the log worth keeping.

```markdown
## {{date}} {{time}} -- tick N for <campaign>

- counters: claimed <n> (<active> written in the last 12 min) / OPEN <n> / DONE <n> /
  rows <n> (offset <n>, delta <n>) / battery failed <n> / pages <n>, `!`=<n>, undefined=<n>
- in flight: <slug> (<phase>, last write <n> min ago) ...
- ACTION LIST: <empty | the classes that fired, in the tick's own words>
- saw beyond the counters: <the one thing this pass noticed that no counter carries --
  a lane's habit, a citation shape, a question that keeps failing. "nothing" is valid and
  is written as "nothing">
- standing correction applied from an earlier block: <which block, and what it changed in
  what this pass did -- a tick that repeats a mistake a previous block recorded has not
  done the job>
- wrote: <what this tick wrote, or "nothing". The pass is read-only>
- escalated: <no | the one case from workflow/tick.md, and to whom>
```

## Landing a change from these blocks

The maintenance job reads the week's blocks and applies the bar in `workflow/tick.md`. A
change to the tick contract needs **two blocks** naming the same defect with the false
verdict it produced; a change to what the tick counts as healthy is the user's decision and
is presented, not landed. When a change lands, append its one line to `retro/CHANGELOG.md`
and, if it is a new defect, an entry to `references/pitfalls.md` -- with the count in
`README.md` extended in the same commit.
