# Autonomous research loop

ARL supports mathematical and mathematical-physics research from a declared question to
source-bound evidence, independent review and a manuscript. The user's current request
selects planning, audit, execution or skill maintenance. Installation alone starts no research.
Read [SKILL.md](SKILL.md) for mode selection and the policy routing map. Version metadata
lives there; scientific progress and receiver adoption require separate receipts.

## Research skill suite

The repository root is the `autonomous-research-loop` engine. The companion research skills live
under `skills/`; each is standalone, with its own `SKILL.md`, references and scripts. Install one by
copying `skills/<name>/` into your agent's skills directory, or by pointing the skills directory at
`skills/`.

| skill | use |
|---|---|
| `arl-critical-audit` | environment preflight, audit gates and read-only corpus measurement for an ARL run |
| `arl-window-watchdog` | decide whether a self-driving IDE window is genuinely working and take over if not |
| `computation-audit` | design, run or audit a computation that supports a research claim, with provenance |
| `exact-rational-instrument` | exact-arithmetic verdicts over a declared finite or rational domain |
| `lean-kernel-evidence` | verify that a Lean 4 / Mathlib formalisation proves what it claims |
| `literature-check` | verify a theorem, citation, notation translation or bounded novelty claim against sources |
| `lwp-protocol` | freeze-before-claim protocol for a lightweight research unit |
| `lwp-research-unit` | pointer to the LWP expert package and its four memorable checks |
| `manuscript-integrate` | integrate a validated result, correction or referee response into a manuscript |
| `math-paper-craft` | turn existing results or notes into a coherent research article |
| `proof-audit` | adversarially audit a proof, derivation, diagram or theorem dependency |
| `proofread-math` | conservative grammar, typography and notation proofreading for mathematical prose |
| `publication-standard` | portable campaign output, admission and evidence contract |
| `research-attempt` | one bounded proof, reduction, counterexample search or supporting computation |
| `research-init` | initialize or migrate an AI-assisted research repository's agent architecture |
| `research-program` | pursue or close out a research programme across several routes |
| `research-retrospective` | reconcile claims, evidence and failed routes, then recommend next moves |
| `research-state` | append-only ledger for claims, evidence revisions and research routes |
| `standing-order` | admission and evidence discipline for a lightweight research unit |
| `top-venue-manuscript` | turn an established body of results into a top-venue manuscript |

`publication-standard` and `standing-order` are portable templates: fill their `<...>` placeholders
from the campaign before the first round. The suite deliberately ships no campaign run records, no
machine-specific absolute paths and no vendored third-party snapshots. The engine's `LOCAL.md` is
created per host by `install/attach.sh` and is gitignored; see [workspace](workflow/workspace.md).

## Optional agent dashboard

[`swarmdesk/`](swarmdesk/README.md) is a local-first control plane for running a research campaign
across several coding-agent runtimes. Qoder, Trae, WorkBuddy, DSH, Codex and any MCP-capable client
share one board: issues are claimed under lease, Lean checks produce real kernel evidence, and an
independent backtranslation review gates admission. It includes the mission board, dependency and
agent graphs, Lean workbench, review queue, session scan and MCP/CLI/REST adapters.

The dashboard is optional. It is not a skill, is not installed by `install/attach.sh`, and is not
required for a research run. It needs Node.js 22.5 or newer; Lean is optional for the demo and
required for real kernel checks.

```sh
cd swarmdesk
npm install
npm run build
npm start
# http://127.0.0.1:4317
```

See the [dashboard README](swarmdesk/README.md), [integration guide](swarmdesk/docs/INTEGRATION.md)
and [demo runbook](swarmdesk/docs/DEMO.md).

## One canonical engine

Use `$ARL_WORKSPACE`, default `$HOME/ARL`. Attached skills resolve to that complete tree;
`install/attach.sh` preserves divergent entries before attaching them. A disk symlink is
not proof that a running agent reread the current instructions. Record its actual loaded
version/hash and reread acknowledgment at a safe checkpoint. A standalone copied SKILL.md
cannot resolve this entrypoint's relative policy references and is not a complete install.

Reuse a working checkout and toolchain. Do not pull/reset a dirty tree or update shared
packages while another writer is active. Install a missing engine only when installation
is authorized, following [START-HERE](install/START-HERE.md). Machine-specific storage,
CPU, host/GPU memory and tool paths belong in LOCAL.md; dated Windows recipes are examples.

```sh
WS="${ARL_WORKSPACE:-$HOME/ARL}"
sh "$WS/install/attach.sh" --check
python3 "$WS/scripts/check_shared.py"
python3 "$WS/scripts/check_docs.py"
python3 "$WS/scripts/check_prompt_contract.py"
python3 "$WS/scripts/write_agents.py" --check
```

