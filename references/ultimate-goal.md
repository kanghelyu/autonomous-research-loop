# Draft the ultimate research goal and its executable plan

Write the plan and all supporting documents in English under the user's current language requirement.

Use this step for a new campaign, or when the user asks to repair its goal or plan.
It teaches the agent to write the goal at the user's requested granularity before
dispatching research. A request for planning authorizes planning, not execution.
Do not replace an adequate existing goal: for MASA, inspect its current
`records/PLAN-ULTIMATE.md` and amend only the authorized, missing planning detail.
The registered program skeleton and proof packet bind through
[program-documents.md](program-documents.md); Sections 38-39 of `PLAN-ULTIMATE.md`
bind the archived evidence and operative highest-goal/manuscript contract.

## 1. Preserve the scientific aim and its level

Read the user's current request, existing plan, and relevant evidence. Restate the
original aim faithfully, with a provenance pointer; retain every mandatory conjunct.
Do not substitute tractable helper lemmas, narrower domains, or easier objectives.
If the aim is ambiguous, identify the consequential ambiguity and seek clarification;
continue drafting the parts that do not depend on it. Record explicit assumptions.
Honor an explicit no-question request by exposing unresolved choices and assumptions;
do not invent an answer or claim that an ambiguous goal has been fully specified.

Keep four levels distinct:

- **Lifetime portfolio:** automatic research across successive topics, including
  evidence, independent review, formalisation, papers, and reusable research capability.
- **Campaign:** one scientific question with its own completion conditions and plan.
- **Paper:** a coherent, defensible presentation of contributions from a campaign.
- **Claim:** an exact statement with hypotheses, scope, dependencies, and evidence.

A completed campaign does not complete the lifetime portfolio. A publishable partial
paper does not close the campaign's remaining conjuncts. Paper submission or journal
acceptance is separate from mathematical correctness and physical significance.
Every major research round also passes the selective programme-manuscript writing gate in
[contribution delivery](contribution-delivery.md); that gate preserves the broader aim.

## 2. Calibrate granularity to the user and the actual frontier

Recover the detail level the user requested or accepted; inspect the current frontier.
Write enough detail that another agent can act without inventing a scientific choice.
Use a compact dependency overview for stable results, exact gap cards for disputed or
open arrows, and concrete execution steps for ready work. Do not expand every settled
lemma into tasks or conceal a hard missing implication inside a broad heading.

For a new project, first draft the scientific contract, then its dependency spine,
then the ready queue. For an established project, refine the missing frontier without
recreating the entire plan. Keep one main `PLAN-ULTIMATE.md`, updated in place with
dated changes and evidence pointers; waves and worker notes are not rival plans.

## 3. Turn the aim into a scientific contract

For each mandatory conjunct specify objects, domain, inputs, hypotheses, quantifiers,
allowed equivalences or gauges, and the required output. Separate mathematical validity
from physical interpretation; write the bridge between them as an explicit obligation.
For physical claims name preparation, evolution, readout, estimator, information
boundary, validity regime, approximation norm/error, and time window where relevant.

Do not conflate an extremal value, one attainer, all maximizers, uniqueness modulo
symmetry, or an exact exceptional locus. Distinguish a witness from genericity,
membership from counts, and a finite computation from a universal theorem.
Boundary cases, ties, singularities, and zero parameters belong to the declared domain.

Define acceptance by the statement and evidence needed, bound to source versions,
hypotheses, artifact revisions, and review scope. A paper citation needs applicability;
a Lean result needs statement fidelity and kernel evidence; a computation needs its
tested domain and certificate limits. New file counts or agreeing totals are not proof.
Novelty is a source-bounded literature conclusion, not the outcome of a failed search.

## 4. Build the dependency DAG and worker contracts

