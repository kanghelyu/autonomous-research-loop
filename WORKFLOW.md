# The autonomous research loop -- the workflow

Turn one research question into a verified deliverable, unattended. The loop never asks
the user anything and never runs forever.

**This is the document a run follows.** The skill file that points here is deliberately
thin: one copy of this workflow serves every agent on the machine, so an update to it
reaches all of them at once, and every run's record lands beside it.

## Read order

| # | file | why |
|---|---|---|
| 1 | this file | the loop: guarantees, phases, commands, hard rules |
| 2 | `workflow/ledgers.md` | what to record for this run, where, and with which command |
| 3 | `references/protocol.md` | phases and gates in full, claim schema, strategy ladder |
| 4 | `references/dispatch.md` | the delegation contract, in full |

**On demand, at the phase that needs it** -- a rule read before it applies gets skimmed:
`parallelism.md` when work runs wide, `retrospective.md` after `ar finish`, `pitfalls.md` when
a guard refuses; `workspace.md` and `maintenance.md` to change the workflow itself.

**The owner of a rule.** Repetition across a pointer, a contract, a role brief, an installer
and a defect log is deliberate -- different readers. Two documents stating one rule
*differently* is not. The owner states it in full and is amended first; the rest point at it.

| rule | owner |
|---|---|
| what a run may edit; the engine freeze | this file, **What a run may edit** |
| the one-copy arrangement, forks | `workflow/workspace.md` |
| the mandatory record, `$AL check`, the layer a finding may land in | `workflow/ledgers.md`, `workflow/retrospective.md` |
| the loaded-surface budgets | `scripts/check_docs.py` (measured) |

**Campaigns.** `workflow/campaigns.md` sizes *agents* -- the companion to `parallelism.md`,
which sizes workers inside a run. Read it before a wave: a queue of pre-frozen questions per
agent, one writer per run and a written stop condition are the shape that works; a fan-out
over dependent runs is the one that crashes an afternoon.

## The three obligations of every run

1. **Run the loop** as this file specifies, to a terminal state. Never ask the user
   anything -- record the assumption and continue.
2. **Record the run** in the workspace ledger: `runs/<run-id>/`, the issue ledger, and
   `retro/<run-id>.md`, written with `scripts/ledger.py`. A run is not finished until
   its record is closed, in the same sense that `ar render` before `ar finish` is not a
   deliverable. See `workflow/ledgers.md`.
3. **Retrospect the run** after `ar finish` has fixed the terminal state, and land the
   workflow amendments the run itself demonstrated. See `workflow/retrospective.md`.

## The substance test -- before anything else

The loop's instruments answer **"is it true?"**. They do not answer **"is it worth being true?"**, and a
run that passes every gate while answering a trivial or special-case question spends the whole budget
to no purpose. Four sentences therefore belong in `anchor.json` beside the question and the criterion,
are hashed with the freeze, and are printed beside the result in the deliverable. Write them at
`SCOPE`, before the first claim exists, so they cannot be fitted to what the run turned out to show.

- **S1 -- non-triviality.** Name the nearest prior statement that would already imply this one, and the
  gap. "None exists" is acceptable only with the level at which the search stopped recorded (`ar lit
  --level`), because a *negative* literature verdict is as unverified as a positive one and silently
  raises the novelty claim while looking like diligence.
- **S2 -- depth.** A mechanism, a reason, or a relation between two objects not previously related. A
  computation qualifies only if the run names how the question *could* have come out otherwise and why
  this answer settles it. A quantity forced by its own definition has no depth: report it as an
  instrument, not as a result.
- **S3 -- completeness.** State the quantifier and the class it ranges over, explicitly, and every
  hypothesis the result rests on with what survives its removal. Name the grade in the sentence: a
  **theorem**, a **theorem modulo a named hypothesis** (name it, and say whether it is tested
  anywhere), or a **census on a declared box** (give the box and the counts). A claim is never complete
  over a class that is not defined, and an undefined quantifier is the cheapest way to a desk reject.
- **S4 -- consequence.** What a reader would now stop believing, or stop computing. "Nothing changes"
  is a legitimate outcome for an instrument run, and it is not a paper.

**Closing a residue is not an aim.** A question justified only by "it closes a row of an earlier table"
is a reason to stop, not a reason to freeze -- the campaign layer learned this the expensive way
(`workflow/campaigns.md`). The battery is a means; when a run spends its budget on channels before
these four sentences exist, the order is inverted.

## When to use

- The user wants an unattended run: "input a question, come back to a paper".
- A formalization keeps stalling because the required lemma or definition is not
  in Mathlib, and the model gives up instead of writing it.
- The user needs a machine-checkable guarantee that a formal statement was not
  silently weakened relative to the original natural-language statement.
- The user wants a negative result reported honestly instead of a weakened
  success.

Not for: literature-only summaries, one-off computations, or questions where
the answer is already known and no verification is wanted.

## What a run may edit, and what is frozen

The workflow is version-controlled and reviewed outside the run -- but a run is *not*
read-only any more: it maintains the ledger and amends the workflow layer. The boundary
is therefore stated as three layers rather than one rule.

| layer | what is in it | what a run may do |
|---|---|---|
| the ledger | `runs/`, `issues/`, `retro/` | write, and must -- see `workflow/ledgers.md` |
| the workflow | `WORKFLOW.md`, `workflow/`, `README.md`, `install/`, `agents/` (through its generator) | amend in the retrospective, after `ar finish`, citing the run that demonstrated the defect |
| the engine | `scripts/arlib/**`, the gates, the channels, `check_docs.py`, the tests | write an engine issue to the ledger, with the evidence. Never edit it |

The engine is the instrument that decides what counts as a verified result, so the party
being judged does not rewrite the criteria -- not during the run, and not in the
retrospective either, because one run's evidence is a thin basis for changing a
verification criterion. Engine findings go to `issues/registry.jsonl` with `--layer
engine` and are landed by the weekly maintenance job, in a session with no run in
flight, under the full battery. The workflow layer is the opposite: the run that
demonstrated the defect is the best possible evidence for the amendment, which is why
the retrospective lands those itself.

This overrides any general instruction to reflect on a skill and patch it in the same
turn **for the engine layer only**. Applied to the engine it would mean the party being
judged rewrites the criteria between runs, which is the conflict this engine already
forbids one level down (*the adversary is never the builder*, *no sub-agent produces a
verdict*).

Findings that are specific to one research *question* rather than to the workflow still
belong in that project's `SKILL-FEEDBACK.md`; the split is general versus specific, not
who is editing.

## The five hard guarantees

Each is a mechanism, not an aspiration. The failure each one was built from, with the
measurements, is in `references/pitfalls.md`.

