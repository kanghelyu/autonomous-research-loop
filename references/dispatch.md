# Dispatch: the orchestrator and its sub-agents

This is an execution reference. Planning and skill maintenance do not start this phase machine.
Current user scope controls execution. A bounded route may return before `ar finish`; preserve
its honest unfinished state and refill independent work. Full-plan voluntary closeout follows
`references/autonomous-execution.md`, not a route budget or dependency blockage. SKILL.md routes modes.

Read workflow/runtime.md and the actual worker role before delegation. Bind the current
task and consumed plan slice; the worker records its own current acknowledgment through
scripts/task_guard.py before heavy commands (schema: references/task-guard.md).
The orchestrator plans and integrates; workers return bounded owned evidence. Use separate
contexts for independent implications/review, not overlapping copies of the same assignment.

---

## 1. The line that must not move

The engine owns **machine verdicts**: channel aggregation, evidence bindings and recorded gate
results. `ar verify` writes those verdicts; agents must not forge, overwrite or promote them.

Mathematical correctness, statement fidelity and physical relevance still need reasoned, preferably
independent assessments. Agents may and must report an error, counterexample, proof gap or unsupported
interpretation even when all machine checks pass. A signed assessment cites its scope and evidence;
it is not a replacement for a machine gate, and a machine gate is not a scientific truth oracle.

`VERIFY` dispatches nobody because its battery is a program. Independent semantic and physical
assessment belongs to the authorized proof/review work; the producer cannot be its own attacker.

## 2. The dispatch table

| Phase | Gate | Role | Fan-out | Why this is delegated |
|---|---|---|---|---|
| SCOPE | G0 | `arl-scoper` | 1 | the sharpening is long-form reasoning; it does not need the run's history |
| LITERATURE | G1 | `arl-literature` | 3 (one per independent sub-question) | breadth-first search is the case multi-agent is actually good at |
| HYPOTHESIS | G2 | `arl-hypothesist` | 1 | claim specification is one coherent act; splitting it fragments the criteria |
| EXECUTE | G3 | `arl-literature` (targeted) | one per core non-trivial claim | the core proof/computation pass: runs *before* the builder/formalizer for that claim |
| EXECUTE | G3 | `arl-artifact-builder` | one per numeric claim, capped | each claim's debugging output is high-volume and belongs in its own window |
| EXECUTE | G3 | `arl-formalizer` | one per formal claim, capped | Lean error output is the single largest context consumer in the whole loop |
| VERIFY | G4 | — | 0 | the battery is `ar verify`; see §1 |
| REVIEW | G5 | `arl-adversary` | 1 | the counterexample search must be independent of the artifact |
| REVIEW | G5 | `arl-scope-keeper` | 1 | the drift check must be independent of the round it audits |
| PAPER | G6 | `arl-writer` | 1 | long-form writing, isolated from the machinery |

`ar dispatch --run DIR` prints this plan for the current phase, including the
delegation message for each role. `ar dispatch --run DIR --record --role NAME`
appends to `dispatch.jsonl`, which is how a run that used six sub-agents stays
distinguishable from one that used none.

## 3. The delegation contract

For authorized campaign execution, the brief must include the selected route card from the
current plan, its current evidence, source tools, exact first missing implication and fallback.
The card is the default method; a worker may change methods on a documented scientific obstacle,
but cannot silently change the question or promote a restricted result to the original goal.
A short step-specific instantiation replaces repeated project-wide replanning.

Context inheritance differs by host. Make every brief self-contained: do not assume a worker
received the conversation, current criteria, evidence or tool capabilities. Discover the actual
host tools and inheritance mode. Five parts are required:

1. **Objective** — what to produce, with the run's question verbatim.
2. **Output format** — what comes back, and in what shape. Prefer *write a file,
   return a reference*: a sub-agent that returns its whole table through the
   conversation pays to copy it into the one context that should stay small.
3. **Tools and sources** — which files it may write, which it must read.
4. **Boundaries** — what it may **not** touch, and the turn budget. Without explicit
   boundaries sub-agents duplicate each other's work and leave gaps that nobody
   notices, because each of them believed the other had it.