Name the minimum chain needed for each conjunct. Every edge states exactly which
accepted result is consumed under which hypotheses. Separate optional generalisations,
library work, and paper polish from this critical chain. Remove dependency cycles.
Status belongs to a precise statement/revision: `OPEN`, `CANDIDATE`, `BOUNDED-EVIDENCE`,
`UNDER-REVIEW`, `ACCEPTED`, `REFUTED`, or `BLOCKED-BY:<node>`. Define acceptance locally;
an accepted restricted theorem can coexist with an open campaign. Superseded evidence
must not silently certify a revised statement or its descendants.

Each schedulable node needs a contract:

- **Identity and target:** exact claim, scope, mandatory conjunct served, first gap.
- **Inputs:** dependency IDs/revisions, source hypotheses, frozen criteria, data.
- **Output and ownership:** deliverable path, sole writer, allowed edits, interfaces.
- **Method and resources:** primary route, alternative, agent/process class, bounds.
- **Acceptance:** deciding evidence, independent reviewer, source/fidelity checks.
- **Failure:** falsifying outcome, stop condition, unresolved implication, next route.

Dispatch independent ready nodes together. Mathematical dependence does not force all
work to be serial: source checks, counterexample attacks, infrastructure, conditional
downstream reasoning, and independent route exploration may overlap when contracts
make their assumptions explicit. A provisional branch may consume a named candidate
conditionally, but its conclusions stay provisional until the required dependencies
are accepted at the recorded revisions. Never merge conditional evidence as proved.

See [parallelism](../workflow/parallelism.md) for mixed Lean/Python admission and
resource measurement. Available agent slots and local CPU/RAM/process capacity are
different limits; more CPU cores do not create more callable agents. Plan both queues,
use independent process jobs where appropriate, and record why runnable work waits.

## 5. Plan difficult routes and independent challenge

For each hard arrow explain the uncertainty, known tools and their unmet hypotheses,
at least one genuinely different route where available, and a meaningful negative
outcome. Time or resource budgets bound an attempt, not the correctness standard.
Do not promise theorem completion on a calendar or rank work by arbitrary scores.

Allow bounded speculative branches with explicit assumptions, outputs, resource
limits, and return-to-mainline conditions. Preserve the original target when a branch
fails; put valuable off-goal results in the backlog. A restricted milestone must state
what remains missing. Route failure is not campaign impossibility.

Assign independent review of statement fidelity, proof validity, source applicability,
and physical meaning before acceptance. Reviewers can begin attacks against frozen
claims early; final review must bind to the actual delivered revision. Resolve adverse
findings explicitly before dependent accepted claims consume the result.

## Compact template for the single main plan

```markdown
# PLAN-ULTIMATE — <campaign>
Updated: <date>; goal provenance: <user request / existing plan revision>
Portfolio role: <why this campaign advances automatic research>
Original scientific aim: <faithful statement; all mandatory conjuncts>
Scope contract: <objects / domain / inputs / hypotheses / quantifiers / equivalence>
Mathematical obligations: <C1, C2, ... with acceptance evidence>
Physical obligations and bridge: <protocol / regime / meaning, or not applicable>
Completion: <conjunction required>; current status: <exact unclosed obligations>
Evidence map: <claim IDs / status / revisions / sources / review limitations>
Dependency DAG: <node -> consumers; each edge's consumed statement/hypotheses>
Frontier gap cards: <first missing arrow / route / fallback / failure condition>
Ready queue: <node contracts / owners / agent slots / Lean-Python resource demand>
Conditional queue: <candidate dependency / assumptions / acceptance gate>
Review gates: <independent reviewer / criteria / artifact revision>
Secondary goals and bounded branches: <scope / budget / disposition>
Next authorized action: <planning only or explicit execution scope>
Change record: <dated scientific or scheduling change and its reason>
```

Before delivering, check that the original aim survives, each ready task can decide
something specific, every dependent result has a visible gate, and completing the
listed acceptance conditions would actually answer the declared question. Explain
any unresolved ambiguity without claiming research execution or scientific completion.