**It never asks.** Every would-be question becomes an entry in `decisions.md` -- the
question, the default assumption, the risk -- and the loop proceeds on the assumption. The
ledger is a mandatory section of the deliverable, so the user audits the assumptions
afterwards instead of being interrupted during the run.

**It never hangs.** Three budgets plus a per-phase attempt cap. When the cap is hit the
blocked re-entry is recorded and the run is forced toward a terminal state. This is the
direct answer to the non-termination failure mode of iterative-review architectures.

**It never hangs invisibly.** Bounds only help if a spent bound is observable. Every phase
transition and every long-running step writes a flushed heartbeat -- with its duration and
the timeout that will fire -- to `progress.log` before and after. A `start` beat with no
matching `done` is a wedged step, stated as a fact rather than inferred from silence.

**It never takes shortcuts.** The full work for every claim the question implies: a broad
literature survey before every phase plus a targeted pass on the core non-trivial proof or
computation the moment it is known; no claim omitted that the question needs; no theorem
claim without its Lean formalization; no degradation to `PARTIAL` before every repair round
is exhausted; no gate waved through. Six shortcuts are refused outright:

| the shortcut | refused by |
|---|---|
| a phase gate closed with no recorded literature pass for that phase | `ar gate`, exit 2 |
| a phase gate closed with no recorded dispatch for the roles the plan asks for | `ar gate`, exit 2 |
| a `formal` claim that declares no `lean` statement | `ar verify`, exit 3 |
| `G0` closed with no written anchor | `ar gate`, exit 2 |
| a claim whose own text asserts a proof while its `kind` is not `formal` | `ar verify` exit 3, `ar add-claim` exit 2 |
| a gate closed by calling `Run.set_gate` instead of `ar gate` | `Run.set_gate` raises `GateRefused` |

The last row is structural rather than a shortcut: **every guard lives on the object, not
on the CLI.** They used to live in `cmd_gate`, and a real run then stepped around all of
them with a 23-line wrapper calling `Run.set_gate` directly. A guard a caller can step
around by importing the library is not a guard (`references/pitfalls.md` 48-49).

**It never answers a different question, or by weaker evidence than it claimed.** A long
run drifts, and the drift is not a defect in any single claim: each round can be correct
while the *set* of claims quietly becomes a neighbouring problem. No guard that is local to
a claim can see that, so both the question and the strength of the answer are artifacts:
`anchor.json` records what was asked and how strong an answer counts, and the engine
*measures* what each claim established rather than letting the author declare it. Neither
can be raised by wording, and neither can be lowered after the fact. See **Anchoring the
run to its question** below.

Terminal states are exactly three, and none of them is "asked the user":

| State | Condition | Deliverable |
|---|---|---|
| `SOLVED` | every claim verified, no gate unmet **including G7**, and the four substance sentences `S1`--`S4` recorded | `paper/paper.html` + `paper/paper.tex` |
| `PARTIAL` | some verified and some refuted or open -- or every claim verified but the anchored criterion was not discharged | paper with an explicit open-problem section |
| `EXHAUSTED` | budget spent, or every candidate refuted | `paper/negative_result.md` |

**A known divergence, recorded rather than fixed.** `Run.decide_terminal` returns `None` while *any*
claim is `open`, so half of the `PARTIAL` row is unreachable from the CLI; a run that reaches that state says which of the two it is in and files it (`--layer engine`). Narrative: `references/pitfalls.md`.

## Layout

```
<run>/
  run.json                 phase, iteration, budgets, gate flags, terminal state
  anchor.json              what the run was asked: the verbatim question, the
                           sharpened question, the operational criterion, the discharge
  progress.log             flushed heartbeat: one JSON line per step, with timings
  decisions.md             assumption ledger (append-only)
  claims.jsonl             one claim per line, with channel verdicts
  dispatch.jsonl           who was dispatched, when, and for which role
  literature.jsonl         one literature pass per line: phase, scope, sub-question, artifact file
  archive/failures.jsonl   append-only failure archive
  artifacts/scripts/*.py   every script that produced a number
  artifacts/out/*.json     its output tables
  artifacts/provenance.jsonl  argv, exit code, stdout hash, output hash
  lean/<round>/<claim>.lean   Lean sources, one round per repair iteration
  lean/probes/             generated weak-tactic probes
  roundtrip/<claim>/round_NN.md   repair instructions
  paper/                   deliverable
  NEXT_STEP.md             instruction for the current phase (agent mode)
```

`ar dispatch --freeze` additionally writes `criteria.freeze.json`, which holds the
hashes and is absent until a freeze is taken.

## Commands

```sh
ar init     --run DIR --question "..." [--max-iterations N] [--budget-min M]
ar status   --run DIR
ar progress --run DIR [--tail N] [--json]  # heartbeat log: working or wedged?
ar next     --run DIR                     # write NEXT_STEP.md for the current phase
ar phase    --run DIR --to PHASE [--note TEXT]   # advance the phase machine
ar gate     --run DIR --gate G0 --ok true --evidence "..."   # close a gate, citing the file/claim that proves it
                                            # G7 is derived from anchor.json and refused here
ar anchor   --run DIR                     # what this run was asked, and whether it is discharged
ar anchor   --run DIR --sharpened "..." --criterion "..." --scope kernel   # SCOPE; refused once a claim exists
ar anchor   --run DIR --met --claims C1,C3 --how "..."       # offer those claims as the answer; closes G7
ar decision --run DIR --question Q --assumption A --risk R   # never ask; record
ar lit     --run DIR --phase P --scope S --question Q --file F [--claim ID] [--decision D]   # record a literature pass (broad survey, or targeted at EXECUTE)
ar dispatch --run DIR                     # plan sub-agent dispatches for this phase
ar dispatch --run DIR --freeze            # MANDATORY: hash the verification criteria before building artifacts (the anchored criterion is hashed with them)
ar dispatch --run DIR --check             # has any criterion moved since the freeze?
ar dispatch --run DIR --record --role R --agent A   # append a dispatch to dispatch.jsonl
ar exec     --run DIR --script F --artifact ID [--probe]
ar add-claim --run DIR --json FILE
ar roundtrip --run DIR --claim ID --informal TEXT --verdict match|mismatch
ar verify   --run DIR                            # refuses (exit 3) unless the criteria were frozen
ar triage   --run DIR --claim ID --cause mathematics|threshold|polarity|helper   # required before render
ar render   --run DIR                     # write the deliverable; exits non-zero if it
                                          # does not state the run's real outcome
ar run      --run DIR --fixture solved|exhausted|fabrication
ar finish   --run DIR
```