5. **The role note** — the per-role constraint that does not fit the four headings
   above: the literature instance's "one pass per core claim, and this is the command
   that records it"; the formalizer's actual available Lean/LSP tools and required evidence.
   A note that exists only in `ar dispatch --json` is a note no delegate ever reads,
   so `delegation_message` now wraps it into the brief itself. A capability present in
   a role's tool list and absent from its brief is a capability the delegate will not
   use — see `pitfalls.md` item 46.

Include these worker boundaries in each brief; prompt text does not enforce tool permissions:

- **Resolve routine choices within the brief.** Send consequential ambiguity or unavailable
  capability to the coordinator in an owned decision receipt; continue independent authorized
  work. Honor the current user's no-question mandate where applicable. Do not claim the host
  removed a question tool unless its actual toolset proves that. Shared appends require a lock.
- **Never relax a criterion.** See §5.

The brief also binds the one shared research-record path and a unique round_id. Every
worker writes its full bounded contribution there, then returns the committed entry ID/hash.
Older role-specific report/Markdown paths do not override workflow/ledgers.md. No private
narrative Markdown is created; raw code/data and machine artifacts retain exclusive roots.

## 4. Scale to the useful ready frontier

Read `workflow/parallelism.md` for DAG and joint-resource admission. Split genuinely independent
implications/interfaces, not overlapping copies of the entire question. Fill useful host slots,
including concurrent Lean-heavy agents when resources fit; keep independent review available.
For computational workers read `references/gpu-compute.md`. CPU envelopes retain
cpu_threads/memory_gib/agent_slots. A GPU envelope additionally sets compute_route to
GPU_PILOT or GPU_READY and resources.gpu to device_uuid, lease_id, vram_gib,
headroom_gib, backend, dtype and batch_size. GPU values are validated in the brief,
but actual readiness, current source pins and lease ownership still need host receipts.
BLOCKED_BACKEND is a plan disposition, not a launchable task. The Linux gpu_job helper
can acquire the coordinator's device lock for an admitted command; it is not an agent
launcher or a replacement for host CPU/RAM admission.

`AR_MAX_SUBAGENTS` (engine default 6) requests a per-role fan-out. It neither grants host slots
nor enforces an aggregate across builder/formalizer roles, runs or nested agents. The host
coordinator admits the aggregate under its actual cap and joint local resource budget. Increase
the request for a larger capable host rather than treating 6 as an optimal research width.

## 5. The criteria freeze

This is the structural guard, and it exists because of a specific hazard that
delegation introduces.

The engine's central rule is *never relax a criterion to make a check pass*. In the
single-agent loop that rule is a discipline. With sub-agents it is a **trust
problem**: a builder that cannot make a check pass can instead edit the claim's
closed form, and nothing in the report would say so. A sub-agent's own account of
what it did is not evidence about what it did.

So the criteria are hashed:

    ar dispatch --run DIR --freeze     # hash the criteria; do this once, early
    ar dispatch --run DIR --check      # has anything moved?
    ar verify    --run DIR             # refuses (exit 3) if anything moved

What is hashed is the **projection of each claim that says what is checked** — the
columns, the closed form, the declared domain, the limits, the counterexample search,
the Lean statement and its anchors, **and the claim's own `statement` and `latex`** —
together with the anchored criterion in `anchor.json` and the engine modules that
implement the criteria.

Two additions were made after the fact, each because the projection was answering a
narrower question than it claimed to:

- **`statement` and `latex`.** A criterion is two things at once, what is checked and
  what it is claimed to establish. Freezing only the machine-checked fields left the
  second half open: a `numeric` claim's prose could be reworded after the freeze
  without moving a single hashed byte, so a check that established one thing could be
  described as establishing another.
- **The anchor.** The claim hashes stop a builder from relaxing what is checked. They
  do nothing about the same move one level up — narrowing the run's own success
  criterion — which had no guard at all, because the criterion was not an artifact
  until v1.6.0. `ar dispatch --check` now reports
  `the anchored criterion was rewritten after the freeze`, and because the anchor has
  to be written before the first claim and the freeze comes after it, the ordering is
  forced rather than merely recommended.

What is *not* hashed is `claims.jsonl` as a file. The battery rewrites verdicts into
it on every run, so hashing the file would fire on every legitimate run and be
ignored within a day. Freeze the criteria, never the results. The anchor follows the
same rule: `met` — the discharge, and the claim ids it cites — sits deliberately
outside the frozen projection, because the discharge is a statement *about* the
criterion and has to stay writable after the freeze. It is kept honest by the check
instead: every cited claim must exist and must be `verified`.

