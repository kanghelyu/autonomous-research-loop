# Short runtime contract — read before taking an execution task

This is the shared execution minimum. User scope and SKILL.md control authorization;
scientific acceptance stays in references/evidence-rules.md. All documents are English.
Read this file, your role, the bound task and its exact plan slice before acting.

## Start: four checks

1. Bind goal/node/task IDs, original scope and acceptance, accepted or explicitly conditional
   inputs, exclusive output root, agent identity, return recipient and command bounds.
2. Read current SKILL.md, this contract, workflow/parallelism.md and your actual host role.
   Record an acknowledgment of their hashes/version and the consumed plan slice. A version
   field alone is insufficient. scripts/task_guard.py ack/check tests these bindings;
   the acknowledgment is the agent's declaration, not proof of reading comprehension.
3. Obtain the coordinator's aggregate agent and shared CPU/native-thread/RAM allocation.
   For numerical work read references/gpu-compute.md and bind its GPU lease when applicable.
   CPU capacity does not grant model slots. Missing resources leave this task unadmitted.
4. Verify source pins before consumption. Changed contracts/task inputs require a scoped
   rebind at a safe checkpoint; unrelated appended plan history need not invalidate a slice.

Read workflow/ledgers.md and bind one shared English record and a round_id in the task.
Record every worker contribution there through scripts/research_record.py before returning;
task_guard.py finish-round requires its committed completion. An unfinished attempt uses
a checkpoint. No per-agent/per-round narrative Markdown; legacy templates are superseded.

For a major research round bind the registered live programme manuscript, affected gap/section and sole integration owner in the worker contract. Return a selective manuscript patch with the result or surviving gap, not a second narrative Markdown. The integrator applies the major-round manuscript gate in contribution-delivery.md and reports its source/build state alongside the scientific record receipt. A worker result, manuscript edit, successful build and programme completion are distinct states. Reload a changed owner contract at a safe checkpoint; an unchanged version field or shared junction does not demonstrate that a live worker adopted it.

## Execute and return

Use scripts/task_guard.py run for heavy foreground CPU commands or the already-admitted
scripts/parallel_jobs.py pool with equivalent current acknowledgment/pins. Supply an explicit
finite timeout, native-thread budget and bounded logs before launch. On Linux these helpers
clean owned process groups on timeout/cancellation; no detached children or shared-process kills.
For GPU commands use task_guard check followed by scripts/gpu_job.py under the same host lease
policy; do not nest session-managing wrappers. See references/task-guard.md for the schema.

These are cooperative checks, not a hard RAM/thread/write sandbox or an agent scheduler.
The coordinator still accounts for other jobs and responsive headroom. Record memory peaks,
watch pressure and reduce the offending task. A global Lean lock is justified by shared mutable
outputs or measured pressure; otherwise distinct files/build outputs may compile concurrently.
Warm LSP is allowed under its owner and allocation. No universal 300-second route cap applies.

Keep searches narrow, time/output bounded and their captures outside the searched tree or
explicitly excluded. Never let a recursive search read its growing output. Truncated captures
are labelled partial; counts from them are lower bounds, never a complete PASS.

Preserve original quantifiers; numerical candidates and conditional dependencies remain labelled. Principal claim promotion requires references/claim-acceptance.md: final-hash independent review, relevant controls and affected-consumer reconciliation; a packet check is not proof.
Lean needs its diagnostics, per-declaration axioms and statement fidelity; producer and reviewer
are distinct. Return owned artifacts, hashes, actual command receipts, tested scope, failures,
NOT-CHECKED ranges and exact residual. Worker return frees a slot; accepted inputs free edges.
A worker budget or PARTIAL return does not close the whole programme.
Return the changed scientific implication, its evidence level and affected product/build
state under [contribution delivery](../references/contribution-delivery.md). A faithful
OPEN review, supporting repair or named residual proposition is not a proved theorem.

## Checkpoint and reload

The integrator reconciles current owner, wave, route, status, current owned jobs (PID/start
identity), returned receipts and first next action after substantive changes or interruptions.
Do not carry stale wave/window fields forward. task_guard checkpoint checks a supplied snapshot
without rewriting it or certifying agent liveness. Unknown ownership/activity stays unverified.

User stop prevents new admissions; checkpoint/cancel only owned jobs. A new policy applies after
safe-checkpoint reread and acknowledgment. Do not interrupt another live owner to force adoption.
Full-plan closeout follows references/autonomous-execution.md, never a counter or ALIVE token.