**Ordering rule.** A deliverable is a function of the terminal state, so it is
written *after* `finish()` has fixed that state. Rendering earlier produced a
paper announcing `Terminal state IN-PROGRESS` and a report announcing
`terminal state: None` — see `references/pitfalls.md`, item 17. `ar render`
applies a post-condition that reads the written file back and fails if it does
not state the real outcome.

## Monitoring a live run

A `lake env lean` compile that imports Mathlib writes nothing to disk for
minutes, so absence of writes is not evidence of progress — and, critically, it
is not evidence of a hang either. Every long-running step therefore brackets
itself with a start and a finish beat in `progress.log`, carrying a duration:

```
ar progress --run DIR --tail 20
2026-09-18T11:41:02  3.41m  VERIFY  lean.compile  file=C3.weak.lean result=start timeout_s=300
2026-09-18T11:44:19  3.69m  VERIFY  lean.compile  file=C3.weak.lean result=done seconds=197.3 errors=0
```

A `start` beat with no matching `done` is the signature of a genuinely wedged
step, and the `timeout_s` on the `start` beat tells you when the bound will
fire. `ar status` prints the last beat and the beat count. The heartbeat is
diagnostic only: no verdict reads `progress.log`.

## Continuous execution contract

The orchestrator runs a single uninterrupted loop. It does not pause to summarise,
it does not ask whether to continue, and it does not emit end-of-phase prose. The
only legitimate stopping points are:

- `ar finish` returns a terminal state (`SOLVED`, `PARTIAL`, or `EXHAUSTED`).
- a budget or phase-attempt cap fires, in which case the run is forced to `EXHAUSTED`.
- a tool or sub-agent runner reports a hard failure that the orchestrator cannot
  route around, which is recorded as a failure and the loop continues if possible.

Everything else is a continuation. The orchestrator's output to the user is the
heartbeat log, the state files, and the final deliverable — not a running commentary.

## Operating procedure

This is a loop, not a checklist. After each action the orchestrator immediately reads
`run.json` and `progress.log`, decides the next action, and takes it. No prose summary
is produced between actions.

1. `ar init` with the user's question verbatim. This copies the question into
   `anchor.json`; nothing downstream retypes it.
2. In `SCOPE`, before the first claim is registered, write the sharpened question and
   the operational criterion with `ar anchor --run DIR --sharpened "..." --criterion
   "..."`. The command refuses once a claim exists — a criterion written after the
   claim set is a criterion fitted to what was proved — and `G0` cannot be closed
   without it.
3. After `HYPOTHESIS` has registered the first claim, run `ar dispatch --freeze`
   **before** any artifact is built. `ar verify` refuses outright (exit 3) until a
   freeze exists, so this is not optional. The freeze hashes `anchor.json` together
   with the claim criteria, so the criterion cannot be reworded afterwards either.
   **The channel spec is part of what is hashed**: `CRITERIA_FIELDS` in
   `scripts/arlib/dispatch.py` covers `script`, `artifact`, `counterexample_search`,
   `columns`, `params`, `sympy` and `limits` as well as `kind`, `statement` and
   `latex`. A run that intends a per-claim numeric or counterexample channel must
   therefore declare it at `HYPOTHESIS`, before the freeze: adding it afterwards moves
   the hashed criteria, and the only honest alternatives then are to record the
   evidence at run level (with `ar exec --artifact ID`) and say so, or to leave the
   claim on its Lean channels. Run 20 hit exactly this and chose the run-level
   artifact.
4. Loop until `ar finish` reports a terminal state:
   1. `ar next` to read the instruction for the current phase.
   2. For phases that dispatch sub-agents (`SCOPE`, `LITERATURE`, `HYPOTHESIS`,
      `EXECUTE`, `REVIEW`, `PAPER`), run `ar dispatch --run DIR` to get the plan,
      then dispatch every role in the plan. Independent roles are dispatched in
      parallel; the orchestrator waits only for declared dependencies.
   3. Before dispatching the phase's sub-agents, record the literature pass for
      this phase with `ar lit --run DIR --phase <PHASE> --scope <broad survey, or
      'core proof of <id>'> --question <sub-question> --file review/<artifact>`.
      The artifact must already exist under `review/`: a report is a claim about
      the literature, not evidence of having read it. For `EXECUTE` this pass is
      targeted at the core non-trivial proof or computation of a specific claim
      (`--claim <id>`) — the initial LITERATURE sweep had no concrete
      sub-questions, so the proof needs its own pass now that its details are
      known. A phase gate cannot be closed without the matching pass (step 8).
   4. Record every role the plan asks for with `ar dispatch --record --role ROLE
      --agent AGENT`. A role you decide to do inline must be recorded too, with
      `--result inline --note <why>`: the gate refuses to close a phase whose
      planned roles were neither dispatched nor explicitly declared inline (step
      8). Silence is the one thing that does not pass.
   5. For `EXECUTE` with multiple claims: spawn one `arl-artifact-builder` per numeric
      claim and one `arl-formalizer` per formal claim in parallel. They own disjoint
      files and do not block each other.
   6. For `VERIFY`, run `ar verify` directly — the battery is a program and dispatches
      nobody. Run `ar dispatch --check` first; if it reports moved criteria, the
      freeze has been violated and the run is invalid.
   7. After the phase work is committed to disk, confirm the expected files exist
      (e.g. `lean/` and `artifacts/` for `EXECUTE`, `workstreams/` claims for
      `HYPOTHESIS`) — a sub-agent's report is not evidence that the files are there.
   8. Close the gate this phase was meant to serve with `ar gate --gate GX --ok true
      --evidence "<file or claim id that proves the gate>"`. Do not mark a gate
      without citing the artifact that justifies it.
   9. If a claim fails verification, route it back to `EXECUTE` for repair rather than
      summarising the failure. Use `ar phase --to EXECUTE` with a note naming the
      failing claim and channel. Re-enter repair until `max_roundtrip_rounds` /
      `max_phase_attempts` is hit, then record the obligation — never just degrade.
   10. At `PAPER`, discharge the anchor: `ar anchor --run DIR --met --claims C1,C3
       --how "<one sentence>"`. Name the claims you offer as the answer to the
       criterion, and read `ar anchor --run DIR` back — it refuses the discharge if any
       cited claim did not pass the battery. This is the orchestrator's step, not the
       writer's: the writer renders the result, and the agent that renders the result
       must not also certify that it answers the question.
   11. Also at `PAPER`, the positioning re-check is part of the phase, not optional: the literature
       instance writes `review/POSITIONING-RECHECK.md` (first line `positioning re-checked
       <YYYY-MM-DD>`, then one line per headline positioning claim: what was searched, and
       `still-novel` / `duplicated` / `weakened`), the writer's positioning sentences must match
       those verdicts, and `ar lit --phase PAPER --file review/POSITIONING-RECHECK.md` puts it in
       the record (the hard rule below says why).
