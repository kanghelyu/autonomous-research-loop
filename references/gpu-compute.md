# GPU workload selection and validation

This reference implements workflow/parallelism.md for authorized computational work.
The aim is accepted scientific progress per elapsed time. A GPU does not accelerate
remote model reasoning or Lean kernel checking. Hardware presence alone proves no speedup.
Machine observations and proposed memory budgets belong in LOCAL.md.

## Select a useful route

| Ready workload | Preferred assessment |
|---|---|
| Large batches of independent parameter/grid evaluations, Monte Carlo samples, numerical counterexample searches | Vectorize and chunk on GPU; retain sample IDs, seeds, declared domain and all undecided cases. |
| Dense matrix products, batched eigensystems/SVD, tensor contractions, FFTs | Try an existing CUDA backend; account for workspace, conditioning, dtype and transfer cost. |
| ODE/PDE or quantum dynamics across many independent instances | Use a supported batched implementation; validate discretization, stability, conserved quantities and convergence. |
| Optimization, gradients and fitted surrogate models | GPU can propose candidates or prioritize searches; certify the scientific claim separately. |
| Fixed-width integer or finite-field enumeration | Offload only with proven range/overflow bounds and independently validated modular arithmetic; ordinary floating-point kernels are not exact arithmetic. |
| Lean elaboration/kernel checking, arbitrary-precision rationals, general SymPy elimination, branch-heavy small searches | Keep on CPU unless a specific implemented GPU algorithm demonstrates benefit and preserves semantics. |

For density-matrix and commutator-heavy work, batches of commutators, norms and spectral diagnostics or numerical
parameter screening can be useful GPU candidates. Exact locus classification, rational
extrema and prose-to-Lean fidelity still need their original evidence path. Never discard
regions or candidates solely because an uncertified numerical filter labels them impossible.
GPU screening cannot make a finite exact classification complete without a certified
no-false-negative filter or exact checking of the full declared domain.

## Turn the ready frontier into an execution decision

At each substantive computational dispatch, tag ready tasks GPU_READY, GPU_PILOT,
CPU_ONLY or BLOCKED_BACKEND, with the scientific obligation and reason. GPU_READY
means an implemented, validated kernel whose CPU/GPU comparison applies to this task;
GPU_PILOT means a small useful slice is needed first. Hardware detection is neither.
Reassess after a major change of dimension, dtype, solver or data-transfer pattern.
Choose the critical-path task or useful high-throughput batch before ancillary probes.

Keep a pipeline: CPU assembles bounded inputs, GPU generates diagnostics/candidates,
and CPU/exact/Lean work validates earlier chunks while the next GPU chunk runs.
Reserve resources for the validators; a growing unverified result queue is a reason
to slow production. Freeze immutable chunk IDs and inputs before consuming results.
One persistent worker can amortize context setup and reuse device data across chunks.
Never run a synchronous GPU call in a way that prevents the coordinator from servicing
user input or other ready obligations; use supported bounded process sessions.

For a new port, estimate setup cost C and per-chunk CPU/GPU end-to-end times Tcpu/Tgpu.
When Tcpu > Tgpu, the approximate break-even count is C / (Tcpu - Tgpu).
Use the actual remaining chunk count and uncertainty, not an invented speedup factor.
Include exact validation cost and overlap in the campaign comparison; if verification
is the bottleneck, accelerating candidate generation alone may not shorten completion.
A previously validated kernel can be reused with small boundary spot checks rather
than a fresh full benchmark on every invocation.

## Reusable readiness check

Use the target interpreter, not whichever Python happens to be first on PATH:

```sh
python3 scripts/gpu_probe.py --python /path/to/campaign/python --out /new/receipt.json
# Tiny allocation/FP64 arithmetic test; obtain the coordinator's device lease first:
python3 scripts/gpu_probe.py --python /path/to/campaign/python --backend auto --smoke
```

A host may bind that path once as `AR_GPU_PYTHON` (the machine's profile in LOCAL.md records
it), so a worker does not retype it per dispatch: resolution is `--python`, then
`AR_GPU_PYTHON`, then this helper's own interpreter, and the receipt names which one was used
in `interpreter_source`. `AR_PYTHON` is the engine's symbolic/exact interpreter and usually
carries no CUDA backend; probing it and concluding BLOCKED_BACKEND is a known false verdict on
a host that has one. `gpu_job.py` records the same binding per invocation as `gpu_python_env`
plus an advisory `interpreter_binding` (MATCH / DIFFERENT / NOT_AN_INTERPRETER / UNSET) --
read it before treating an import failure as "this host has no GPU", and never read it as a
refusal, since an opaque non-Python caller is legitimate.

