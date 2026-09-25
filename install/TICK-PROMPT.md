# The campaign tick: the prompt

The schedule belongs to the host, not to this repository. This file is what to paste into
whatever runs on a schedule; the contract it invokes is `workflow/tick.md`, and the
read-only pass it drives is `scripts/tick.sh`.

## The prompt

> Run the campaign tick for the campaign in `<CAMPAIGN_DIR>`.
>
> Workspace: `$ARL_WORKSPACE` (default `$HOME/ARL`). Read
> `$ARL_WORKSPACE/workflow/tick.md` and follow it exactly -- it is the contract. Then run
> `sh $ARL_WORKSPACE/scripts/tick.sh <CAMPAIGN_DIR>` and act on its **ACTION LIST**, which
> is the first authority.
>
> Four rules override anything else: **the pass is read-only** (the files you may write are
> `retro/TICKS.md` in the workspace, the tick's own report and log line inside the campaign,
> and the deliverable export the script performs when `PDF_EXPORT_DIR` is set -- which
> overwrites the shared copy of the rendered PDF and is never read back); **never launch
> while any claim exists**; **finish inside about ten minutes and thirty tool calls**,
> writing what remains into the tick log rather than running long; and **if the paper, the
> cascade queue or the ledger index was written in the last few minutes, another session is
> the writer -- do not write it.**
>
> Append one block to `retro/TICKS.md` in the shape of `workflow/templates/TICK.md`,
> including the one standing correction you applied from an earlier block.
>
> Reply with at most five lines, and only if one of `workflow/tick.md`'s escalation cases
> applies.

## Why the prompt is this short

The prompt names a file, and the file is the contract. A prompt that restated the checks
would be a second copy of the workflow -- the drift this architecture exists to remove --
and it would go stale silently the first time the contract changed. The weekly prompt made
that mistake once and its restatement had drifted within a day, while the file it restated
had not.

For the same reason the campaign is named by a directory the caller passes, not by an
absolute path: a scheduled host may run on another machine, and a prompt carrying one
machine's path is a prompt that is wrong on the next one. A campaign's own knobs
(`RUN_PREFIX`, `RUN_ROOT`, `QUEUE_DIR`, `NOTE`, `OFFSET`, `PDF_EXPORT_DIR`, `PDF_SRC`, the
two liveness windows) belong in that campaign's `arl-tick.conf`, never in this file.
`PDF_EXPORT_DIR` is where a reader outside this machine looks for the paper: leave it unset
and the tick reports no export, set it and the tick keeps the shared copy byte-identical to
the rendered one.

## Setting it up

The workspace must be present and current, and the campaign must exist:

```sh
WS="${ARL_WORKSPACE:-$HOME/ARL}"
if [ ! -d "$WS/.git" ]; then
  git clone https://github.com/kanghelyu/autonomous-research-loop.git "$WS"
  sh "$WS/install/attach.sh"
else
  git -C "$WS" pull --ff-only
fi

CAMP="<CAMPAIGN_DIR>"
sh "$WS/scripts/tick.sh" "$CAMP"          # the pass, by hand, once, before scheduling it
```

Schedule it **hourly** while the campaign is live, and give the schedule an end: a campaign
that is over should stop ticking, or the tick becomes a job that reports on a corpse. A
host that runs an unattended agent on a timer will typically also carry a small persistent
memory for it -- keep that memory to the *host's* concerns (when the last tick ran, what the
host's own timeout was), and keep the campaign's history in `retro/TICKS.md`, where the
maintenance job can read it and where it is version-controlled with the rest of the record.