4. `ar finish` fixes the terminal state. If it prints "no terminal condition reached
   yet", return to step 3. `G7` is unmet until the anchor is discharged, and `SOLVED`
   is unreachable while it is.
5. `ar render`, then report the terminal state to the user in one short message. Quote
   the terminal state *and* the anchor: a `PARTIAL` that says "every claim passed but
   the criterion was never discharged" is the honest report of a run that proved
   things without connecting them to what was asked.

The orchestrator may read files and run CLI commands; it may not write a verdict, edit
`claims.jsonl`, or relax a criterion. Those belong to the engine.

## Dispatch: the orchestrator and its sub-agents

The orchestrator plans, delegates, and records; it does not do the work inline.
Doing everything in one context fills that context with Lean error output and failed
grid searches, and the agent ends up summarising its own history instead of working.

The split that must not move is the one in `arlib/__init__`: **reasoning belongs to
the agents, judgement belongs to the package.** No sub-agent produces a verdict, and
`VERIFY` dispatches nobody — the battery is a program, and a program cannot be
persuaded.

| Phase | Role | Fan-out |
|---|---|---|
| SCOPE | `arl-scoper` | 1 |
| LITERATURE | `arl-literature` | one per independent sub-question |
| HYPOTHESIS | `arl-hypothesist` | 1 |
| EXECUTE | `arl-literature` (targeted) | one per core non-trivial claim, before the builder/formalizer for that claim |
| EXECUTE | `arl-artifact-builder` / `arl-formalizer` | one per claim |
| VERIFY | — | 0 |
| REVIEW | `arl-adversary`, `arl-scope-keeper` | 1 each |
| PAPER | `arl-writer` | 1 |

Eight role definitions live in `agents/`, in the markdown-plus-frontmatter format a
sub-agent runner expects, so they can be used as-is or dropped into a runner's own
agents directory. `ar dispatch` prints the plan, the fan-out and the full delegation
message; `ar dispatch --record` writes to `dispatch.jsonl`.

Three rules that are specific to the delegated loop:

- **A sub-agent starts with a fresh context.** It has not seen the conversation, the
  ledger, or the earlier phases. The delegation message is the whole brief: objective,
  output format, tools and sources, boundaries, and the role note — the per-role
  constraint that does not fit the other four headings, such as the formalizer's
  "you hold the Lean language server and must spend it". A note that lives only in
  `ar dispatch --json` is a note no delegate reads, so it is printed into the brief.
- **The adversary is never the builder.** A counterexample search written by the
  author of the claim is a self-review, and a self-review is not evidence.
- **A sub-agent's report is not evidence.** It is a claim about the work. Evidence is
  a file plus its hash in `artifacts/provenance.jsonl`.

And the structural guard delegation makes necessary: **the criteria freeze, which is
mandatory.** A builder that cannot make a check pass can edit the criterion instead, and its
own account would not say so. `ar dispatch --freeze` hashes what each claim says is checked
together with the anchored criterion and the engine modules that implement the criteria, and
`ar verify` refuses (exit 3) unless a freeze exists or if anything hashed has moved since.
The criteria are hashed, never the results. What is hashed, and why each field is in it, is
in `references/dispatch.md`; the full delegation contract, effort scaling and when *not* to
delegate are in the same file.

## Hard rules


- **Write every skill and workflow document in English.** One workspace is shared by every agent and
  by several machines, and a document that mixes languages is the one a later agent cannot grep,
  diff or summarise. Two exceptions only: skill *trigger aliases* in a `description:` frontmatter,
  and a quoted artefact, which keeps its own language and is marked as a quotation. Convert an
  existing non-English document when you touch it; never leave one bilingual.
- Never ask the user anything during a run. Record the assumption with
  `ar decision` and continue.
- Never put a number in a claim that was not produced by an executed artifact.
- Never leave `sorry` in a Lean file. A file with `sorry` compiles with exit
  code 0 in Lean 4.35, so the exit code alone proves nothing.
- Never remove the heartbeat bound. `set_option maxHeartbeats 0` is refused by the engine's source
  scan, because it is the one setting that makes elaboration unable to stop; raise it to a finite
  number instead. The budget the compile ran under is part of the evidence, and an exhausted budget
  is a `threshold` failure (`ar triage --cause threshold`), not a false statement and not a re-run.
- Never treat a wall-clock timeout as a verdict. It is a `SKIP` -- the bound belongs to the machine
  -- and it is recorded with the measurement so that a slow machine cannot be mistaken for a
  refutation, or for a pass.
- Never leave a launched script unbounded or unowned. Bound it (`timeout 1800 ...`), await it, and
  at close check the machine as well as the directory (`pgrep -f '<slug>'`, `free -g`): a run at its
  terminal state can still be burning cores (`references/pitfalls.md` item 60).
- Never weaken a formal statement so that it compiles. Write the missing definition or
  lemma instead. The order to try is the strategy ladder in `references/protocol.md` and
  the tooling is the Lean language server, which the formalizer's brief specifies in
  full: a lemma name recalled from training data is not a retrieval, and a `lake env lean`
  exit code of 0 is not a proof.
- Never edit a verification criterion to make a check pass. If a check fails,
  state whether the mathematics or the criterion is wrong.
- Never let a sub-agent write a verdict, edit `claims.jsonl`, or edit the engine.
  Judgement is a program's job here, and a sub-agent's report is a claim about the
  work rather than evidence of it.
- Never dispatch the adversary as the builder. Independence of the counterexample
  search is architectural, not a matter of good intentions.
- Never render before `ar finish`. A deliverable is a function of the terminal
  state.
- Never write a deliverable while a `failed` claim has no recorded cause. `ar render`
  refuses (exit 3) until each is classified with `ar triage --cause
  mathematics|threshold|polarity|helper`. A failing check has **four** suspects, not two
  (`references/protocol.md`).
- Four more rules, each from a real failure, are in `references/protocol.md` under
  **Diagnosing a failure**: suspect your own helpers before the mathematics, keep a
  check's stated coverage equal to its actual coverage, take the search strategy from the
  integrand's structure, and ship a teeth test with any reduction.
- Never produce a mid-run summary, status table, or end-of-phase prose. The
  heartbeat log and the state files are the status. If the user needs an update,
  they run `ar status` or `ar progress`; the orchestrator does not volunteer one.
- Never mark a gate true without `--evidence` naming the file or claim id that
  closes it. A gate waved through with no evidence is how a run reaches `SOLVED`
  with nothing behind it.
- Never verify without a criteria freeze, and never let a criterion move after
  the freeze. `ar verify` enforces both; a violation is a refused battery, not a
  warning.
