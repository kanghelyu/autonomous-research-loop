# Task acknowledgment, bounded CPU commands and state checks

Read workflow/runtime.md first. This helper checks explicit bindings and records an agent's
load declaration; it cannot prove comprehension, acquire model slots, enforce a hard memory/
write sandbox or certify scientific acceptance. Host-wide reservations remain coordinator-owned.

## Task file (new tasks or safely rebound existing tasks)

Use the ordinary envelope IDs/resources and add scope, acceptance, role_path, owned_root and
plan_pin. Paths are absolute; owned_root exists and has one authorized writer. Example shape:

```json
{
  "goal_id": "G", "node_id": "N", "task_id": "T",
  "agent_instance": "host-worker-identity", "return_to": "integrator",
  "scope": "Original objects, domain, quantifiers and target for this task",
  "acceptance": "Exact required result and independent review target",
  "readiness": "READY", "compute_route": "CPU_ONLY",
  "role_path": "/absolute/current/role.md", "owned_root": "/absolute/owned/lane",
  "plan_pin": {"path": "/absolute/PLAN.md", "start_line": 10, "end_line": 30,
               "sha256": "sha256-of-exact-selected-lines-including-line-endings"},
  "input_pins": [], "prerequisites": [],
  "host_capacity": {"limit": 4, "source": "actual host/tool measurement"},
  "resources": {"cpu_threads": 1, "memory_gib": 2, "agent_slots": 1},
  "timeout_s": 290
}
```

These values are illustrative, not an allocation. Pins hash consumed file bytes; a plan
slice hashes b''.join(path.read_bytes().splitlines(keepends=True)[start-1:end]). Bind all
actually consumed inputs; use CONDITIONAL for CANDIDATE/REVIEW_PENDING prerequisites.
Do not hash a whole growing plan solely to detect unrelated append-only history changes.
GPU_PILOT/GPU_READY additionally use resources.gpu from references/gpu-compute.md.

## Acknowledge and execute

After reading current SKILL.md, workflow/runtime.md, workflow/parallelism.md, actual role
and the pinned task/plan slice, the actual worker records its acknowledgment:

```sh
python3 scripts/task_guard.py ack --task "$TASK_JSON" --out "$NEW_ACK_JSON"
python3 scripts/task_guard.py check --task "$TASK_JSON" --ack "$ACK_JSON"
python3 scripts/task_guard.py run --task "$TASK_JSON" --ack "$ACK_JSON" \
  --cwd "$PROJECT_DIR" --out "$NEW_OWNED_COMMAND_DIR" -- "$PROGRAM" "$ARG"
```

ack never overwrites an existing receipt. check/run refuse stale task/contracts/role or
changed consumed pins. Do not generate acknowledgments on behalf of a worker that has not
read the contract. The record is its declaration, not a reading detector or launch receipt.
The CPU runner uses the existing foreground command pool's invoke/cleanup implementation,
sets native-library threads, requires a finite task timeout and records actual STARTED/
FINISHED, log and receipt. Direct Lean argv needs -j within the task's thread reservation.
The rolling pool also defaults to bounded logs. Output defaults to a 5 MiB retained limit (--max-log-bytes changes it); excessive output
fails the job and is explicitly truncated. Polling may permit a short disk overshoot before
termination; this is no kernel disk quota. Search-output exclusion remains mandatory.

For a GPU task use ack/check, then gpu_job.py directly with the same envelope allocation
and current source pins; do not nest wrappers that start separate process sessions.
GPU logs also default to a 5 MiB retained bound; excessive output fails the invocation.
All commands stay foreground and join children. Validate required pins again when accepting
outputs; the CPU runner also detects changed bindings at completion. COMMAND_OK is not a
scientific PASS. Resources are declared shared reservations, not hard RAM/thread limits.

## Checkpoint

The integrator supplies a compact current snapshot, separate from historical checkpoints:
owner, wave, current_route, status and jobs (empty list when none). RUNNING job rows name
task_id, pid and Linux start_ticks. Expected owner/wave/route come from actual current
ownership and plan frontier, not the stale snapshot itself.

```sh
python3 scripts/task_guard.py checkpoint --state "$STATE_JSON" \
  --owner "$CURRENT_OWNER" --wave "$CURRENT_WAVE" --route "$CURRENT_ROUTE" \
  --out "$NEW_CHECK_RECEIPT"
```

The check reads only and reports field mismatches/missing current jobs/stale PID identities.
It does not repair ownership, decide mathematical readiness or prove model liveness. Fix
inconsistent state through its authorized integrator; retain the old observation/history.