The first command inventories physical NVIDIA devices and checks torch/cupy package
presence without importing them. The opt-in smoke test runs imports and a tiny synchronized
FP64 operation in a bounded subprocess; it returns nonzero unless a backend actually
succeeds. It is an installation test, not a numerical workload benchmark, device lease
or claim certificate. Physical inventory may differ from CUDA_VISIBLE_DEVICES ordering;
match the selected backend device to the inventory UUID before scientific admission.
The helper never installs packages or overwrites a receipt. Other backends need their
own equivalent probe; their absence from this helper is not proof of unavailability.

If neither backend is available, inspect existing campaign environments first. During
execution where local dependency setup is within scope, create a campaign-owned isolated
environment using the backend's current official installation guidance and record the
interpreter and package versions. Validate the backend with the smoke test; mark a task GPU_READY only after its
workload-specific implementation and correctness/timing checks also pass.
Keep a usable CPU route moving when available; expose BLOCKED_BACKEND explicitly instead
of silently claiming GPU acceleration. Maintenance alone does not start scientific work.

## Concrete GPU dispatch and Linux lease

Merge the following fields into the normal bound task envelope (example values are not
an actual allocation). Use the real UUID from inventory and the coordinator's lease ID:

```json
{
  "compute_route": "GPU_PILOT",
  "resources": {
    "cpu_threads": 1, "memory_gib": 4, "agent_slots": 1,
    "gpu": {
      "device_uuid": "GPU-00000000-0000-0000-0000-000000000001",
      "lease_id": "campaign-task-device-reservation",
      "vram_gib": 4, "headroom_gib": 2,
      "backend": "cupy", "dtype": "float64", "batch_size": 64
    }
  }
}
```

The dispatcher checks these fields and preserves them in the worker brief. It does
not prove a lease was acquired. CPU_ONLY is the default for legacy CPU envelopes;
GPU_PILOT and GPU_READY require resources.gpu. A blocked backend remains in the plan.
Backend, dtype and batch size describe the actual proposed command; the wrapper does
not enforce them or verify a kernel. Bind accepted/conditional inputs and exclusive
outputs through the ordinary envelope and the coordinator's consumed-source checks.

On Linux, run a single already-admitted foreground command with:

```sh
python3 scripts/gpu_job.py --device "$GPU_UUID" --task-id "$TASK_ID" \
  --vram-gib 4 --headroom-gib 2 --threads 1 --timeout 300 \
  --cwd "$CAMPAIGN_DIR" --out "$NEW_INVOCATION_DIR" -- \
  "$CAMPAIGN_PYTHON" "$OWNED_GPU_SCRIPT"
```

The GPU script and inputs must already implement the selected task. For an installation
smoke test, replace the final command with the gpu_probe interpreter/backend/smoke argv.
The helper selects the GPU UUID, sets native thread limits, checks current free VRAM,
acquires a nonblocking per-device flock and writes command.log plus receipt.json in a
fresh directory. COMMAND_OK means foreground invocation success only. Busy leases,
unknown devices and insufficient VRAM are refused before launch; timeouts and cancellation
clean only the owned process group. Children must be joined before exit and must not
start detached sessions; leftover live children fail the foreground contract.

The default lease directory is `$XDG_CACHE_HOME/arl/gpu-leases` (or
`$HOME/.cache/arl/gpu-leases`). Every cooperating chat/campaign for the same user/host
must resolve the same directory; configure --lease-dir consistently when environments
use different cache roots. Never unlink lock files, even when their descriptive metadata
looks stale: flock ownership lives on the open descriptor, not in that text. Process
exit releases the kernel lock. A separate wrapper instance is refused while it is held;
do not pre-acquire another flock on the same path. The host coordinator separately
maintains CPU/RAM reservations and reconciles task/lease IDs with actual receipts.

The helper is Linux-specific, protects only cooperating callers and checks VRAM at
admission rather than enforcing a hard limit or measuring per-job peaks. Unknown user
applications may allocate memory later. The workload must record allocator/workspace
peaks, adapt batches and validate outputs; other hosts require an equivalent supported
lease implementation or a CPU route. A command failure retains logs and requires a
coordinator decision; the helper performs no hidden retry or research scheduling.

## Probe, calibrate, then admit