- Never stop at `PARTIAL` while a repair round or a re-entry is still available.
  Exhaust `max_roundtrip_rounds` and `max_phase_attempts` first, then record the
  surviving obligation. Degrading early is the laziest way to end a run.
- Never under-delegate. If the question implies several independent sub-questions,
  `LITERATURE` gets one sub-agent each; if it implies several claims, `EXECUTE`
  gets one builder/formalizer each, run in parallel. Fewer agents than the work
  needs is not efficiency, it is coverage you will not notice is missing.
- Never register a claim you then do not check, and never skip the Lean channel
  for a theorem claim. An unverified theorem is a claim nobody may trust.
- Never rely on `roundtrip.too_weak_probe` alone when a file carries more than one claim: it
  replicates only the **last** declaration. Build one replica per weak tactic per registered name
  locally, and attribute compiler errors by line range (`references/pitfalls.md`).
- A definition in a formal statement may not use `sorry`. If it does, the
  statement is vacuous and the whole formalization is worthless.
- Never close a phase gate without a recorded literature pass for that phase (`ar lit`), and at
  EXECUTE a *targeted* pass on the core non-trivial proof or computation (`ar lit --phase EXECUTE
  --claim <id>`). `ar gate --ok true` refuses (exit 2) without it, so "already covered" is never
  an unrecorded assumption: the first sweep could not know what the proof would raise.
- Never carry a positioning claim whose prior-art check predates the run. At `PAPER` the literature
  pass is not another broad sweep: it re-checks **each headline positioning claim** live and writes
  `review/POSITIONING-RECHECK.md`, first line `positioning re-checked <YYYY-MM-DD>`, then one line
  per claim naming what was searched and the verdict `still-novel` / `duplicated` / `weakened`
  (`ar lit --phase PAPER --file review/POSITIONING-RECHECK.md`), and the writer's positioning
  sentences must match those verdicts — a `duplicated` verdict changes the statement of the result,
  not only its related-work paragraph. The field moves: four 2026 neighbours appeared within twelve
  months of the first sweep, and a re-check four days after the previous one still found a new one
  (`references/pitfalls.md` item 61). A positioning claim is dated evidence, not an inherited one.
- Never close a phase gate before recording the dispatch the plan asks for. Every
  role `ar dispatch` plans for that phase needs an entry in `dispatch.jsonl`
  (`ar dispatch --record --role R`, with result `dispatched`, `blocked`, `inline`
  or `done`). Doing the work inline is allowed; leaving no record of that decision
  is not — the engine can plan a fan-out but cannot spawn, so the only shortcut it
  can still catch is a phase whose delegation was silently skipped. `ar gate --ok
  true` refuses (exit 2) until the planned roles are accounted for.
- Never register a theorem -- a statement to be proved -- as `numeric` or `identity` to
  avoid the formalizer. A proof target is `kind: formal` with a `lean` block, and
  `ar verify` refuses (exit 3) a `formal` claim that declares no Lean statement. A theorem
  that was never formalized is a theorem that was never checked
  (`references/pitfalls.md` 49).
- Never register a claim whose whole content is a **negative search**. `counterexample_search` is the
  falsification channel, not one of the six independent mathematical channels the battery counts
  (`INDEPENDENT` in `scripts/arlib/verify.py`), so a claim that declares no other channel stays
  `open` for ever — and an `open` claim blocks every terminal state the CLI can reach. The
  workflow's own remedy for a channel species declared too late ("record the evidence at run level
  and say so") leaves the claim open too, so the two honest routes are both dead ends and the run
  pays for a registration error with its terminal state. Declare the search on the positively
  stated claims it guards (`counterexample_search` on the claim), report its box and its counts in
  that claim's `gaps`, and do not give it a claim of its own. Demonstrated by run
  `2027-10-11-masa-exception-orbit`, which registered such a claim and landed `PARTIAL` with the
  criterion discharged; the engine half of the same defect is filed as an engine issue from that
  run.
- Never let a claim's prose claim more than its evidence. `kind` is a commitment about how
  the claim is verified, not a label: if the statement, the comment, the gaps or the LaTeX
  says "theorem", "is proved", "the proof", "formalized" or "for every n", the claim is
  `formal` and needs a `lean` block. `ar add-claim` refuses (exit 2) the mismatch at
  registration, `ar verify` refuses (exit 3) the battery over a claim whose prose is not
  matched by its measured strength, and `prose_vs_scope` fails it. A numerical instance of
  a theorem is not the theorem. On the ledger this was written from, 25 of 36 claims read
  as theorems and 12 of those were backed by a finite table
  (`references/pitfalls.md` 49, 52).
- Never close a gate by calling `Run.set_gate` (or any library function) from a script
  instead of `ar gate`. The prerequisites live on `Run`, so the direct call gets the same
  refusal -- but a wrapper written to "call the same API" is the pattern that bypassed every
  guard in a real run, its own docstring having claimed there was no CLI. If a script
  genuinely needs past them, `set_gate(..., scripted_reason="...")` is the one way, it must
  say why, and it is recorded in the failure archive and the heartbeat
  (`references/pitfalls.md` 48).
- Never retype the research question. `anchor.json` holds it, copied from `run.json`
  at `ar init`. `ar anchor` will not overwrite it, and `ar status` reports
  `the anchored question no longer matches run.json` if the two ever diverge — a
  retyped question is a paraphrase, and a paraphrase is the drift the anchor detects.
- Never write the criterion after the first claim is registered. `ar anchor` refuses
  it, and the refusal is the point: a criterion written after the claim set is a
  criterion fitted to what was proved.
- Never close `G7` by hand, and never treat it as a formality. It is derived from
  `anchor.json`, `ar gate --gate G7` refuses (exit 2), and it is satisfied only when
  every claim the discharge cites is `verified`. The one gate that ties the certified
  claims back to the question must not be closable by the part of the run it audits.
- Never let a discharge cite a claim that did not pass the battery, and never
  discharge on the writer's behalf. `ar anchor --met` is the orchestrator's step; the
  writer renders the result and does not certify it.

## Laziness audit

This section names the specific shortcuts the loop is built to refuse, so the
orchestrator knows what "least lazy" actually means and cannot drift into them.