The freeze is now **mandatory**, not opt-in. `ar verify` refuses (exit 3) unless a
freeze exists, because an unfrozen run has nothing anchoring its criteria and its
verdicts are not trustworthy. The one exception is the deterministic smoke-test
fixtures (`ar run`), which exercise the unfrozen path on purpose and pass
`--no-require-freeze`. This is an engine execution requirement, not a prerequisite for planning or a retrospective audit.
An existing result without this freeze may be audited on its actual evidence; do not fabricate
a pre-outcome record or describe such an audit as prospective preregistration.

## 6. What the sources say, and what was taken from where

Surveyed while building this layer. The numbers and harness formats below are historical
source observations, not the current host's slot quota, tool allowlist or context inheritance.

| Source | Taken | Left |
|---|---|---|
| **Anthropic, *How we built our multi-agent research system* (2025)** — orchestrator-worker: a lead agent spawns 3–5 sub-agents in parallel with separate context windows; sub-agents are "intelligent filters" that compress; a CitationAgent runs after the loop | the orchestrator-worker shape; separate context windows; the four-part delegation; effort scaling; parallel fan-out; *write artifacts to a filesystem and return references*; the failure list | web-search-specific heuristics; the synchronous-execution discussion |
| **SakanaAI, The AI Scientist v1/v2** — v1: idea → novelty check → experiment → write-up → automated review → improvement. v2: *progressive agentic tree search guided by an experiment manager agent*; a failing node is marked buggy and triggers a debug branch | the experiment-manager pattern (one agent guides, workers execute); the buggy-node debug branch as a first-class path; the automated-review loop as a *separate* role | the template-based experiment harness; the ML-specific scoring |
| **Agent Laboratory (Schmidgall et al.)** — three phases (literature review / experimentation / report writing) with role-specialised agents; separate `mlesolver` and `papersolver`; checkpointed state | phase-aligned role separation; separate solvers per work type (the reason this skill splits `arl-artifact-builder` from `arl-formalizer`); checkpointing | the co-pilot mode (this loop never asks) |
| **CrewAI, hierarchical process** — a `manager_llm` or `manager_agent` coordinates, delegates and validates; *delegation is disabled by default to give users explicit control*; `max_iter`, rate limits | explicit delegation control — `plan()` prints a request rather than spawning; bounded worker routes | its manager implementation; the host coordinator may perform useful disjoint work |
| **Claude Code sub-agents** — markdown + YAML frontmatter; `name`, `description`, `tools`, `model`, `maxTurns`; **fresh isolated context, no conversation history**; the description drives routing; nesting depth 3; concurrency 20; sub-agent output is scanned for instruction-shaped patterns | the file format in `agents/` (droppable into `~/.claude/agents/`); the fresh-context rule that forces the brief to be complete; `maxTurns` → the per-role turn budget; the routing-by-description discipline | the harness's per-call tool allowlist, which is not available here — see §7 |

Two things in the sources that this layer does **not** copy, deliberately:

- **A third model as manager.** The orchestrator here is the host agent in the main
  conversation. Adding an LLM manager would put a model between the run state and the
  gates. Machine records and independent scientific assessments remain distinct.
- **Sub-agents writing machine verdicts.** The engine owns those records. Independent mathematical
  and physical judgments remain necessary and must be reported with their evidence.

## 7. Failure modes of the delegated loop

Each of these has a source, and each is answered by something concrete here.

