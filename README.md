# Autonomous research loop

ARL supports mathematical and mathematical-physics research from a declared question to
source-bound evidence, independent review and a manuscript. The user's current request
selects planning, audit, execution or skill maintenance. Installation alone starts no research.
Read [SKILL.md](SKILL.md) for mode selection and the policy routing map. Version metadata
lives there; scientific progress and receiver adoption require separate receipts.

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
- [Autonomous execution](references/autonomous-execution.md) owns scope, bootstrap,
  persistent continuation, manual stop, whole-plan closeout and real host interruptions.
- [Evidence rules](references/evidence-rules.md) distinguish finite/universal, exact/approximate,
  statement fidelity, Lean diagnostics/axioms and mathematical/physical interpretation.
- [Parallelism](workflow/parallelism.md) owns the ready frontier, actual aggregate agent
  slots, exclusive writers, independent review, joint resource allocation and launch receipts.

MASA is one campaign in the long-term automatic-research programme. Its scientific plan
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
including RTX 3080 Ti, while exact proofs retain their evidence requirements.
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
live resource or stop policies. The optional [MathAtlas bridge](references/mathatlas.md)
retains its vendored governance and does not enter scientific verification.

All documents are English; original identifiers, notation and source evidence are retained.
