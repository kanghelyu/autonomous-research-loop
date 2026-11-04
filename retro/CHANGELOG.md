# CHANGELOG -- changes to the workflow layer

One line per change, appended by whoever landed it: the retrospective that proposed it, or the
weekly maintenance job. **A change with no line here did not happen.**

The format is the one this repository uses everywhere: not "the gate check was improved" but *what
changed*, and *the false verdict the old behaviour would have produced*. The second half is what
makes an entry usable a year later; the first half alone is a diff summary.

This portable distribution starts from the maintained engine at version 4.21.0. Operational run
history and campaign-specific records are deliberately not shipped; they belong to the workspace
that produced them, not to every host that loads the skill.

Newest first.

| date | version | what changed | the false verdict the old behaviour produced |
|---|---|---|---|
| 2026-10-29 | 4.21.0 | Portable distribution: the engine, its policy references, role sources, checks and install assets are shipped without campaign run history, machine-specific values, or the vendored MathAtlas snapshot; the doc checks accept the skill root as its own workspace. | A copied skill that carried another campaign's records and one machine's absolute paths read as a working install while depending on both; a host without that history or those paths failed checks that had nothing to do with its own evidence. |
| 2026-10-24 | 4.19.0 | Two single-decision policy owners: `references/generalization.md` (pattern/test/escalation/obstruction triggers from accumulated instances to one stated general candidate, its falsifier with teeth, one decisive test and an escalated route) and `references/technique-transfer.md` (one bounded pass on a stalled route: technique, exact hypotheses, object mapping, broken step, remaining interface, adaptation test). Routed from `SKILL.md`, `WORKFLOW.md`, `autonomous-execution.md`, `contribution-delivery.md`, `parallelism.md`, `research-planning.md`, `unit-workflow.md`, `campaigns.md` and the scope-anchor, hypotheses, literature and adversary roles; `check_docs.py` enforces a per-file ceiling for policy owners. | A campaign could accumulate verified same-shape instances while the general statement stayed unstated and unproved, and a route stuck on a special case could re-attempt with the same technique instead of importing a published one -- both read as progress because every individual claim was true. |