| Failure | Source | Answer here |
|---|---|---|
| Duplicated work; gaps nobody owns | Anthropic: one sub-agent explored the 2021 chip crisis while two others duplicated 2025 supply chains | the brief names the slice and the boundaries; `arl-literature` must report a cross-slice finding in one line and not chase it |
| Fifty workers for one question | Anthropic: "spawning 50 subagents for simple queries" | scaled fan-out, capped at `AR_MAX_SUBAGENTS`, printed before anything is spawned |
| Self-review presented as independent search | not in the sources; it is specific to verification | `arl-adversary` carries an `independence` field: it must not be the builder of the artifact it attacks |
| A criterion relaxed to make a check pass | the engine's own central rule, made worse by delegation | the criteria freeze; `ar verify` refuses with exit 3 and names the claim |
| A sub-agent report read as evidence | Claude Code scans sub-agent output for instruction-shaped text, i.e. treats it as untrusted | a report is a claim about the work; evidence is a file plus a hash in `artifacts/provenance.jsonl`. Nothing else enters a verdict |
| Context grows through the conversation anyway | Anthropic: "game of telephone"; sub-agent outputs to a filesystem | sub-agents write files and return references; the ledger records who wrote what |
| The round drifts off the unmet gate | not in the sources; it is what an external audit found in this project | `arl-scope-keeper`, read-only, fresh context, one question, required contradiction check |
| A turn cap silently truncating work | Claude Code: `maxTurns` returns output "marked as partial" | every role has a turn budget and must return "this is partial" rather than a summary that reads as complete |

## 8. When not to use sub-agents

Delegation is not free. Three cases where the orchestrator should do the work inline:

1. **The phase needs the run's history.** Anything that must read `decisions.md` and
   the phase state together is cheaper inline than briefed.
2. **The task is one tool call.** Dispatching an agent to run `ar verify` costs more
   context than the command's output.
3. **No stable interface separates the work.** First specify the missing input/output contract;
   then parallelize meaningful siblings. Host support for worker messaging and steering differs;
   use available tools rather than assume workers cannot be steered.

The published guidance is a cost multiple, not a preference: agents use roughly 4×
the tokens of a chat, and multi-agent systems roughly 15×. Multi-agent is worth it
where the work genuinely divides and the value of the answer is high. A loop that
delegates because delegation is available is a loop that pays 15× for nothing.

## 9. Parallel dispatch

The phase ordering below applies within each engine run. Independent runs pipeline asynchronously;
claim siblings and alternative routes overlap where receipts and exclusive writes permit it.
The engine still verifies its complete frozen artifact set; a local receipt does not skip a gate.
Refill completed slots instead of waiting for the whole wave; candidate-dependent preparation
remains conditional until its prerequisite is accepted. See `workflow/parallelism.md`.

Independent sub-agents are spawned together, not sequentially. The orchestrator does
not wait for one builder to finish before starting the next. The only wait points are
explicit dependencies:

- `ar dispatch --freeze` must run after claims are registered and before artifacts are
  built, so it blocks between `HYPOTHESIS` and `EXECUTE`.
- `ar verify` must run after every artifact it checks is written, so it blocks after
  `EXECUTE`.
- A repair round must run after `ar verify` reports a FAIL, so it blocks after
  `VERIFY`.
- `arl-adversary` must not be the same instance as the builder of the artifact it
  attacks; independence is a dependency on role identity, not on timing.

Within `EXECUTE`, one `arl-artifact-builder` per numeric claim and one `arl-formalizer`
per formal claim are dispatched in parallel. Their outputs are disjoint files, so they
do not conflict. The orchestrator records each dispatch as it returns, but it does not
summarise between dispatches.

## 10. Operating procedure with dispatch

    ar init      --run DIR --question "..."        # create the run
    ar dispatch   --run DIR                        # the plan and the delegation messages
    # ... spawn each role as a sub-agent in parallel where independent ...
    ar dispatch   --run DIR --record --role arl-adversary --agent adv-1
    # ... record EVERY role the plan asks for; an inline decision is recorded too ...
    ar dispatch   --run DIR --freeze               # MANDATORY: after first claims, before artifacts
    # ... loop: EXECUTE (parallel builders) -> VERIFY -> repair if FAIL -> re-verify ...
    ar dispatch   --run DIR --check                # before every battery run; refuses if criteria moved
    ar verify     --run DIR                        # refuses (exit 3) unless frozen and unchanged
    ar gate       --run DIR --gate GX --ok true --evidence "<file or claim>"
                                                   # refuses (exit 2) without the phase's literature pass
                                                   # AND a recorded dispatch for every planned role
    ar phase      --run DIR --to NEXT
    ar finish     --run DIR                        # close a completed execution; preserve unfinished state on scope/budget change

The freeze goes **after** the first claims are registered and before any artifact is
built. Freezing an empty ledger hashes nothing and protects nothing; freezing after
the artifacts exist is too late to be worth anything. Because the freeze is now
mandatory, `ar verify` will not run without it — so freezing is a step in the loop,
not a nice-to-have.

