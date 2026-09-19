---
name: autonomous-research-loop
description: Fully autonomous, non-interactive research loop for mathematics and mathematical physics. Takes a research question, then runs literature check, hypothesis generation, executed numerical/symbolic artifacts, Lean 4 + Mathlib formalization driven by the Lean language server (lemma retrieval by type and by meaning, goal and diagnostic inspection after every change, parallel tactic trials at one node, `lean_verify` on the named declaration), statement-fidelity round-trip repair, adversarial counterexample search and deliverable rendering, terminating in one of three states (SOLVED / PARTIAL / EXHAUSTED) without ever asking the user a question and without ever hanging. The orchestrator runs one uninterrupted loop and delegates every concrete task to eight role-scoped sub-agents (scoper, literature, hypothesist, artifact builder, formalizer, adversary, scope keeper, writer) dispatched in parallel where work is independent; every verdict stays with a deterministic engine; the criteria freeze is mandatory and `ar verify` refuses unless it was taken; every gate must be closed with cited evidence; and a sub-agent's report is never treated as evidence. Use when the user wants an unattended pipeline that goes from a question to a verified paper or a negative-result report, when a formalization keeps stalling because the needed lemma is absent from Mathlib, or when a long research run needs sub-agents without losing verification integrity. Triggers: autonomous research, automated paper, unattended pipeline, never ask me, run until solved, autoformalization, Lean formalization loop, statement fidelity, Mathlib gap, sub-agents for research, orchestrator dispatch, parallel proofs, 全自动科研, 自动出论文, 子agent, 不要问我, 一直做别停. The loop also refuses to verify a theorem (kind: formal) that declares no Lean statement, refuses to close a phase gate without a recorded literature pass for that phase, and refuses to close a phase gate without a recorded dispatch for the roles the plan asks for in that phase.
agent_created: true
version: 1.5.0
---

# Autonomous Research Loop

Turn one research question into a verified deliverable, unattended. The loop
never asks the user anything and never runs forever.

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

## The four hard guarantees, and how they are implemented

**It never asks.** Any point that would otherwise be a question becomes a
recorded entry in `decisions.md`: the question, the default assumption taken,
and the risk if the assumption is wrong. The loop proceeds on the assumption.
The ledger is a mandatory section of the deliverable, so the user audits the
assumptions afterwards instead of being interrupted during the run.

**It never hangs.** Three budgets plus a per-phase attempt cap. A phase may not
be re-entered more than `max_phase_attempts` times; when the cap is hit, the
blocked re-entry is recorded and the run is forced toward a terminal state. This
is the direct answer to the non-termination / death-spiral failure mode of
iterative-review architectures.

**It never hangs invisibly.** Bounds only help if a spent bound can be observed.
Every phase transition and every long-running step (Lean compile, script
execution, each claim in the battery) writes a flushed heartbeat to
`progress.log` before and after, with a duration and, where applicable, the
timeout that will fire. A `start` beat without a matching `done` is a wedged
step, stated as a fact rather than inferred from silence.

**It never takes shortcuts.** The loop does the full work for every claim the
question implies. It does not skip the literature pass — a broad survey before
every phase, and a targeted pass on the core non-trivial proof or computation the
moment it is known (the initial LITERATURE sweep is too coarse to have asked the
right sub-questions yet) — does not register fewer claims than the question
needs, does not omit the Lean formalization of a theorem claim, does not degrade
a result to PARTIAL without first exhausting every repair round, and does not wave
a gate through without evidence. Where a check can be relaxed to turn a FAIL into a
PASS, the engine refuses the result instead of trusting it. Laziness here is not a
style issue: a research deliverable that was reached by skipping steps is a
deliverable that is wrong, and the whole point of the battery is to make that
impossible to hide. The three shortcuts the engine now refuses outright: a phase gate
closed with no recorded literature pass for that phase (`ar gate --ok true` returns
exit 2), a phase gate closed with no recorded dispatch for the roles the plan asks
for in that phase (same exit 2 — doing the work inline is allowed, leaving no trace
of the decision is not), and a `formal` claim that declares no `lean` statement
(`ar verify` returns exit 3).

Terminal states are exactly three, and none of them is "asked the user":