1. Inspect nvidia-smi for device identity/UUID, total/free memory, running users, utilization
   and health. Resolve actual device visibility inside the execution environment. Probe
   the chosen interpreter/backend for a real CUDA device allocation and a small synchronized
   operation; a driver-reported CUDA version is not proof of an installed toolkit/backend.
   Use an existing compatible CuPy, PyTorch, JAX or specialized solver environment where
   available. Consult its current official support documentation when choosing packages;
   do not change system drivers or shared environments as an implicit research prerequisite.
2. On a 12 GB consumer GPU, verify backend support for compute capability 8.6/sm_86. Its 12 GB
   memory makes bounded batches and device-resident reuse preferable to oversized arrays.
   A batch may be limited by a solver's workspace rather than by the input arrays: measured
   2026-10-08, batched FP64 `torch.linalg.eigvalsh` requested about 0.518 MiB *per batch
   element* -- 25.28 GiB at 50,000 3x3 matrices, 202.26 GiB at 400,000 -- on a 12 GiB card
   whose input arrays were a few hundred MiB, while the general `eigvals` path served the
   same 400,000 in about 26 MiB. Size a batch from a measured per-element cost and keep the
   fallback, not from the input size alone.
   FP64-heavy work needs a measured comparison; Tensor Core marketing throughput is not
   FP64 throughput. Use precision demanded by the scientific tolerance, never by speed alone.
3. Compare CPU and GPU on the same representative useful slice and input hashes. Separate
   cold compilation/context setup from warm timing, synchronize GPU completion, and include
   host preparation, transfers, result collection and required verification in end-to-end
   timings. Measure peak device allocation/reservation including temporary solver workspace,
   host RAM, numerical disagreement and useful accepted output. Keep the faster valid route;
   amortize setup only over the actual planned workload. Do not delay a critical task for
   speculative porting when a usable CPU path already advances it.
4. Acquire the coordinator's GPU lease. Budget against current free VRAM minus responsive
   headroom and existing reservations; count allocator caches, workspaces and host staging.
   Use LOCAL.md's provisional profile only on its matching host. Begin with a modest batch,
   keep reusable data on device, and stream bounded results to owned checkpoint paths.
   Avoid several processes duplicating one dataset/context. Additional streams/workers
   require measured throughput benefit under joint CPU/RAM/VRAM admission.
5. Estimate batch memory from all live input/output arrays (elements times dtype bytes),
   persistent data and measured solver workspace, not just the input tensor. Fit a small
   pilot, measure peak allocation/reservation, then grow geometrically within the lease
   and headroom. Cache the successful batch profile by shape/dtype/backend. On OOM,
   checkpoint completed chunks, halve the batch and retry within the task bound. If the
   minimum batch fails or repeated reductions make the route uncompetitive, switch route.
   On runtime failure, incompatible backend, excessive desktop latency or no useful speedup,
   release owned resources and continue with CPU or another ready route. Record the cause;
   repeated failed retries are not progress. Never treat skipped chunks as completed work.

## Preserve evidence and reproducibility

Explicitly set and record dtype and reduced-precision modes (including TF32/mixed precision);
use full requested precision for validation and decision boundaries. Check against an
independent CPU/exact implementation on representative, degenerate and boundary cases.
For eigensystems/solvers inspect residuals, conditioning and relevant invariants, not only
agreement of two rounded answers. GPU floating point remains numerical evidence; FP64
alone is not a certificate. Reconstruct and verify candidates exactly, with certified
intervals/error bounds or faithful Lean proofs as the claim requires. GPU exact arithmetic
needs its own algorithm, overflow and completeness checks. Review rules remain unchanged.

Receipts bind source/input hashes, device UUID/model, driver/backend versions, command,
actual worker/PID identity, lease, CPU/RAM/VRAM allocation and measured peak, dtype/modes,
seeds, batch shape, tested domain, completed chunk IDs, timing methodology/results,
validation discrepancy/tolerances, artifacts and remaining failures. Seeds do not guarantee
bitwise reproducibility across devices or kernels; record nondeterminism and scientific
tolerances. Resume from immutable inputs and completed IDs without omissions or duplicates.
GPU utilization and exit zero are runtime observations, not scientific acceptance.

Backend API sources for the readiness helper: [PyTorch CUDA](https://docs.pytorch.org/docs/stable/cuda.html)
and [CuPy device properties](https://docs.cupy.dev/en/stable/reference/generated/cupy.cuda.runtime.getDeviceProperties.html).
Consult the installed version's documentation for workload implementation.

GPU command logs default to a 5 MiB retained bound (`--max-log-bytes` changes it).
Excessive output fails the invocation and is explicitly truncated; polling may permit brief
overshoot before cleanup, so this is not a kernel disk quota. Exclude search captures from inputs.
