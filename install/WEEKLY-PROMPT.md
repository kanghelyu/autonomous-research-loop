# The weekly review: the prompt

The schedule belongs to the host, not to this repository. This file is what to paste into
whatever runs on a schedule; the contract it invokes is `workflow/maintenance.md`.

## The prompt

> Run the weekly ARL maintenance review.
>
> Workspace: `$ARL_WORKSPACE` (default `$HOME/ARL`). Read
> `$ARL_WORKSPACE/workflow/maintenance.md` and follow it exactly -- it is the contract
> for this job, and it defines the order of the steps, the bar for each kind of change,
> and the two cases in which you must stop and ask me instead of landing anything.
>
> In one sentence: run the health check first (`scripts/ledger.py check`,
> `scripts/check_shared.py`, `scripts/check_docs.py`, the three test suites), then read
> the last week of `runs/`, `issues/` and `retro/`, cluster the issues by cause, land the
> changes whose bar is met in the layer each one belongs to, push, and write
> `retro/MAINTENANCE-<date>.md` plus the one-line entry in `retro/CHANGELOG.md`.
>
> Two rules that override the rest: **if a run is in flight, the review is read-only this
> week**; and **a new guard must be demonstrated** -- inject the fault it is meant to
> catch, show the refusal, restore the tree -- before it is landed.
>
> Reply with at most five lines, and only if one of maintenance.md's escalation cases
> applies.

## Why the prompt is this short

The prompt names a file, and the file is the contract. A prompt that spelled out the
steps would be a second copy of the workflow -- the drift this architecture exists to
remove -- and it would go stale silently the first time the contract changed.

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
