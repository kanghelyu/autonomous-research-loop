# The retrospective

The loop's output is not only a paper. It is also a measurement of the workflow: where
it cost the run time, what it failed to catch, and which of its own instructions were
wrong. The retrospective is where that measurement is written down and, where it is
demonstrated, landed.

## When

After `ar finish` has fixed the terminal state and `ar render` has written the
deliverable, **in the same session as the run**, before the final report to the user.
The run's context is the evidence; a retrospective written later from the record alone
is legal but weaker, and should say so in its first line.

Do not retrospect a run that has no terminal state. A retrospective over an interrupted
run is a report on the interruption: record it, do not amend the workflow from it.

## Who

The orchestrator that ran the run. Not a sub-agent -- the same rule as everywhere else
in this loop, that a sub-agent's report is a claim about the work rather than evidence
of it. An agent that did not run the run may *read* the retrospective, which is exactly
what the weekly maintenance job does.

## Inputs

Read them before writing anything. They are the difference between a retrospective and
an impression.

| source | what it answers |
|---|---|
| `runs/<run-id>/ISSUES.md` | what was already noticed during the run |
| `runs/<run-id>/RECORD.md` | the question, the criterion, the terminal state, the gates |
| the engine run directory: `decisions.md` | every assumption made instead of asking, and its risk |
| `progress.log`, `archive/failures.jsonl` | where the wall-clock went; what failed and why |
| `claims.jsonl` | the claims, their kinds and their channel verdicts |
| the deliverable | what the run actually says it established |

## The five questions

Answer each in one or two sentences. An unanswerable question is itself a finding.

1. **What did the run establish, and would the claims in it answer the criterion *as
   written before they existed*?** If not, the finding is not about the workflow --
   it is the drift the anchor exists to detect, and it is the most important thing the
   retrospective can report.
2. **Where did the workflow cost time?** A phase that produced nothing, a gate closed
   twice, a repair round a better brief would have avoided, a lemma retrieval that
   failed on a name, a sub-agent that was dispatched with the wrong fan-out.
3. **What did the run get wrong, and what false verdict would the defect have
   produced?** This is the repository's standard for a defect entry, and it is what
   makes an entry usable: "the gate closed with no literature pass" is a fact, whereas
   "the phase gate closed with no literature pass, so a run reached `SOLVED` having
   never surveyed prior art" is a reason to add a guard.
4. **Which layer does each finding belong to?** Default to *nothing* -- most findings
   are the question being hard, not the workflow being wrong.
5. **Would the amendment have been right *before* this run?** If the change only makes
   sense because of what this run turned out to show, it is fitted to the run, not
   learned from it. This is the general-versus-specific test, and it is the one that
   keeps the workflow from accumulating rules that exist for one question.

## Where a finding goes

| layer | who may land it | how |
|---|---|---|
| `runs/`, `issues/`, `retro/` | the run | `scripts/ledger.py` |
| `workflow/*.md`, `WORKFLOW.md`, `README.md`, `install/`, `agents/` (via its generator) | **this retrospective**, right now | edit, cite the run, bump `version:` |
| `scripts/arlib/**`, the gates, the channels, `check_docs.py`, the test suites | **the weekly maintenance job, never a run** | the full battery; see `workflow/maintenance.md` |

The line between the last two rows is the reason this file exists. The engine is the
instrument that decides what counts as verified. A run amending it is the conflict the
loop already forbids one level down (the adversary is never the builder); *after* the
terminal state is fixed the conflict is smaller, but one run's evidence is still a thin
basis for changing a verification criterion. So the run writes the finding -- with the
evidence, in the issue ledger, `--layer engine` -- and a session with no run in flight
lands it.

A workflow-layer amendment is different: it costs nothing to be wrong, it is
immediately visible in a diff, and the run that demonstrated it is the best possible
evidence for it. That is why the retrospective lands those itself.

**A proposed change to how the engine allocates exploration now has a pre-adoption
test.** `ar replay compare --corpus` scores a candidate policy on the discovery trees
the recorded runs already carry -- which nodes to execute next, how many at once, when
to stop -- at zero execution cost, with the incumbent always in the candidate set, and
it refuses a challenger that is strictly worse on that pool. Read the pool-bias line it
prints with every comparison: the pool holds only outcomes the incumbent's trajectories
reached, so *no worse on the recorded pool* is **not** *no worse in the future*. The
finding still goes to the weekly job (the last row above); what changed is that an
exploration-policy finding can now arrive with a measurement instead of an argument.
The mechanism is `references/replay.md`; `ar replay predicts` resolves its own claims
against the corpus.

## The steps

1. `$AL issue ...` for every finding, as it is found, with severity and layer. An issue
   with no `--evidence` is an opinion; the tool refuses the empty case.
2. `$AL retro --id <run-id>` to create `retro/<run-id>.md` from the template.
3. Answer the five questions in it. Fill the *false verdict* field for every defect --
   an entry without one is left unlanded.
4. Land the workflow-layer amendments. Regenerate what is generated
   (`scripts/write_agents.py` for `agents/`), run `scripts/check_docs.py`, and make it
   pass. If the checker misses the defect, record an engine-layer issue with a reproducer;
   an authorized isolated maintenance action repairs it, rather than the research run.
5. Append one line to `retro/CHANGELOG.md`: date, run id, version, what changed, and
   the false verdict the old behaviour would have produced. A change with no line there
   did not happen.
6. `$AL record`, `$AL close`, `$AL index --write`.
7. Record the unit outcome: terminal state, anchor and landed amendments (often zero). In
   continuing full-plan execution this is a checkpoint; refill under `autonomous-execution.md`.
   A final hand-back requires its actual closeout or forced-interruption gate.

## What a good retrospective is not

- **Not a summary of the run.** The deliverable is the summary. The retrospective is
  about the workflow.
- **Not a list of improvements.** A retrospective that always lands something is
  producing churn, and churn in a verification workflow is drift with a paper trail.
  "Nothing to change; here is the evidence that the workflow behaved" is a complete
  retrospective.
- **Not a place to relitigate the mathematics.** If a claim was refuted, the refutation
  is the result. Whether the *workflow* should have found it faster is a finding.
