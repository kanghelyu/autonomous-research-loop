# TICKS -- the campaign tick log

One block per tick, appended, newest last. The contract is `workflow/tick.md`; the shape is
`workflow/templates/TICK.md`. This file is the tick layer's own record: the retrospective
that a tick writes about itself, which the maintenance job reads a week at a time and
promotes from by the bar in `workflow/tick.md`.

A tick never rewrites an earlier block. A tick that ends with nothing to report writes the
block anyway -- counters, `ACTION LIST: empty`, `nothing` in the two prose lines -- because
a log that only holds the interesting passes cannot tell a quiet week from an unobserved
one.

---

## 2026-09-25 -- the tick became part of the workflow (landing, not a campaign pass)

- counters: not applicable. This block records the landing of the tick contract itself,
  from the campaign that produced it, not a pass over a live campaign.
- in flight: the campaign this came from (`masa-selection-2026-09-20`) had one run
  `IN_PROGRESS` and two claimed markers at the moment of landing; nothing in the landing
  touched them.
- ACTION LIST: the tick existed before this landing as `tooling/tick.sh` inside one
  campaign. What it produced there is the material below.
- saw beyond the counters: **the same three defects three times, in two different scripts.**
  (1) A liveness check that stripped `^[A-Z0-9]*-` from a marker reported three live runs as
  stalled with no directory -- the marker `L1-crossfield-four-keys` became `keys`, so
  `keys` had no run directory and the real run was never examined. It was corrected in the
  checker and in the watchdog that had copied it. (2) The same checker called a compile that
  writes nothing for twenty minutes a hang, because it had one threshold where it needed
  two. (3) The scheduled host's own runs ended `success:false` with "Timeout waiting for
  response" on the long passes and `success:true` on the short ones -- a job that exceeds
  its host's timeout reports *nothing*, so the unobserved pass was indistinguishable from
  the quiet one. All three are the same shape: **a check whose false verdict is confident,
  and a price paid in attention rather than in data.**
- standing correction applied from an earlier block: the campaign's tick memory had already
  recorded (a) as a false positive and (b) as a threshold defect. The landing took both
  forward rather than rediscovering them: the shipped `scripts/tick.sh` strips a lane token
  of the documented shape and nothing else, and it reports two liveness windows where the
  outer one is authoritative.
- wrote: `workflow/tick.md`, `install/TICK-PROMPT.md`, `workflow/templates/TICK.md`,
  `scripts/tick.sh`, this file; edits to `SKILL.md`, `WORKFLOW.md`,
  `workflow/maintenance.md`, `workflow/campaigns.md`, `README.md`, `install/README.md`,
  `install/START-HERE.md`, `references/pitfalls.md` (item 62), `scripts/check_docs.py`,
  `retro/CHANGELOG.md`, `retro/MAINTENANCE-2026-09-25.md`. The pass itself was read-only
  against the campaign; the campaign's own artifacts were not touched.
- escalated: no. The landing is a workflow-layer change that the campaign's own blocks and
  measurements support; no threshold and no definition of a verified result changed.
