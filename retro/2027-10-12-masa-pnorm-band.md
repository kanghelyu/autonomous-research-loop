# Retrospective: run 2027-10-12-masa-pnorm-band

- run closed: 2026-09-25
- terminal state: SOLVED (5/5 claims at their measured strength; G7 discharged)
- written by: the orchestrator of the run
- material read: `ISSUES.md`, `RECORD.md`, `decisions.md`, `progress.log`,
  `archive/failures.jsonl`, `claims.jsonl`, `anchor.json`, the deliverable
- engine run dir: `workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-math-pnorm-band`

## 1. What the run established

The lower end `a_p` of the `p`-norm corner-reduction failure band is determined by two independent
routes that agree to below `1e-45`: the definition-level threshold (maximise `psi_p` over the
declared interior `v` grid, compare with both corner values) and the criterion-level crossing of the
interior critical branch with `2^(p+1)`. At each declared integer `p` the criterion is eliminated
exactly — an explicit integer resultant, its squarefree part, an exact Sturm count, and a rational
bracket isolating the endpoint root — and at the four non-integer declared `p` it is a certified
interval of width `5e-46`–`9e-46`. The upper end reproduces `sqrt(p-1)`; the corner tie ratio
reproduces `2^((p-1)/p)` with the three named cases; `p*` is enclosed in an interval of width
`7.35e-41`, is non-rational by an elementary descent, and is **transcendental** by the cited
Gelfond–Schneider step; and emptiness is decided at every declared `p` with interval-certified
witnesses.

**Would these claims answer the criterion as written before they existed?** Yes for the criterion's
own clauses: the endpoint criterion, the enclosure with its width, the two-route agreement, the
upper end, the tie ratio, and `p*`'s equation and enclosure are all carried by verified claims, and
the anchor was discharged with all five. Two honest deltas, both recorded in the claims' `gaps`
rather than absorbed: the emptiness verdict is a *declared-box* statement (the monotonicity of the
branch in `j` is not proved here), and the non-algebraicity rests on a citation that no channel of
this engine can check. A reader who rejects the citation reads C4 as PARTIAL; that is stated in
`RESULT.md` §5 and not hidden in the paper.

## 2. Where the workflow cost time

* **EXECUTE → VERIFY → EXECUTE (repair round 1), ~9 minutes.** Two apparatus defects, neither in a
  statement: the `PSTAR` mode had no probe-varying declared parameter, so `probe_sensitivity` FAILed
  C4; and `counterexample_search` is not one of `INDEPENDENT`, so C3 and C5 stayed `open` with every
  structural channel and the search itself passing. Both causes were visible in the battery's own
  per-channel output — the workflow did not have to be guessed at, only read.
* **The definition route's grid, the largest single cost of the run.** The interior `v` grid
  initially contained `v = 1`, and at the endpoint the interior branch and the all-`x` corner take the
  same value there; the coarse argmax landed on the corner and the reported threshold was displaced by
  `2e-7` (`1.67676533` against `1.67676514` at `p = 4`). The adversary's question — "are the two
  routes really different computations?" — is what found it. A brief that said "the two routes must be
  compared at a resolution finer than any displacement a coarse grid can produce" would have saved it.
* **Nothing else was expensive.** The five phases cost 44 minutes of engine wall clock in total; the
  Mathlib compile of the Lean file is seconds with warm oleans, so the Lean channel was the cheapest
  part of the run, not the heaviest.

## 3. What the run got wrong

1. **The interior grid included the corners** (`scripts/band_channel.py`, first version). False
   verdict it would have produced: the definition route and the criterion route would have been
   reported as agreeing to `2e-7`, and the claim "the two routes agree" — the frozen question's third
   deliverable — would have been true only at a resolution that a coarse grid chose, with the
   agreement worsening silently as `p` grows.
2. **The `PSTAR` mode was grid-independent** (same script). False verdict: `probe_sensitivity=FAIL`,
   read by a later reader as "suspected hardcoding or no real computation" against an artifact that
   computes a 220-round bisection and three closed-form controls.
3. **C3 and C5 were registered with the counterexample search as their only mathematical channel.**
   False verdict: `open` for two claims whose evidence is a certified falsification search with three
   firing teeth each. The engine's own text ("the absence of a counterexample is not evidence") makes
   this a *deliberate* reading, but the run met it as a repair round rather than as a channel the
   claims were missing. Filed as ISSUE-1 (layer engine) so that the workflow says which it means.
4. **A `2e-7`-scale quantity was about to be reported to 34 digits** in the first draft of
   `RESULT.md`'s table. False verdict: unverifiable-looking digits for `a_p` at the non-integer
   declared `p`. Caught by re-reading the artifact's own strings before the file was finalised; the
   table now carries the artifact's exact strings and the widths separately.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| `counterexample_search` cannot satisfy `INDEPENDENT`; the workflow does not say so | engine (ISSUE-1) | no — weekly job |
| the rendered deliverable omits the anchored criterion and each cited claim's measured strength, against `WORKFLOW.md`'s own mandatory-content sentence | engine (ISSUE-2) | no — weekly job |
| `ar add-claim` appends without replacing, so a repair round needs an out-of-band dedupe | engine (ISSUE-3) | no — weekly job |
| `probe_sensitivity` FAILs a grid-independent artifact and its message does not mention `probe_waiver` | engine (ISSUE-4) | no — weekly job |
| a two-route claim must state the resolution at which the routes are compared, finer than any grid displacement of the run's own making | workflow | yes — `workflow/campaigns.md` §9 |
| the emptiness verdict is a declared-box statement | question (this run's own boundary) | recorded in C5's `gaps` and in `RESULT.md` §5 |

## 5. Would the amendment have been right *before* this run?

* The workflow amendment (a two-route claim must compare its routes at a resolution finer than any
  grid artefact of its own) — **yes**. It is not a fact about this question: any workflow that asks
  for "the two routes agreeing" and then lets the disagreement be measured on a grid the same run
  chooses has the defect, and it would have been right in every earlier run of this campaign that
  reported a two-route agreement.
* The four engine findings — **no**, deliberately. They are engine-layer, one run's evidence is a thin
  basis for changing a verification channel, and the workflow forbids a run from landing them. They go
  to the weekly job with the evidence recorded.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `workflow/campaigns.md` §9 | two clauses: the falsification channel cannot satisfy the battery's independent requirement, so a claim whose evidence is a search has a *missing channel*; and a claim whose evidence is a pair of routes must state the resolution at which they are compared, finer than any displacement a grid of the run's own choosing can produce | dated 2026-09-25; the workspace carries no version file |

## Deliberately not landed

| finding | why not |
|---|---|
| list `counterexample_search` among the channels that can satisfy `INDEPENDENT` | it is a change to the verification criteria, which a run may not land; the issue carries the evidence and the weekly job decides |
| print the anchor discharge in the rendered deliverable | same: `render.py` is the engine |
| an `--replace` flag on `add-claim` | same: `cli.py` is the engine |

## For the weekly job

Cluster ISSUE-1 through ISSUE-4 (all layer `engine`, all from this run) with the same four causes if
other runs have reported them: the channel-set semantics around `counterexample_search`, the
deliverable's mandatory content, append-without-replace on claims, and the probe's diagnosis message.
ISSUE-1 and ISSUE-2 are the two that change what a reader is told a run's evidence means.