The installation acceptance procedure is `install/install-check.sh`; reuse existing tools
and diagnose actual failures. Missing capabilities produce unavailable evidence, never PASS.

## Scientific and execution contracts

Start execution with [the short runtime contract](workflow/runtime.md).
[Task guard](references/task-guard.md) checks current worker acknowledgments, task/plan pins,
finite CPU command bounds and compact checkpoint consistency; it does not prove model obedience.
Read detailed workflow sections only when the phase router requests them.

- [Ultimate goal](references/ultimate-goal.md) writes a complete original conjunction at the
  user's requested granularity for a new/incomplete goal. Reuse an adequate existing goal.
- [Research planning](references/research-planning.md) develops one current campaign plan,
  mathematical and physical dependency spines, routes, acceptance and useful failure tests.
- [Generalization](references/generalization.md) owns the trigger that turns accumulated
  instances into one stated general candidate, with its test and its escalated route.
- [Technique transfer](references/technique-transfer.md) owns the bounded pass that finds a
  published method for a stalled implication, with its hypotheses, mapping and adaptation test.
- [Autonomous execution](references/autonomous-execution.md) owns scope, bootstrap,
  persistent continuation, manual stop, whole-plan closeout and real host interruptions.
- [Evidence rules](references/evidence-rules.md) distinguish finite/universal, exact/approximate,
  statement fidelity, Lean diagnostics/axioms and mathematical/physical interpretation.
- [Parallelism](workflow/parallelism.md) owns the ready frontier, actual aggregate agent
  slots, exclusive writers, independent review, joint resource allocation and launch receipts.

A campaign is one line of work in the long-term research programme. Its scientific plan
does not replace the ultimate goals of future topics. Continuous execution closes only on
manual user stop or acceptance of every authorized original/added plan obligation.

## Concurrent commands and agents

`ar dispatch` proposes per-role inventory and produces task brief templates. It does not
launch agents. The host coordinator binds concrete task IDs, accepted/conditional inputs,
exclusive paths, actual capacity and resource allocations before launch. Record actual
worker acknowledgments and results; refill useful fitting work immediately. Accepted
interfaces release successors without unrelated whole-wave barriers.

`scripts/parallel_jobs.py MANIFEST --out NEW_DIR --cpu-slots N --memory-gb M` mixes
already-ready Lean/Python/other foreground commands in a rolling allocation. The manifest
schema and limitations are in [parallelism](workflow/parallelism.md).
`scripts/parallel_lean.sh` provides a narrower Lean milestone pool. Both retain logs, bound
attempts and clean their owned process groups. Neither spawns model agents, provides a
host-wide lock, enforces hard RAM limits or certifies scientific acceptance. Commands
must join children and must not daemonize or create detached child sessions.

## GPU computation

[GPU workload selection](references/gpu-compute.md) guides useful numerical offload,
including consumer CUDA GPUs, while exact proofs retain their evidence requirements.
`scripts/gpu_probe.py` checks hardware and the selected interpreter; `--smoke` explicitly
runs a tiny synchronized CUDA operation. A smoke pass establishes backend operation only.
`scripts/gpu_job.py` runs an already-admitted foreground command under a shared Linux
per-device lock, checks free VRAM against its budget/headroom, retains receipts/logs and
cleans owned children before releasing the lease. All callers must use the same host
lease directory. This coordinates cooperating jobs; it imposes no hard GPU memory limit
and cannot exclude external applications. CPU/RAM admission and scientific validation
remain coordinator responsibilities. See the reference for command/envelope examples.

## Engine unit workflow

[WORKFLOW.md](WORKFLOW.md) routes the unit phases to selected sections of
[the detailed workflow](references/unit-workflow.md), preserving eleven verification channels,
eight gates and CLI usage. [Protocol](references/protocol.md) supplies the claim schema;
[dispatch](references/dispatch.md) supplies role responsibilities. Engine bookkeeping and
unit terminal states are separate from semantic acceptance and campaign completion.

Use [ledgers](workflow/ledgers.md) under one integrator/lock; workers return separate receipts.
[Retrospectives](workflow/retrospective.md) preserve useful failures and route issues to
appropriate owners. Maintenance fault injection runs in isolated fixtures, never in a live
shared engine. No default git-add-all, push, export or publication is authorized.

## Optional supervision and history

[Maintenance](workflow/maintenance.md) and [ticks](workflow/tick.md) run only within explicit
current authorization. Their installation prompts configure no implicit recurring jobs.
Inactivity requires owner-bound repeated observations, not marker age, a process-name
match or an open GUI. Supervision cannot override the scientific plan or seize live work.

`references/pitfalls.md`, `workflow/lessons.md`, `references/author-relaxation.md`, replay
records and dated LOCAL sections preserve source-bound history. They are not competing
live resource or stop policies.

All documents are English; original identifiers, notation and source evidence are retained.
