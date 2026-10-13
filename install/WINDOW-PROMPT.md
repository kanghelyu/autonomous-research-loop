# Working-Session Prompt

Read `workflow/runtime.md` (relative to the skill root) before execution. Bind the actual role,
task and plan slice; record a current acknowledgment via `scripts/task_guard.py`. See
`references/task-guard.md` for bounded commands and read-only checkpoint checks.

This host-neutral template starts only currently authorized scientific execution. Scope and stopping authority belong to `references/autonomous-execution.md`; scheduling belongs to `workflow/parallelism.md`. A skill cannot supply continuation or agent tools absent from the active host.

## Prompt

> Execute the entire authorized research plan in `<CAMPAIGN_DIR>`. Workspace: `$ARL_WORKSPACE` (default `$HOME/ARL`). Re-read its installed `SKILL.md` and record version/hash; cached context and old handoffs do not replace it.
>
> Read `workflow/window.md`, `references/autonomous-execution.md` and `workflow/parallelism.md`. Recover the sole current plan, all original obligations, current evidence and live ownership before writing. Read the applicable difficulty/fallback rules and dependency-ready frontier.
>
> Before first dispatch, observe this host's actual agent tools, aggregate capacity, existing agents and local jobs. Trae capacity is unknown until observed in Trae; CPU cores, another client's limit and engine role requests do not establish it. Reserve responsive CPU/thread/host-memory/VRAM headroom jointly across agent tools, Lean/LSP, Python/GPU and other processes. Read `references/gpu-compute.md` for numerical task selection, readiness checks and cooperative Linux device leases. Bind GPU dispatch to validated backend, precision, batch size, device UUID and actual lease receipts; preserve exact verification capacity.
>
> Bind each worker to concrete goal/node/task IDs, accepted or explicitly conditional input pins, exclusive output paths, an actual resource reservation, a bound and a return recipient. Admit independent ready work concurrently and record actual agent launches and local PID/start identities. A requested inventory or role ledger is not a launch receipt. Refill useful capacity immediately; release independently accepted successors without waiting for an unrelated wave. Explain unused capacity and repair its cause rather than inventing helpers.
>
> Produce all documents in English, preserving notation and attributed original source evidence. Apply the persistent work cycle and `Closeout Gate: Only Two Voluntary Stops` in `references/autonomous-execution.md`: only my explicit stop or current acceptance of every original and added obligation permits voluntary stopping. Partial worker returns, milestones, time elapsed and route failures require continuation or method repair. Record forced host interruption honestly with an OPEN plan and resume checkpoint. Create no implicit scheduler, extra research window or publication action.

## Use

Fill in the campaign path. Use the user's actual duration/resource constraints and current host observations. Ordinary questions, planning, audit and skill maintenance retain their own scopes. Reloading instructions does not release another worker's live ownership.
