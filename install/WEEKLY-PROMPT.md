# The weekly review: the prompt

The schedule belongs to the host, not to this repository. This file is what to paste into
whatever runs on a schedule; the contract it invokes is `workflow/maintenance.md`.

## The prompt

> Run the weekly ARL maintenance review.
>
> Workspace: `$ARL_WORKSPACE` (default `$HOME/ARL`). Read
> `$ARL_WORKSPACE/workflow/maintenance.md` and follow it exactly -- it is the contract for this
> job: the order of the steps, **the standing sweep of the whole corpus rather than the week
> alone**, the bar for each kind of change and the layer each change belongs to, and the cases
> in which you must stop and ask me instead of landing anything.
>
> Three rules override everything in it: **if a run is in flight the review is read-only**,
> **a new guard must be demonstrated before it is landed**, and **a recorded partial beats a
> timed-out whole** -- if the job cannot finish inside its box, write what it established into
> the maintenance note and end, because a pass that is killed at the host's timeout reports
> nothing at all and an unobserved week looks exactly like a quiet one.
>
> Reply with at most five lines, and only if one of maintenance.md's escalation cases applies.

## Why the prompt is this short

The prompt names a file, and the file is the contract. A prompt that spelled out the steps would
be a second copy of the workflow -- the drift this architecture exists to remove -- and it would go
stale silently the first time the contract changed. The first version of this prompt did spell them
out, and within a day it said "the three test suites" when there were four: the restatement had
already drifted while the thing it restated had not.

For the same reason the workspace is named by environment variable rather than by an
absolute path: the scheduled host may run on another machine, and a prompt carrying one
machine's path is a prompt that is wrong on the next one.

## Setting it up

The host needs the workspace present and current:

```sh
WS="${ARL_WORKSPACE:-$HOME/ARL}"
if [ ! -d "$WS/.git" ]; then
  git clone https://github.com/kanghelyu/autonomous-research-loop.git "$WS"
  sh "$WS/install/attach.sh"
else
  git -C "$WS" pull --ff-only
fi
```

Schedule it weekly, and let the maintenance note in `retro/` be the report unless
`workflow/maintenance.md`'s escalation cases apply.