| Shortcut | Why it is wrong | What blocks it |
|---|---|---|
| Mark every gate true after one dispatch | reaches `SOLVED` with no work behind it | `ar gate --ok true` requires `--evidence`; `ar status` shows the evidence (or its absence) |
| Verify without freezing the criteria | a builder can relax a criterion to flip a FAIL to PASS | `ar verify` refuses (exit 3) until a freeze exists |
| Move a criterion after the freeze | same, harder to notice | `ar dispatch --check` reports the move; `ar verify` refuses |
| Stop at `PARTIAL` to end the run early | hides un-repaired failures as "open problems" | repair round is re-entered until the cap; only the cap records an obligation |
| Register fewer claims than the question needs | un-checked parts of the answer are never claimed | `arl-scope-keeper` audits drift; the question is the spec for the claim set |
| Skip `LITERATURE` because "it's known" | a novelty claim that is actually a rediscovery | `arl-literature` is dispatched per sub-question; prior art is a logged finding |
| Skip the Lean channel for a theorem | a theorem claim with no kernel check is unverified | `lean*` channels are structural for `kind: formal` claims |
| Trust a sub-agent's "done" without the file | a report is a claim, not evidence | only a file plus its hash in `artifacts/provenance.jsonl` counts |
| Produce a mid-run summary and stop | the run ends on a prose boundary, not on a result | the continuous execution contract: only `ar finish` stops the loop |
| Close a phase gate with no literature pass | the run assumes prior art it never actually surveyed | `ar gate --ok true` requires the matching `ar lit` entry for that phase (exit 2); EXECUTE requires a targeted pass with `--claim` |
| Register a theorem as `numeric` to skip Lean | a proof claim that was never formalized looks verified on the numeric channels | the scope-keeper flags a proof registered as numeric; `ar verify` refuses (exit 3) a `formal` claim with no `lean` declaration |
| Close a phase gate with no dispatch record | the phase's delegation was skipped and the work done inline with nothing to show for the decision | `ar gate --ok true` refuses (exit 2) until every role the plan asks for that phase has a `dispatch.jsonl` entry — an explicit `--result inline` counts, silence does not |
| Prove something true and call it an answer | the claims can all be correct while the set of them answers a neighbouring question; no claim-level guard can see this, because the defect is in the *set* | `anchor.json` holds the question and the criterion written before the first claim; the freeze hashes them; `SOLVED` requires `G7`, which is satisfied only when the discharge cites claims that passed the battery |
| Narrow the criterion to fit what the claims show | the same move as relaxing a check, one level up, and it leaves every claim hash intact | the anchored criterion is inside the freeze's hash; `ar dispatch --check` reports `the anchored criterion was rewritten after the freeze` |
| Discharge the anchor with whatever is verified | it converts "we proved things" into "we answered the question" without anyone asserting the link | every cited claim must be `verified`; the deliverable prints the criterion and the cited claims side by side so a reader can disagree; the scope-keeper is briefed to ask whether the criterion itself drifted |
| Declare a proof claim `numeric` so it never reaches the formalizer | the claim's prose states a theorem, its checkable content is one instance, the three Lean channels `SKIP`, and one numeric channel is enough for `verified` | `ar add-claim` refuses (exit 2) a claim whose text asserts a proof while its kind is not `formal`; `ar verify` refuses (exit 3) the battery over the same mismatch, so a hand-written `claims.jsonl` cannot dodge it |
| Close gates from a wrapper instead of the CLI | a wrapper calls the library, so every CLI-side prerequisite is skipped and the gates read green with nothing behind them | the prerequisites live in `Run.check_gate_prerequisites`, called by `Run.set_gate`; a direct call raises `GateRefused` with the same text the CLI prints, and `cmd_gate` is a thin caller rather than a second implementation |
| Verify a great deal and call it a result | every claim can be true while the answer is still trivial, a special case, or a repackaging; no guard local to a claim can see it | the four substance sentences `S1`--`S4` in `anchor.json`, hashed with the freeze and printed beside the result |
| Choose the class after the method works and call it general | a class chosen for the method is not a scope, and the deliverable's quantifier then ranges over nothing | `S3` names the class and every hypothesis at `SCOPE`, before the freeze |
| Leave a named hypothesis unproved and report the theorem as proved | the reader cannot tell a theorem from a theorem-modulo-a-hypothesis, and the strength was declared rather than measured | `S3`'s grade is part of the anchored criterion, and the deliverable prints the grade inside the theorem's own sentence |
| Spend the budget on the battery before the result has been stated | the apparatus becomes the output: rows, censuses and audits accumulate while the question stays open | `S1`--`S4` are required at `SCOPE`, not at `PAPER` |

## The verification battery

Eleven channels: three structural, six independent mathematical, one falsification, one
fidelity check between the claim's own prose and its measured evidence.

A claim is `verified` only when **at least two of the three structural channels**
return `PASS` or `WAIVED`, and **at least one independent mathematical channel**
returns `PASS`. Three rules override that:

- Any `FAIL` in a structural or independent channel forces `failed`.
- A `FAIL` in `counterexample_search` forces `failed` on its own, because a
  counterexample refutes the claim regardless of what the other channels say.
- A `FAIL` in `prose_vs_scope` forces `failed`. It is the one channel that reads its
  siblings' verdicts, so it is named here rather than left to the structural rule, which
  would silently ignore it.

`SKIP` never counts as a pass, so a claim nothing could check stays `open`; the run
degrades to `PARTIAL` rather than reaching `SOLVED` by omission.

| Channel | Prevents | Mechanism |
|---|---|---|
| `determinism` | nondeterministic or fabricated results | two reruns must be byte-identical |
| `hardcode_scan` | output typed into the source | high-precision literals in output must not appear in the script |
| `probe_sensitivity` | no real computation | rerun with `AR_PROBE=1` must change the output |
| `lean_kernel` | fake proofs | `lake env lean` inside Mathlib; no `sorry`, no custom `axiom`, statement pinned |
| `lean_statement_fidelity` | silently weakened goals | anchors + back-translation vs original + weak-tactic probe |
| `lean_obligations` | giving up quietly | every error and `sorry` site listed; none may remain |
| `symbolic_identity` | wrong algebra | bounded worker process; ladder `combsimp` -> `powsimp` -> `doit` -> `simplify` on the declared domain |
| `independent_recompute` | wrong tables | closed form recomputed per row; lhs vs rhs compared on the table |
| `limits_special_cases` | wrong regime | declared limits and special cases evaluated symbolically |
| `counterexample_search` | false conjectures, and searches that cannot fire | reports the first counterexample **and exhibits its teeth** (`teeth`: false neighbours the same search *did* refute). No teeth -> `SKIP` unevidenced; an unrefuted tooth -> `FAIL` (`references/protocol.md`) |
| `prose_vs_scope` | a claim whose prose asserts more than its evidence | the claim's own text may not assert a proof below `symbolic` strength; waived by a `lean` block (`references/protocol.md`) |

## Declaring the symbolic domain

A symbolic identity is only decidable once its domain is known, so the domain is a
**required declaration, not an inference** -- `sympy.assumptions` with `free` variables and
one of `integer | nonnegative | positive | real | complex`. An undeclared variable stays a
plain symbol and is never silently upgraded, because a false statement about real arguments
must not be reported as a verified identity.

