# Dependency-ready research and shared resources

Read workflow/runtime.md for the worker start/command/return contract. This policy owns
coordinator scheduling; planning proposes allocations and execution launches only authorized work.
Optimize accepted scientific progress and measured throughput, not utilization or helper counts.
Use [contribution delivery](../references/contribution-delivery.md) for admission value,
review/statement distinctions and product release. Give a helper a consuming implication;
give an audit a concrete unresolved question before allocating a slot.

## Frontier and ownership

Maintain a scientific DAG and an execution DAG (producer, exact computation, formalisation,
independent attack, integration). Nodes are meaningful implications/interfaces, not page counts.
Each live node binds goal/plan/task IDs, exact objects/domain/quantifiers/quotient, prerequisite
receipts/source hashes, missing implication, method/fallback, acceptance/falsifying control,
owner/exclusive paths, resources, bounds/checkpoint and released successors.

Distinguish READY, RUNNING, CANDIDATE, REVIEW_PENDING, ACCEPTED, REFUTED, BLOCKED, DEFERRED.
Select a ready antichain, prioritizing the scientific critical path, fired escalation triggers
([generalization](../references/generalization.md)) and useful released successors; preserve
review and physical/provenance capacity. Only real dependency edges require waiting.
Candidate-dependent preparation is conditional and isolated; acceptance waits for accepted inputs.
Changed/refuted inputs invalidate transitive consumers; unaffected work continues.

One owner advances a run's authoritative state. Separate workers own disjoint artifact paths.
Freeze precedes production, review consumes immutable completed inputs, gates await prerequisites.
One integrator owns shared plan/registry/ledger/manuscript/Git; use real locks for shared appends
or ingest separate worker receipts. Producers and independent reviewers are different agents.

## Agent and machine admission

Discover actual host tools, aggregate live-agent capacity and usage constraints; include root,
reviewers and nested agents. AR_MAX_SUBAGENTS is a request, not a granted cap. Never infer another
host's slots from CPU cores or launch a second client/API to bypass a limit. Refill useful slots
as workers return; explain unused capacity by the actual dependency/resource/ownership/tool cause.

For explicit four/five/eight aggregate-agent and eight-child profiles, read
[agent allocation](../references/agent-allocation.md) when allocating or changing roles.
It owns role handoffs and capacity counting; this policy retains resource admission.

Measure CPU affinity/quota, available RAM/cgroup remainder, external jobs, pressure and swap I/O.
Keep responsive headroom; a healthy desktop may start at two CPUs/6 GiB RAM and revise by measurement.
Swap/zram is not working-set capacity. Machine values and historical pilots belong in LOCAL.md.

All local pools share one coordinator admission table: task/run, owner, PID/start identity,
process group, CPU/native threads, estimated private/PSS memory, exclusive output, bound;
for GPU add device UUID, lease ID, backend/dtype/batch, VRAM estimate/measured peak and the
bound backend interpreter (AR_GPU_PYTHON where the host sets one; the engine's AR_PYTHON
usually has no CUDA backend).
Unknown external work reduces the budget. Do not give each agent an independent cores-minus-two pool.
Use provisional estimates honestly; record measured peaks. Shared mmap is not private per-job RSS.

Before Python imports set OMP_NUM_THREADS, OPENBLAS_NUM_THREADS, MKL_NUM_THREADS,
NUMEXPR_NUM_THREADS and BLIS_NUM_THREADS to the reserved width (usually 1 for process pools).
Lean commands carry their explicit -j limit. Do not multiply full-width pools by full-width BLAS.
Reuse warm distinct-file LSP sessions and read-only caches. Shared mutable builds/package updates
need an exclusive lease; independent source/build outputs need no universal compile lock.

## Commands, GPU and rolling refill

scripts/parallel_jobs.py MANIFEST --out NEW_DIR --cpu-slots N --memory-gb M runs ready local
foreground argv in a rolling CPU/RAM allocation. Each jobs entry has unique id, command argv,
cwd, threads, memory_gb, timeout; optional inputs are path/sha256. Logs default to a 5 MiB
retained bound; max_log_bytes overrides it. Excessive output fails and is labelled truncated.
Source pins are checked at admission; the coordinator binds immutable consumption/acceptance.
The pool sets native threads, records STARTED/FINISHED and cleans owned groups; command success
is not scientific acceptance. It launches no agents, enforces no hard RAM limit and holds no
host-wide CPU lock. Separate invocations still require coordinator reservations.

scripts/task_guard.py additionally binds current task/load acknowledgment before a single CPU
command; see references/task-guard.md. scripts/parallel_lean.sh is a narrower milestone pool,
not an agent scheduler or axiom/fidelity certificate. All children remain foreground/joined.

Assess substantive numerical tasks using references/gpu-compute.md. Prefer a validated useful
GPU route; record why CPU is chosen. Do not manufacture GPU work. Start one GPU worker/device;
extra overlap needs measured benefit and combined headroom. CPU preparation/validation still
consume the same host allocation. The CPU pool does not interpret GPU manifest reservations.
On Linux scripts/gpu_job.py uses a cooperative exclusive UUID lock through child cleanup;
all callers share the host lease directory. CUDA_VISIBLE_DEVICES alone reserves nothing.
Locks exclude only cooperating jobs; budgets are not hard VRAM limits. Other hosts use an
equivalent supported lease or CPU route. Never pre-lock the wrapper's own device.

Refill on completion, not wave barriers. Preserve validator capacity so candidates do not
accumulate unreviewed. Pressure/swap/latency stops heavy admissions; keep fitting lighter work.
Checkpoint failures, reduce only the offending pool, and change stalled methods. Calibrate
using meaningful ready work, not benchmark-only science. Never kill unrelated apps/services.

## Receipts and reconciliation

Before first wave record loaded skill/contracts, actual tool/capacity inventory, current owners/jobs,
meaningful READY tasks and joint allocation. Each worker acknowledges its bound envelope before
launch; record actual agent identity/start, reservations/paths and subsequent command receipts.
Requested roles, busy GUI, CPU load and ALIVE markers alone prove no actual concurrency.

At checkpoints reconcile requested, acknowledged, live and returned workers, owned PID/start
identities, elapsed overlap, results and consumed revisions. Missing receipts stay unverified.
Bound/checkpoint long tasks through supported sessions while root services other work/user input.
User stop preempts admissions; terminate only owned expired jobs. No implicit scheduler,
watchdog, extra research window or promise of unsupported background continuation is created.