## 11. Iterative literature passes

One LITERATURE sweep at the start is not enough, and the loop is built to refuse to
pretend it is. The rationale is mechanical, not stylistic:

- The first sweep (the `LITERATURE` phase) is **broad by necessity**. It is run
  before the claims exist, so it has no concrete sub-questions to aim at. It can say
  "this identity is classical" or "this is open," but it cannot have surveyed the
  specific techniques a *proof* will need.
- The non-trivial proof or computation is only understood **while doing it**. The
  lemma that the formalization actually leans on, the prior art for the exact
  combinatorial identity, the known Mathlib gaps for the definition — these become
  concrete only once the claim is being built. A literature pass aimed at them cannot
  have happened earlier, so it must happen when it becomes possible.

So literature research is **recursive**, not one-shot:

1. **A broad survey before every phase.** Each phase gate (G0, G1, G2, G3, G5, G6)
   may be closed only after a literature pass for that phase is recorded. The pass is
   a file under `review/` plus a `literature.jsonl` entry (`ar lit --phase <PHASE>
   --scope ... --question ... --file review/<f>`). A gate closed without the matching
   pass is refused (`ar gate --ok true` returns exit 2) — the same refusal class as
   the missing-evidence gate.
2. **A targeted pass at EXECUTE for the core non-trivial proof/computation.**
   Because the initial sweep could not have aimed at it, the entry into EXECUTE
   requires a *targeted* pass for the specific claim (`ar lit --phase EXECUTE
   --claim <id> --file review/<f>`). The EXECUTE gate (G3) will not close without
   it. This is the step that the "I already read the literature" instinct skips, and
   it is the one that matters most: it is where the proof-technique prior art is
   actually gathered.

`arl-literature` is therefore dispatched in two shapes: once per independent
sub-question in `LITERATURE`, and once per core non-trivial claim in `EXECUTE`
(targeted). In both, it writes under `review/` and the orchestrator records the pass
with `ar lit`. The artifact file must exist on disk when `ar lit` is called: a
report is a claim about the literature, not evidence of having read it.

The engine checks recorded pass prerequisites, not whether a human or model actually read
and understood every source. A recorded literature file still needs applicability and source
evidence; a passing gate alone cannot establish a genuine survey or scientific correctness.

## 12. The delegation gate

The engine **plans** a fan-out; it does not **spawn**. `ar dispatch` prints the plan
and the delegation messages and returns. The host agent is the thing that spawns. That
split is deliberate (see §6: delegation is off by default, and the orchestrator is the
host agent rather than a third model), but it leaves one shortcut the engine could
otherwise not see: an orchestrator that **skips the delegation entirely**, does the
work inline, and closes the gate — leaving a run that used zero sub-agents
indistinguishable from one that used six.

So `ar gate --ok true` requires, in addition to the evidence and the literature pass,
that every role `plan()` asks for in that phase has an entry in `dispatch.jsonl` for
that phase. Any result satisfies it — `dispatched`, `blocked`, `inline`, or `done`:

    ar dispatch --run DIR --record --role arl-artifact-builder --agent b-2
    ar dispatch --run DIR --record --role arl-scoper --result inline --note "one-line restatement; no fresh context needed"

The property this enforces is *accountability, not parallelism*: doing the work inline
is permitted, but it must be a recorded decision rather than silence. Parallelism
itself stays a host discipline (§9) — the engine cannot observe whether two sub-agents
actually ran concurrently, and a spawner inside the engine would make every verdict
depend on the spawning environment, which is exactly what the fixtures and
`check_docs.py` exist to keep out.

Two details:

- **Phase-scoped.** Only entries recorded *in the gate's phase* count. A role
  dispatched in `LITERATURE` does not satisfy `G3`.
- **Literature is exempt.** `arl-literature` is planned for `LITERATURE` and
  `EXECUTE`, but its work is already certified by the stronger `literature.jsonl`
  ledger (§11), so the gate does not also demand a dispatch line for it. Demanding two
  records for one act is redundant bookkeeping, and redundant bookkeeping is what
  trains a user to look for a way around the gate.

`VERIFY` (`G4`) dispatches nobody (§1) and has neither prerequisite: it is a program,
not a research phase.