```json
"sympy": {"lhs": "...", "rhs": "...", "free": ["n"], "assumptions": {"n": "nonnegative"}}
```

- A `Sum`/`Product` bound with no declared domain is **refused up front** with an actionable
  `SKIP`, rather than attempted and abandoned on a timeout. Why sympy cannot decide it
  unconditionally is in `references/protocol.md`.
- The verdict is **conditional on the declared domain**: declaring `nonnegative` for a
  statement that only holds for `n >= 1` yields a PASS that is wrong at `n = 0`. The
  declaration is echoed into the evidence, and the numeric table and counterexample search
  stay independent channels.
- An undecided or killed decision is `SKIP`, never `FAIL`. An unfinished computation is
  evidence of nothing; the claim stays `open`.

## Anchoring the run to its question

The drift this addresses is not a defect in any claim. Each round can be correct, every
channel can pass, and the *set* of claims can still have become a neighbouring problem --
invisible to every guard that is local to a claim. Five pieces, one file:

- **`ar init` copies the question verbatim into `anchor.json`.** Nothing downstream retypes
  it and `ar anchor` will not overwrite it; if the copy and `run.json` diverge, `ar status`
  says `the anchored question no longer matches run.json` rather than picking a winner.
- **SCOPE writes the sharpened question, the criterion, and how strong an answer counts**,
  and the write is refused once a claim exists. A criterion written after the claim set is
  a criterion fitted to what was proved -- the one shape of criterion-editing the freeze
  cannot catch, because it happens before the freeze.
- **`--scope kernel|symbolic|finite` declares the strength of evidence the criterion
  demands.** The engine then *measures* what each claim's channels established
  (`kernel` = all three Lean channels passed, `symbolic` = an identity or limit was decided
  over the declared domain, `finite` = a finite grid was computed) and G7 refuses a
  discharge in which no cited claim reaches it. Measured, not declared: `kind` is written by
  the author and the prose can be reworded, so neither can be the input. `finite` is a
  legitimate scope for a question that is genuinely a finite question; what the ordering
  prevents is choosing it after seeing that the proofs did not come out. This is the check
  whose absence let a real run call a headline theorem `verified` on one numerical instance
  of it, with 27 of its 36 claims finite-grid and 32 with the Lean channels `SKIP`
  (`references/pitfalls.md` 50).
- **`G7` is satisfied only by a discharge.** `ar anchor --met --claims C1,C3 --how "..."`
  names the claims offered as the answer; every one must be `verified`, and at least one
  must reach the declared scope. `G7` is derived from the file on every read and
  `ar gate --gate G7` is refused, so the gate that ties the claims back to the question is
  not closable by the run it audits.

- **`S1`--`S4` belong in the same file, and they are the one piece the engine cannot yet
  carry.** The substance test above requires the four sentences in `anchor.json`; `ar anchor`
  has no flag for them, `arlib/anchor.py` writes only the sharpened question, the criterion,
  its scope and the discharge, and `state.py` decides `SOLVED` from channel verdicts alone ---
  so a run that follows the CLI exactly records **none** of them (measured: **0 of 381**
  `anchor.json` in one campaign, 2026-09-26). Until the engine has the slots, **the freeze file
  is the carrier** and the campaign checks them there. Filed as an engine issue. The guard
  belongs on the anchor object rather than on the CLI, for the same reason `G7` is derived from
  the file instead of settable: a guard a caller can step around by importing the library is
  not a guard.

What this buys, and what it does not: the engine checks that the cited claims passed the
battery, that at least one reaches the declared strength, that the criterion has not moved,
and that the question has not been retyped. It cannot check that those claims *imply* the
criterion -- that is a judgement. So the criterion, the strength it demanded, and each cited
claim's *measured* strength are printed in the deliverable as mandatory content, next to the
result, because the judgement has to be auditable by the only party who can make it.
`arl-scope-keeper` is dispatched against the same file during `REVIEW`, with the explicit
instruction to say when the criterion itself looks narrowed to fit the claims.

## Statement fidelity: the round-trip loop

The failure this targets: an LLM asked to formalize a theorem silently weakens
it until something compiles, producing a green file that proves a different,
usually trivial theorem.

The loop is three machine checks plus a bounded repair cycle:

1. **Anchors.** Numbers and identifiers from the original statement must appear
   in the Lean statement; forbidden ones must not. Numbers present in the
   original but absent from the formal statement are flagged as dropped
   constants.
2. **Weak-tactic probe.** The target theorem is replicated once per weak tactic
   in a single generated file and compiled once. Any replica that compiles means
   a weak tactic proved the statement, i.e. it is weaker than the original.
3. **Back-translation.** The Lean statement is translated back to natural
   language and compared with the original on quantifiers, range, constants,
   inequality direction, hypotheses and strictness. The verdict is recorded
   through `ar roundtrip`, and the numeric anchors of the two texts are compared
   mechanically.
4. **Repair cycle.** On failure, `roundtrip/<claim>/round_NN.md` is written with
   the exact instruction, and the loop re-formalizes. Bounded by
   `max_roundtrip_rounds`; on exhaustion the claim degrades to `PARTIAL` with the
   mismatch recorded, never to a silent pass.

The probe layout requirement: the target theorem must be the last declaration in
the file and must be proved in tactic mode (`:= by`). Imports, definitions and
auxiliary lemmas above it are preserved by the probe.

The formalizer's half -- the iteration loop against the Lean language server, and the retrieval
provenance it must record -- is specified in `agents/arl-formalizer.md`.

## Prerequisites

- Lean 4 with Mathlib, discoverable via `AR_LAKE` and `AR_MATHLIB`, or found
  automatically under `~/.elan/toolchains/*/bin/lake` and
  `~/WorkBuddy AI/*/lean/mathlib4`. Without Mathlib the Lean channels report
  SKIP and the run still completes on the numeric and symbolic channels.

  **Where to put it: not the system drive.** A toolchain plus a built Mathlib is 6-10 GB, and it
  grows during `lake build`; on Windows that must not be `C:`. Put `ELAN_HOME` and `mathlib4` on a
  data drive (`D:\lean\elan`, `D:\lean\mathlib4`) and point `AR_LAKE` / `AR_MATHLIB` at them --
  in Git Bash the same paths are `/d/lean/...`. Run directories (`--run`) go there too. Nothing large
  is ever copied into the workspace: the workspace holds the workflow and the record, which are
  text, and that is what keeps it clonable, diffable and shareable (`workflow/workspace.md`).

  **A `SKIP` here is a statement about the machine, not about the claim and not about the
  engine.** Three different things produce it and they have three different cures: no toolchain
  installed; a toolchain installed but Mathlib not built (`lake exe cache get`); or both present
  and the file simply not reachable. And a run may not take the cure into its own hands: 6–10 GB
  is the user's decision, not a step of a run. A machine whose `LOCAL.md` records that the
  toolchain is absent *on purpose* is a machine where the Lean channels are expected to `SKIP`,
  and "install Lean so the channel stops SKIPping" is refusing to read the record right.

  Cost, once it is present: the load dominates, not the file
  (`references/protocol.md`, "Lean verification granularity and cost"). The engine persists one
  compile per distinct file content per toolchain in the run's `lean/.compile-cache.jsonl`, so a
  repair round pays for what it changed rather than for what the run contains.
