---
name: autonomous-research-loop
description: Plan, audit, or execute mathematical and mathematical-physics research with source-bound evidence, independent review, faithful Lean support and measured CPU/GPU computation. Use for research programmes and project-wide review; maintenance and planning do not start research.
metadata:
  version: 4.21.0
  agent_created: true
---

# Autonomous research loop

## Scope and first read

The latest user instruction selects planning, audit, execution or maintenance. A bare skill
invocation, old handoff or installation grants no execution, takeover, scheduler or publication.
A later stop or plan-only instruction preempts execution; checkpoint owned work safely.
All documents must be in English; preserve notation, identifiers and attributed source evidence.
A combined maintenance-and-research request authorizes both stated scopes; maintenance alone does not start research.

| Request | Deliverable |
|---|---|
| Plan / strategy | Inspect existing evidence; one current plan with routes and acceptance; no new experiments |
| Audit / progress | Read-only assessment and bounded checks; repair only when requested |
| Solve / run / continue | Advance the authorized scientific target and dependency-ready frontier |
| Improve skill | Edit and validate instruction/runtime surfaces; no new scientific research |

Workers first read [runtime contract](workflow/runtime.md), their role and bound task.
Coordinators additionally read [parallelism](workflow/parallelism.md). Read only the relevant
plan sections and policy below; do not preload the whole manual or historical corpus.
Resolve the campaign from its explicit path/workspace. Engine: `WS="${ARL_WORKSPACE:-$HOME/ARL}"`.

## Non-negotiable scientific rules

Preserve the original objects, domain, quantifiers, quotient and entire requested conjunction.
Partial, restricted, conditional or refuted routes leave the unmet target OPEN. One campaign is not the whole automatic-research programme. Assess mathematics and physical provenance separately; invariant, fixed and operationally identifiable algebras differ.
Project prohibitions on conjecture-dependent results still apply.
Lean checks start only from the pinned toolchain's bundled libraries (`Init`/`Std`/`Lean`); no Mathlib or third-party dependencies.
Require complete end-to-end formalisation with no custom axioms, unproved extra premises, proof shortcuts or conditional completion; prove every dependency and audit under [evidence rules](references/evidence-rules.md).
Bind claims to consumed revisions; finite evidence stays finite, and a classification needs its member set, not only a count.
Independent review reconstructs the decisive implication on final pinned inputs under [evidence rules](references/evidence-rules.md); changed claims invalidate affected consumers until reviewed again.
Prioritize missing scientific implications and usable manuscripts under [contribution delivery](references/contribution-delivery.md).

Preserve the highest original aim and update the registered live manuscript after every major round under [contribution delivery](references/contribution-delivery.md); [program documents](references/program-documents.md) binds its archive/live source; the current user ruling and campaign amendments govern phase permissions.

For continuous full-plan execution, stop voluntarily only on explicit user stop or acceptance
of every original and added obligation. Route budgets trigger checkpoints/method changes;
compaction and status questions preserve scope. Actual host interruption leaves an OPEN
checkpoint; unsupported background continuation must not be promised.

## Mandatory shared round record

Read [the single-record contract](workflow/ledgers.md) before work. Every agent records each
round's mathematics, physics, failures and open work in one shared English Markdown via
`scripts/research_record.py`. Verify before returning or closing; unfinished work uses a checkpoint.

## Read the policy that owns the decision

| Decision | Owner; read when needed |
|---|---|
| New/incomplete original goal | [Ultimate goal](references/ultimate-goal.md); reuse an adequate existing goal; [program documents](references/program-documents.md) bind registered sources |
| Plan, missing implication, fallback | [Research planning](references/research-planning.md) |
| Task value, current status, major-round manuscript gate | [Contribution delivery](references/contribution-delivery.md) |
| Bootstrap, continuation, stop | [Autonomous execution](references/autonomous-execution.md) |
| Load acknowledgment, dependencies, resources, launch receipts | [Runtime](workflow/runtime.md), [task guard](references/task-guard.md), [Parallelism](workflow/parallelism.md) |
| Local-result drift, general-case attempt, borrowed proof technique | [Generalization](references/generalization.md), [Technique transfer](references/technique-transfer.md) |
| Four/five/eight agents, role handoffs | [Agent allocation](references/agent-allocation.md) |
| Numerical offload, including consumer CUDA GPUs | [GPU selection](references/gpu-compute.md) |
| Scientific acceptance, Lean base/axioms and faithful statements | [Evidence rules](references/evidence-rules.md) |
| Engine unit phases and gates | [Workflow router](WORKFLOW.md), then only its relevant detailed section |
| Delegation, records, maintenance | `references/dispatch.md` and the corresponding `workflow/` owner |

Edit the owner first; prompts route to it. Preserve originals, history and other live writers.
Use the existing campaign layout and one integrator for plan/ledger/manuscript state.
Changed contracts require safe-checkpoint reload acknowledgments; disk attachments alone
prove no adoption. Runtime success, busy processes and helper counts prove no programme completion.
