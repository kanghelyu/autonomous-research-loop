# Maintenance: 2026-10-08 runtime contracts v4.12

- Recorded UTC: 2026-10-08T15:14:35.438875+00:00
- Starting HEAD: 4a77ec07f73d; dirty shared tree, including pre-existing work.
- Mode: user-authorized bounded instruction/runtime repair; no research execution.
- Live campaign: protected; no plan, beacon, evidence or owner edits/takeover.
- Publication: NOT_PUBLISHED.

## Landed

The startup surface is now short: SKILL 100 -> 66 lines, workflow entry 809 -> 64,
parallelism 201 -> 89, actual CodeBuddy role 98 -> 57; new runtime contract 55 lines.
Detailed unit rules remain available on demand; only their obsolete read-order paragraph changed.
All other detailed workflow text matched the prior byte content after that normalization.
Generated roles, dispatch/install/window prompts and release checks share the runtime owner.

New task_guard binds current worker/task/role/contracts and consumed plan slices, refuses stale
acknowledgments/missing CPU budgets/unaccepted READY dependencies, bounds CPU invocations and
checks compact checkpoint consistency read-only. CPU/GPU log defaults are bounded; cleanup stays
within owned foreground groups. Actual CodeBuddy clauses now use task resource/time budgets,
explicit Lean -j and measured/shared-output locking rather than universal serialization.

## Demonstrated failures and controls

15 task-guard, 7 GPU-probe and 8 GPU-lease tests passed using private fixtures/real CPU children.
The stale contract/task/input, missing budget, conditional dependency, timeout, cancellation,
orphans, oversized logs, source changes during execution and stale route/PID controls all fired.
14 documentation faults fired/restored in a private copy; live tree injection was not used.
An explicit old/new invocation control changed oversized output from COMMAND_OK (200001 bytes)
to FAIL (1024 bytes retained, labelled truncated). Valid current CPU bindings still succeed,
including unrelated appended plan history. Scientific acceptance is never granted by these tools.

10 final checks passed; eight generated roles match, seven client links resolve to one engine.
Anchor/delegation/gate/Lean-path regressions passed; optional historical probes were skipped,
Lean-path uses fixture compilers. Full historical-ledger reconciliation and actual Lean/CUDA
scientific validation were outside this repair; no scientific speedup or live adoption is claimed.

## Limits and next adoption

Acknowledgments are declarations, not proof of comprehension. Admission remains coordinator-owned;
no hard RAM/thread/write enforcement or kernel disk quota. Existing workers adopt at a safe
checkpoint through actual reread/rebind/acknowledgment; no forced reload or live-owner interruption.
The current campaign's previously observed stale checkpoint fields must be reconciled by its
integrator, not silently rewritten during skill maintenance.

## Evidence

Before copies: /home/andy-lyu/Documents/Codex/2026-10-08/c/work/arl-v412-before
Report: /home/andy-lyu/Documents/Codex/2026-10-08/c/outputs/arl-runtime-update-v4.12.md
Validation with hashes/outputs: /home/andy-lyu/Documents/Codex/2026-10-08/c/outputs/arl-v4.12-validation.json