- `sympy` in the isolated interpreter. Without it the symbolic channels SKIP.
  The interpreter is `$AR_PYTHON`, else
  `~/.workbuddy-ai/binaries/python/envs/default/bin/python`, else `python3` on
  `PATH`. On a machine where `~/.workbuddy-ai/` and `~/.workbuddy/` both exist,
  only the former is searched and a miss falls through silently — check that the
  `SKIP` you are reading is about the mathematics and not about the interpreter.
- `pdflatex` for the `.tex` deliverable is optional; the `.tex` is written as
  pure ASCII and asserted by byte scan.

## MathAtlas bridge (optional, offline)

`mathatlas/` is a vendored snapshot of a separate project, reachable through `ar mathatlas profile`, `ar mathatlas retrieve`,
`ar mathatlas boundary` and `ar mathatlas selftest`. It sits **outside the phase machine**:
nothing in it is a verification channel, nothing contributes to a claim verdict, and no run
needs it to finish. Reach for it for a reading list or a share-boundary audit; otherwise
ignore it. Two rules: **never widen `mathatlas/share_manifest.json`** -- that allowlist is
the snapshot's governance -- and **never present ARL's policy as the snapshot's** (`ar
mathatlas boundary --scope run` audits under ARL's own policy, `arl_run_boundary_v1`). Do
not wire any of it into the battery. Exit codes, surfaces, provenance and the publishing
constraint are in `references/mathatlas.md`.

## Recording the run

The full contract is `workflow/ledgers.md`; this is the part a run must not get wrong.
Every agent records into the same workspace, so a week of runs can be read at once:

    runs/<run-id>/RECORD.md     the question verbatim, the criterion, the terminal state, the gates
    runs/<run-id>/ISSUES.md     every defect, with the false verdict it would have produced
    runs/<run-id>/OUTPUTS.md    every deliverable with its hash
    runs/registry.jsonl         append-only, one event per line
    issues/registry.jsonl       append-only, the issue ledger the weekly job clusters
    retro/<run-id>.md           the retrospective

Write them with `scripts/ledger.py`, which writes the per-run markdown, the registry
line and the index together so they cannot disagree. `$AL check` fails on a run
directory missing any of the three files, on a closed run with no retrospective, and on
an index that has drifted from the registry. A run's record is its own: never edit
another run's.

## The retrospective

After `ar finish` has fixed the terminal state, and in the same session as the run,
answer five questions over the run's own evidence -- what it established, where the
workflow cost time, what it got wrong and what false verdict that would have produced,
which layer each finding belongs to, and whether the amendment would have been right
*before* this run. Then land the workflow-layer amendments, append one line to
`retro/CHANGELOG.md`, and close the record. The procedure, including what makes an
amendment a change of the workflow rather than a change fitted to one question, is
`workflow/retrospective.md`.

## Weekly maintenance

The other half of the loop: a scheduled session reads a week of ledgers, clusters the
issues by cause, and lands the engine changes a single run may not. It runs the health
check before it reads anything, is read-only while a run is in flight, and requires a
new guard to be *demonstrated* -- fault injected, refusal observed, tree restored --
before it is landed. The contract is `workflow/maintenance.md`; the schedule belongs to
the host, not to this repository. A week in which nothing was found and nothing changed
is a valid outcome, and is recorded in the same place as any other week.

## Campaign tick

The third cadence, and the shortest: a **campaign** (many runs against one target,
`workflow/campaigns.md`) is supervised by a scheduled **tick** -- a read-only pass, roughly
hourly, that reads liveness off the disk, reports an ACTION LIST that is computed rather
than narrated, and writes one block to `retro/TICKS.md`. Its contract, including the bar for
changing it, is `workflow/tick.md`; the host prompt is `install/TICK-PROMPT.md`. A run
retrospects itself, a week of runs is reviewed at once, and the tick is what notices in
between that a lane died, a marker was never moved, or a citation resolves to nothing.

## Reference material

## Reference material

| file | what it is |
|---|---|
| `references/protocol.md` | phase and gate specification, claim schema, strategy ladder, the PRBench mapping, and Lean verification granularity and cost |
| `references/dispatch.md` | the orchestrator/sub-agent specification: dispatch table, delegation contract, effort scaling, the criteria freeze |
| `references/pitfalls.md` | defects found while building and testing this engine, each with the false verdict it would have produced; **the narrative of every rule stated in one line above** |
| `references/mathatlas.md` | the vendored `mathatlas/` snapshot: provenance, the allowlist rule, what the bridge refuses, the licensing constraint |
| `agents/` | the eight role definitions (markdown + YAML frontmatter), usable as-is or droppable into a runner's agents directory |
| `workflow/workspace.md` | the one-copy architecture, attaching an agent, fork detection |
| `workflow/ledgers.md` | the mandatory record: the three ledgers, and what `$AL check` refuses |
| `workflow/retrospective.md` | the post-run retrospective: when, who, the questions, the layer boundary |
| `workflow/maintenance.md` | the weekly review contract and the bar for each kind of change |
| `workflow/campaigns.md` | driving many questions at one target: the shape that works, the aim rule, host-crash discipline |
| `workflow/templates/` | the templates `scripts/ledger.py` fills in; edit them here, not in run directories |
| `scripts/check_docs.py` | asserts the channel set, gate list, CLI surface, documented layout, MathAtlas snapshot and generated agents agree with the implementation |
| `scripts/tests/` | the four suites covering the guards a doc check cannot (`test_anchor.py`, `test_delegation_gate.py`, `test_gate_guards.py`, `test_lean_path.py`) |
| `scripts/ledger.py` | the ledger tool: `open`, `record`, `issue`, `outputs`, `retro`, `close`, `index`, `check` |
| `scripts/check_shared.py` | does every agent's skills directory still point here, or has a copy forked? |
| `scripts/check_guards.py` | injects each fault the checks should catch, asserts the refusal, rolls the tree back |
| `WORKFLOW.md` | this file |
