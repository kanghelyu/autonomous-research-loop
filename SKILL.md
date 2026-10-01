---
name: autonomous-research-loop
description: Plan, audit, or execute mathematical and mathematical-physics research according to the user's requested scope. Use for research-program design, project-wide review, unattended proof/computation-to-paper work, and faithful Lean support. A planning request produces a plan; it does not authorize running the research. Preserve the original scientific goal, separate mathematical correctness from physical interpretation, and distinguish evidence from completion.
metadata:
  version: 4.4.1
  agent_created: true
---

# Autonomous research loop

## Choose the mode before choosing the next action

The latest user instruction determines the mode; invoking this skill does not itself authorize execution.

| Request | Mode | Work to perform |
|---|---|---|
| Make/improve a plan; research strategy; plan only | Planning | Read enough evidence to design the program; deliver its questions, routes, priorities and decision gates. Do not start experiments, new proofs, formalisation, manuscript builds or publication. |
| Audit/review a project or proof | Audit | Inspect claims and existing evidence. Use only bounded checks needed to decide an existing claim. Proposed repairs belong in the plan unless implementation was requested. |
| Solve, run, implement, continue the research | Execution | Work the authorized scientific task, preserving its target and evidence. |
| Fix this skill/workflow | Skill maintenance | Edit and validate the requested instruction surfaces; this does not authorize executing the research program. |

Modes can be combined explicitly. A new “plan only” instruction stops execution; close already-running
writes safely and report their state. “All permissions” does not enlarge the requested deliverable.
Read [research-planning](references/research-planning.md) for planning, project audits and scientific route selection.

## Preserve the scientific target

Keep the author's goal verbatim and distinguish it from the current milestone. Write its objects,
quantifiers, equivalence notion and regimes without silently weakening them. Preserve important open
conjuncts. Separate a refuted statement, an exhausted route and an unresolved goal; failed routes do
not prove impossibility. Name the exact scope of useful restricted results.

Assess two independent questions: is the mathematics correct, and does it answer the intended physical
question? An identity with a literature observable identifies a specified criterion; it does not prove
that the data uniquely choose that criterion. A measurable moment is not automatically a justified
selection objective. A fixed algebra, an invariant algebra and an operationally identifiable MASA
require different predicates and hypotheses.

A conjecture is not an achieved result. If the project forbids conjecture-dependent theorems, keep
conjectures outside its theorem dependency chain. Otherwise explicitly label conditional results and
state their unproved dependency; never call the original target proved. Do not mechanically insert
“nothing depends on it” when the manuscript actually depends on it.

## Evidence and independence

Read [evidence rules](references/evidence-rules.md) when making evidence-backed claims. Match each
original statement to its actual domain, hypotheses, conclusion, quotient and model definitions.
Kernel compilation certifies the elaborated statement, not its fidelity to prose or physical meaning.
Machine gates and numerical back-translation are consistency checks, not semantic oracles.

Use current source/dependency-bound evidence. Lean's own diagnostics and per-declaration axiom lists
are authoritative; source-token counts and exit-code zero alone are insufficient. A classification
needs its member set or an exact set description. Finite searches are not universal proofs; successful
sampling may exhibit a witness, while failed searches do not establish nonexistence.

Do not recompile an entire directory to obtain a headline count. Check changed or consumed claims and
their actual dependencies. Reuse verified evidence when its scope and source bindings remain current.
The producer cannot be its own independent attacker, even after a role rename. Delegate bounded,
non-overlapping mathematical, physical or literature reviews when authorized and useful; a report
must identify its author, scope, evidence and unresolved issues.

## Outputs and historical records

For an execution campaign, keep scientific outputs in `note/`, `lean/`, `papers/` and one `records/`
folder. A report may retain its instruments and evidence there. Planning produces one current plan
and, when useful, one audit; it does not require creating empty note, Lean or paper products. Use the
existing project layout and the host's requested delivery directory. Avoid new per-session plans.
Honor the user's document-language requirement in current and future deliverables; record it in the
current plan. Translate quotations with explicit attribution and preserve their historical originals.

Preserve original source/evidence when correcting it; clearly mark superseded statements. Do not move,
trash or reorganize files merely because a plan recommends doing so. For an authorized restructure,
read [restructure checks](references/restructure-failure-modes.md), inspect dependencies and rebuild
only affected products. Never use `rm`; do not overwrite unverified historical evidence.

## Execution mechanics — only in execution mode

Locate the campaign from the user's path, current workspace and project records. Do not assume one
hard-coded campaign is always active. The engine and campaign may be distinct repositories.

    WS="${ARL_WORKSPACE:-$HOME/ARL}"

Read `$WS/WORKFLOW.md` and `$WS/workflow/ledgers.md` for an authorized engine run. Read dispatch and
resource guidance only when that run needs it. References and historic campaign rules do not override
this mode boundary or the user's latest scope. If no engine is available, planning/audit can still be
delivered from available material; report what could not be verified.

A campaign's explicit execution budget and heartbeat rules apply to that campaign's execution only.
Do not impose a one-hour minimum on planning, audit, skill maintenance, status answers or every user
message. Do not continue unrelated work to consume a clock. Stop when the authorized deliverable is
complete, a user changes scope, or a genuine dependency blocks progress. Record an actual scope change
as a scope change, not a fabricated blocker or completed scientific goal.

In a live execution window, maintain heartbeats before/after long jobs and at the campaign interval.
A fresh host process or ALIVE token alone does not prove current work; YIELD means the turn ended,
not that the project is complete. Read the current plan's dependency-aware queue, not a historic health
check or a growing helper inventory. Two substantive attempts without a new bound, counterexample,
quantity/quantifier improvement or smaller identified gap trigger route review, not more helper files.

## Follow the current plan without becoming rigid

In authorized execution, use the current plan's route card as the default solution; before a step,
record only its concrete missing implication, applicable source/tool, deliverable and failure test.
Reuse existing literature and proofs first; translate hypotheses and prove only missing interfaces.
Do not rewrite the whole plan before every step or substitute a new easy helper for the question.
When a source fails, a counterexample appears or substantive attempts stall, change methods and
record why. Keep the original task open if the replacement changes domain, input or conclusion.
See [plan-to-execution guidance](references/research-planning.md#7-from-plan-to-execution).

## Sustained autonomous execution

When the user requests a day or a large unattended batch, read
[autonomous execution](references/autonomous-execution.md). Work through dependency-ready tasks,
checkpoint evidence and ownership, change stalled routes, and continue beyond one helper. Honor the
recorded deadline and scope; a live GUI or accepted dispatch is not proof of continuous execution.
Honor a no-question mandate: resolve difficulties independently, record assumptions, switch methods
or ready tasks, and isolate irreducible blockers without asking the user or silently changing the goal.

## Precedence and completion

The user's current task and explicit choices take precedence over historical relaxation, freeze,
page-cap, timing and placement instructions. Existing project restrictions remain where applicable;
do not invent new approvals, alter engine libraries or submit/push work without task authorization.
The [historical author relaxation](references/author-relaxation.md) documents its original context,
not a universal command to attack the widest problem or run every invocation for an hour.

Deliver a plan when asked for a plan. Report research completion only when the whole declared target
is supported; helper counts, healthy tooling, compiled PDFs and a closed bookkeeping queue do not
establish it. State the useful result and its remaining mathematical and physical limits plainly.
