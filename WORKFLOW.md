# Engine unit workflow — phase router

Select scope in SKILL.md first. Only authorized execution opens an engine run; planning,
audit and maintenance do not inherit its phase machine. Scientific acceptance and whole-plan
completion remain distinct from gate/terminal flags. Read workflow/runtime.md before dispatch.
Campaign priorities and product integration follow [contribution delivery](references/contribution-delivery.md).
Every major research round updates the affected argument or surviving gap in the registered
live programme manuscript under that owner policy, including substantive partial and negative
results. This writing gate is distinct from scientific acceptance and programme completion.

## Read the section for the current decision

Detailed unit rules are preserved in [unit workflow](references/unit-workflow.md).
Read the named section and its consumed dependencies; do not preload the full manual.

| Decision/phase | Detailed section to read |
|---|---|
| New question / SCOPE | The substance test; When to use; Anchoring the run to its question |
| Ownership / criterion edits | What a run may edit, and what is frozen; The five hard guarantees |
| HYPOTHESIS / EXECUTE | Operating procedure; Hard rules; Declaring the symbolic domain |
| Delegation | Dispatch: the orchestrator and its sub-agents; references/dispatch.md |
| VERIFY / REVIEW | The verification battery; Statement fidelity: the round-trip loop |
| PAPER / close unit | Recording the run; The retrospective; actual remaining claims/gates |
| CLI / prerequisites | Commands; Prerequisites |
| Optional supervision | Only the corresponding named section, within authorization |

Rule owners: scope/continuation/stop in references/autonomous-execution.md; startup/commands
in workflow/runtime.md; dependency/resource admission in workflow/parallelism.md; numerical
routing in references/gpu-compute.md; claim schema/gates in references/protocol.md; edit/freeze
and unit details in references/unit-workflow.md; evidence in references/evidence-rules.md.
Every agent's round narrative uses the single English Markdown in workflow/ledgers.md;
legacy per-run Markdown names below describe historical engine compatibility, not a license
to split new scientific records. Restructuring uses workflow/workspace.md and maintenance.md.

A worker returns its bound result/residual and frees a slot. The root integrates reviewed
inputs and continues the original plan. No terminal state or route budget closes a larger
scientific target. A real host interruption preserves an OPEN checkpoint and honest limits.

## Escalation from local results

A run that only adds members to a family has not widened a quantifier. Apply
[generalization](references/generalization.md) before the next same-shape instance: it requires
one stated general candidate (quantifiers, class, hypotheses, grade), a falsifier with teeth, one
decisive test and an escalated route that outranks further instances. After a route stalls,
[technique transfer](references/technique-transfer.md) owns the single bounded pass: exact
hypotheses, object mapping, the step that breaks, the interface still to prove, one adaptation
test. A restricted result stays evidence at its own scope and never discharges the general target.

## Layout

```
<run>/
  run.json                 phase, iteration, budgets, gate flags, terminal state
  anchor.json              what the run was asked: the verbatim question, the
                           sharpened question, the operational criterion, the discharge
  progress.log             flushed heartbeat: one JSON line per step, with timings
  decisions.md             assumption ledger (append-only)
  claims.jsonl             one claim per line, with channel verdicts
  dispatch.jsonl           who was dispatched, when, and for which role
  tree.jsonl               the discovery tree: one node per line, written live by
                           `ar exec` / `ar dispatch --record` / `ar add-claim`
  live_cycle_manifest.json written by `ar finish`: best, cells, attempts, opened width/depth,
                           the beta in force + the rule that derived it; see references/replay.md
  beta_sweep.json          the offline beta grid for this cycle, written by `ar finish`,
                           summarised inside the manifest; see references/replay.md
  literature.jsonl         one literature pass per line: phase, scope, sub-question, artifact file
  archive/failures.jsonl   append-only failure archive
  artifacts/scripts/*.py   every script that produced a number
  artifacts/out/*.json     its output tables
  artifacts/provenance.jsonl  argv, exit code, stdout hash, output hash
  lean/<round>/<claim>.lean   Lean sources, one round per repair iteration
  lean/probes/             generated weak-tactic probes
  roundtrip/<claim>/round_NN.md   repair instructions
  paper/                   deliverable
  NEXT_STEP.md             instruction for the current phase (agent mode)
```

`ar dispatch --freeze` additionally writes `criteria.freeze.json`, which holds the
hashes and is absent until a freeze is taken.

