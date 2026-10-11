# The Working Window: Continuous Execution of the Authorized Plan

Read `workflow/runtime.md` (relative to the skill root) before execution. Bind the actual role,
task and plan slice; record a current acknowledgment via `scripts/task_guard.py`. See
`references/task-guard.md` for bounded commands and read-only checkpoint checks.

`workflow/tick.md` governs read-only supervision. Its observation limits do not bound research execution. This file governs a working session that advances an authorized scientific plan; read `../references/autonomous-execution.md` for the persistent work cycle and closeout gate.

## Entry

Select mode in `../SKILL.md` first. Planning, questions, audit and skill maintenance do not open a research window. Locate the actual campaign, its sole current plan, scope/budget, difficulty matrix, current evidence and owner. The host prompt is `../install/WINDOW-PROMPT.md`.

The plan determines the next scientific step and its acceptance, not a historic residue table or a carrier-count queue. A handoff supplies source-bound state and the first unclosed implication. Keep validation and carrier engineering attached to the scientific result they support.

## Concurrency Bootstrap and Receipts

Before first dispatch, read `parallelism.md`, re-read installed SKILL.md and record its
version/hash. Observe this host's actual agent tools/capacity and already-running jobs.
Trae capacity remains unknown until observed there; no other client's cap or hardware
core count establishes it. One coordinator admits every local pool against the same
CPU/native-thread, host memory and GPU/VRAM budget, with responsive desktop headroom.
For ready numerical jobs read `../references/gpu-compute.md`, distinguish detected hardware
from a tested backend/validated workload, and bind actual device leases. Use gpu_probe
and the Linux gpu_job helper where appropriate; preserve CPU/exact validation capacity.

Bind the ready frontier to goal/node/task IDs, consumed hashes, accepted or explicitly
conditional prerequisites, exclusive writes, bounds, reservations and return recipients.
An engine inventory is not a launch. Record actual agent instances and local PID/start
identities, outcomes, resource peaks, overlap and reasons for unused capacity. Shared
plan/run/provenance integration has one writer or an explicit lock/lease. Candidates do
not release accepted downstream claims; independent accepted interfaces release their
successors immediately, and each completion refills useful capacity without a wave barrier.

## Work Without Repeated Continue Prompts

An instruction to execute or substantively continue the plan authorizes chaining its dependency-ready actions within the active host. After each accepted milestone or failed route, update the existing checkpoint and select the next ready scientific action without asking the user whether to continue.

Apply the plan's predefined problem/fallback rule first. Isolate a blocked route, preserve intermediate evidence, switch methods after two substantive stalled attempts, and continue independent ready work. A local blocker is not a whole-campaign stop. A partial result does not narrow the original authorization.

Keep the original target and all hypotheses; long execution does not license weaker evidence or artificial novelty. Use actual source bindings, independent semantic review where required, and bounded computations. Missing independent review leaves that result pending acceptance while other useful work continues.

## Timing and Progress

Use only the user's actual task/deadline/budget and the host's real limits. There is no universal one-hour minimum, per-message timer or automatic 15-hour campaign. A duration authorizes sustained opportunity, not waiting or unrelated filler. A later explicit continuation records its own authorization without silently resetting historical deadlines.

Checkpoint before/after long jobs and substantive changes, normally at most 20 minutes apart. Reuse the campaign's existing progress tool/state when appropriate. If a legacy timer still applies a superseded per-reply hour gate, preserve its historical measurements and record the mismatch; do not treat its RELEASED output as scientific completion. Timer repair requires applicable maintenance scope. The current user/plan-defined scope controls closeout.

Distinguish an item receipt from ending the turn. ALIVE means current activity only when owner/job/evidence support it; YIELD means the active turn ended, not the original goal completed. Never reset a live clock through a prose note or claim background work without an identified job.

## Before Final Hand-Back

Apply `Closeout Gate: Only Two Voluntary Stops` in `../references/autonomous-execution.md`: voluntary stopping requires explicit user stop or acceptance of every plan obligation. Budgets, expired historical deadlines and blocked routes trigger method/plan repair, not final hand-back. A forced host interruption preserves an OPEN plan and a resume checkpoint.

Save authorization, owner, bounds, route and failed attempts, evidence/source bindings, live job identities, next action and actual stop reason. Compaction or a status question is not cancellation; continue from this checkpoint within a capable host. If the host cannot continue, disclose that runtime limit instead of asserting uninterrupted execution.

## Single Owner, No Implicit Scheduler

A working window must not overlap another writer on the same surfaces. Require actual receiver acknowledgment and released ownership; preserve active leases. Sustained execution does not create scheduling authorization. An authorized backup schedule remains separate from research scheduling. Do not add cron jobs, restart loops or stop hooks as a substitute for carrying work in the active session.

Historical motivation: short windows repeatedly handing back after one helper required users to type continue while manuscripts barely moved. The remedy is automatic continuation through meaningful ready work, not a fresh timer, another helper inventory or fabricated progress.