| State | Condition | Deliverable |
|---|---|---|
| `SOLVED` | every claim verified, no gate unmet | `paper/paper.html` + `paper/paper.tex` |
| `PARTIAL` | some claims verified, some refuted or open | paper with an explicit open-problem section |
| `EXHAUSTED` | budget spent, or every candidate refuted | `paper/negative_result.md` |

## Layout

```
<run>/
  run.json                 phase, iteration, budgets, gate flags, terminal state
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
ar decision --run DIR --question Q --assumption A --risk R   # never ask; record
ar lit     --run DIR --phase P --scope S --question Q --file F [--claim ID] [--decision D]   # record a literature pass (broad survey, or targeted at EXECUTE)
ar dispatch --run DIR                     # plan sub-agent dispatches for this phase
ar dispatch --run DIR --freeze            # MANDATORY: hash the verification criteria before building artifacts
ar dispatch --run DIR --check             # has any criterion moved since the freeze?
ar dispatch --run DIR --record --role R --agent A   # append a dispatch to dispatch.jsonl
ar exec     --run DIR --script F --artifact ID [--probe]
ar add-claim --run DIR --json FILE
ar roundtrip --run DIR --claim ID --informal TEXT --verdict match|mismatch
ar verify   --run DIR                            # refuses (exit 3) unless the criteria were frozen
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

1. `ar init` with the user's question verbatim.
2. After `HYPOTHESIS` has registered the first claim, run `ar dispatch --freeze`
   **before** any artifact is built. `ar verify` refuses outright (exit 3) until a
   freeze exists, so this is not optional.
3. Loop until `ar finish` reports a terminal state:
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
4. `ar finish` fixes the terminal state. If it prints "no terminal condition reached
   yet", return to step 3.
5. `ar render`, then report the terminal state to the user in one short message.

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

And the structural guard that delegation makes necessary: **the criteria freeze, which
is now mandatory.** A builder that cannot make a check pass can edit the criterion
instead, and its own account would not say so. So `ar dispatch --freeze` hashes what
each claim says is checked — the columns, the closed form, the declared domain, the
limits, the counterexample search, the Lean statement and its anchors — together with
the engine modules that implement the criteria. `ar verify` then refuses (exit 3)
unless a freeze exists, or if any of the hashed criteria moved since the freeze. The
guard is no longer opt-in: an unfrozen run has nothing protecting its verdicts, so its
verdicts are not trustworthy. What is hashed is the criteria, never the results: the
battery rewrites verdicts into `claims.jsonl` on every run, so hashing that file would
fire on every legitimate run and be ignored within a day.

The full specification — the delegation contract, effort scaling, when *not* to
delegate, and the sources this layer was built from — is in
`references/dispatch.md`.

## Hard rules

- Never ask the user anything during a run. Record the assumption with
  `ar decision` and continue.
- Never put a number in a claim that was not produced by an executed artifact.
- Never leave `sorry` in a Lean file. A file with `sorry` compiles with exit
  code 0 in Lean 4.35, so the exit code alone proves nothing.
- Never weaken a formal statement so that it compiles. Write the missing
  definition or lemma instead; the strategy ladder in `references/protocol.md`
  spells out the order, and the formalizer works it with the Lean language
  server — `lean_loogle`/`lean_leansearch`/`lean_hammer_premise` to retrieve a
  lemma by shape or meaning before writing its name, `lean_goal` and
  `lean_diagnostic_messages` after each single change,
  `lean_multi_attempt` to trial several tactics at one node at once, and
  `lean_verify` on the named declaration as the backstop. A lemma name recalled
  from training data is not a retrieval; a `lake env lean` exit code of 0 is not
  a proof.
- Never edit a verification criterion to make a check pass. If a check fails,
  state whether the mathematics or the criterion is wrong.
- Never let a sub-agent write a verdict, edit `claims.jsonl`, or edit the engine.
  Judgement is a program's job here, and a sub-agent's report is a claim about the
  work rather than evidence of it.
- Never dispatch the adversary as the builder. Independence of the counterexample
  search is architectural, not a matter of good intentions.
- Never render before `ar finish`. A deliverable is a function of the terminal
  state.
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
- A definition in a formal statement may not use `sorry`. If it does, the
  statement is vacuous and the whole formalization is worthless.
- Never close a phase gate without a recorded literature pass for that phase.
  Before each phase the loop runs a literature sweep and writes an artifact under
  `review/`, recorded with `ar lit`; the EXECUTE gate additionally requires a
  *targeted* pass on the core non-trivial proof or computation (`ar lit --phase
  EXECUTE --claim <id>`). `ar gate --ok true` refuses (exit 2) without the
  matching pass, so "the literature is already covered" is never an unrecorded
  assumption — the initial LITERATURE sweep was broad and did not yet know the
  concrete sub-questions the proof would raise.
- Never close a phase gate before recording the dispatch the plan asks for. Every
  role `ar dispatch` plans for that phase needs an entry in `dispatch.jsonl`
  (`ar dispatch --record --role R`, with result `dispatched`, `blocked`, `inline`
  or `done`). Doing the work inline is allowed; leaving no record of that decision
  is not — the engine can plan a fan-out but cannot spawn, so the only shortcut it
  can still catch is a phase whose delegation was silently skipped. `ar gate --ok
  true` refuses (exit 2) until the planned roles are accounted for.
- Never register a theorem — a statement to be proved — as `numeric` or
  `identity` to avoid the formalizer. A proof target is `kind: formal` with a
  `lean` block, and `ar verify` refuses (exit 3) a `formal` claim that declares
  no Lean statement. A theorem that was never formalized is a theorem that was
  never checked.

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

## The verification battery

Ten channels: three structural, six independent mathematical, one falsification.

A claim is `verified` only when **at least two of the three structural channels**
return `PASS` or `WAIVED`, and **at least one independent mathematical channel**
returns `PASS`. Two rules override that:

- Any `FAIL` in a structural or independent channel forces `failed`.
- A `FAIL` in `counterexample_search` forces `failed` on its own, because a
  counterexample refutes the claim regardless of what the other channels say.

`SKIP` never counts as a pass. So a claim whose only available channels `SKIP`
stays `open`, and the run cannot reach `SOLVED` by omission — it degrades to
`PARTIAL`. This is the guard against reporting a result that nothing actually
checked.

Structural channels only run when the claim declares a `script`; a purely formal
claim has no numbers to check for fabrication and is judged on the independent
channels alone.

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
| `counterexample_search` | false conjectures | an executed search that reports the first counterexample |

## Declaring the symbolic domain

A symbolic identity is only decidable once the domain is known. sympy cannot
evaluate `Sum(binomial(n,k)**2,(k,0,n))` unconditionally with an unsigned `n`; it
returns a `Piecewise` whose fallback branch still contains the sum, and
escalating over that expression does not terminate. The same identity decides in
under 0.3s once `n` is declared nonnegative.

So the domain is a required declaration, not an inference:

```json
"sympy": {
  "lhs": "Sum(binomial(n,k)**2,(k,0,n))",
  "rhs": "binomial(2*n,n)",
  "free": ["n"],
  "assumptions": {"n": "nonnegative"}
}
```

Accepted kinds: `integer`, `nonnegative`, `positive`, `real`, `complex`. An
undeclared variable stays a plain symbol and is never silently upgraded -- a
false statement about real arguments must not be reported as a verified
identity.

Two consequences, both deliberate:

- **A `Sum`/`Product` bound with no declared domain is refused up front** with an
  actionable SKIP, rather than being attempted and abandoned on the timeout.
- **The verdict is conditional on the declared domain.** Declaring
  `nonnegative` when the statement only holds for `n >= 1` yields a symbolic
  PASS that is wrong at `n = 0`. The declaration is echoed into the evidence, and
  the numeric table and counterexample search remain independent channels.

An undecided or killed decision is `SKIP`, never `FAIL`. An unfinished
computation is evidence of nothing; the claim stays `open`.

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

How the formalizer does its half is specified in `agents/arl-formalizer.md`: a
mandatory iteration loop against the Lean language server — retrieve the lemma by
shape or meaning before writing its name, change one thing per compile and read
`lean_goal` / `lean_diagnostic_messages`, trial several tactics at one node in one
`lean_multi_attempt` call, keep a failed-strategy memory, and confirm the *named*
declaration with `lean_verify` — plus an output contract that requires the retrieval
provenance and the failed strategies. The loop is machine-checked either way: the
weak-tactic probe catches a weakened statement. What the iteration loop buys is that
the repair round is not spent on a defect retrieval would have avoided, and the
formalizer's turn budget goes into mathematics instead of name-not-found errors.

## Prerequisites

- Lean 4 with Mathlib, discoverable via `AR_LAKE` and `AR_MATHLIB`, or found
  automatically under `~/.elan/toolchains/*/bin/lake` and
  `~/WorkBuddy AI/*/lean/mathlib4`. Without Mathlib the Lean channels report
  SKIP and the run still completes on the numeric and symbolic channels.
- `sympy` in the isolated interpreter. Without it the symbolic channels SKIP.
  The interpreter is `$AR_PYTHON`, else
  `~/.workbuddy-ai/binaries/python/envs/default/bin/python`, else `python3` on
  `PATH`. On a machine where `~/.workbuddy-ai/` and `~/.workbuddy/` both exist,
  only the former is searched and a miss falls through silently — check that the
  `SKIP` you are reading is about the mathematics and not about the interpreter.
- `pdflatex` for the `.tex` deliverable is optional; the `.tex` is written as
  pure ASCII and asserted by byte scan.

## MathAtlas bridge (optional, offline)

`mathatlas/` is a source snapshot of a separate research-assistance project,
reachable through `ar mathatlas`. It sits outside the phase machine: nothing here
is a verification channel, nothing contributes to a claim verdict, and no run
needs it in order to finish. Reach for it when a run wants a reading list or a
share-boundary audit; otherwise ignore it.

| Surface | Phase it serves | Purpose |
|---|---|---|
| `ar mathatlas profile` | SCOPE | Validate the declarative institution profiles |
| `ar mathatlas retrieve` | LITERATURE | Deterministic BM25 retrieval over a pluggable JSONL corpus |
| `ar mathatlas boundary` | after PAPER | Share-boundary audit, of the snapshot or of a run tree with `--scope run` |
| `ar mathatlas selftest` | any time | The snapshot's manifest check plus its own synthetic suite |

Exit codes are 0 pass, 1 fail, 2 `REFUSED` and 4 `SKIP`. `REFUSED` means a
precondition for a trustworthy verdict is unmet; `SKIP` means the question is
empty or undecidable here. Neither is a pass, and both are ordinary on this
machine: `ar mathatlas profile` exits 2 because the snapshot's validator pins its
own runtime before a profile verdict may be relied on, and `ar mathatlas retrieve`
exits 4 for a query the ASCII tokenizer reduces to no terms -- which is what any
Chinese query does. Read the stated reason rather than the code.

Two rules protect the thing worth protecting:

- **Never widen `mathatlas/share_manifest.json`.** That allowlist is the
  snapshot's governance. A file the loop wants and the manifest omits needs the
  author's agreement, not a new line of JSON.
- **Never present ARL's policy as the snapshot's.** `ar mathatlas boundary
  --scope run` audits a run tree under ARL's own policy, named `arl_run_boundary_v1`
  in its output. It reuses the snapshot's credential patterns and path rules but
  not its extension list, because a run tree carries evidence formats that a
  source tree does not.

Do not wire any of this into the battery, and do not route generation or blind
judging through it: those need models and two independent human reviewers, and
the loop's guarantees are worth more than the feature. `references/mathatlas.md`
holds the provenance, the publishing constraint on the snapshot, and the platform
workaround for the snapshot's symlink-averse temporary-directory guard.

## Reference material

- `references/protocol.md` — phase and gate specification, claim schema,
  strategy ladder, and the mapping from the PRBench failure taxonomy to
  individual channels.
- `references/dispatch.md` — the orchestrator/sub-agent specification: the dispatch
  table, the delegation contract, effort scaling, the criteria freeze, when *not* to
  delegate, and the sources this layer was built from.
- `agents/` — the eight role definitions, in markdown with YAML frontmatter
  (`name`, `description`, `tools`, `model`). Usable as-is, or droppable into a
  sub-agent runner's own agents directory.
- `references/pitfalls.md` — defects found while building and testing this
  engine, each with the false verdict it would have produced.
- `references/mathatlas.md` — the vendored `mathatlas/` snapshot: provenance and
  how to reproduce its verification, the governance rule for its allowlist, what
  the bridge deliberately refuses to do, the licensing constraint on publishing
  the snapshot, and the macOS temp-directory defect it works around.
- `scripts/check_docs.py` — asserts that the channel set, the CLI surface, the
  documented run layout, the vendored MathAtlas snapshot and the generated
  `agents/*.md` all agree with the implementation, in both directions. Run it
  after changing any of them; its own failure modes are recorded as pitfalls
  item 16.
