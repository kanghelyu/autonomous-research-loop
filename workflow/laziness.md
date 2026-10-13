# The laziness audit -- the shortcuts this loop is built to refuse

Moved verbatim out of `WORKFLOW.md` on 2026-09-27, when that file was over its
820-line budget in `scripts/check_docs.py`. Nothing was deleted: the contract keeps a
pointer to this file, and this file holds exactly the lines that left it. The third
column of the table is the rule; the first two are the rationale, which the checker's
own message says belongs in `workflow/`.

These checks concern registered engine claims and unit runs. They do not mandate Lean
for every mathematical answer. Campaign closeout follows references/autonomous-execution.md;
unit finish is a checkpoint. Historical rationale does not add execution authorization.

## Laziness audit

This section names the specific shortcuts the loop is built to refuse, so the
orchestrator knows what "least lazy" actually means and cannot drift into them.

| Shortcut | Why it is wrong | What blocks it |
|---|---|---|
| Mark every gate true after one dispatch | reaches `SOLVED` with no work behind it | `ar gate --ok true` requires `--evidence`; `ar status` shows the evidence (or its absence) |
| Verify without freezing the criteria | a builder can relax a criterion to flip a FAIL to PASS | `ar verify` refuses (exit 3) until a freeze exists |
| Move a criterion after the freeze | same, harder to notice | `ar dispatch --check` reports the move; `ar verify` refuses |
| Stop at `PARTIAL` to end the run early | hides un-repaired failures as "open problems" | repair round is re-entered until the cap; only the cap records an obligation |
| Register fewer claims than the question needs | un-checked parts of the answer are never claimed | `arl-scope-keeper` audits drift; the question is the spec for the claim set |
| Skip `LITERATURE` because "it's known" | a novelty claim that is actually a rediscovery | `arl-literature` is dispatched per sub-question; prior art is a logged finding |
| Skip a required Lean channel for a registered formal claim | required kernel evidence is unavailable | `lean*` channels are structural for `kind: formal` claims |
| Trust a sub-agent's "done" without the file | a report is a claim, not evidence | only a file plus its hash in `artifacts/provenance.jsonl` counts |
| Produce a mid-run summary and stop | the run ends on a prose boundary, not on a result | unit `ar finish` checkpoints; campaign closeout requires manual user stop or every authorized obligation accepted under references/autonomous-execution.md |
| Close a phase gate with no literature pass | the run assumes prior art it never actually surveyed | `ar gate --ok true` requires the matching `ar lit` entry for that phase (exit 2); EXECUTE requires a targeted pass with `--claim` |
| Register a theorem as `numeric` to skip Lean | a proof claim that was never formalized looks verified on the numeric channels | the scope-keeper flags a proof registered as numeric; `ar verify` refuses (exit 3) a `formal` claim with no `lean` declaration |
| Close a phase gate with no dispatch record | the phase's delegation was skipped and the work done inline with nothing to show for the decision | `ar gate --ok true` refuses (exit 2) until every role the plan asks for that phase has a `dispatch.jsonl` entry — an explicit `--result inline` counts, silence does not |
| Prove something true and call it an answer | the claims can all be correct while the set of them answers a neighbouring question; no claim-level guard can see this, because the defect is in the *set* | `anchor.json` holds the question and the criterion written before the first claim; the freeze hashes them; `SOLVED` requires `G7`, which is satisfied only when the discharge cites claims that passed the battery |
| Narrow the criterion to fit what the claims show | the same move as relaxing a check, one level up, and it leaves every claim hash intact | the anchored criterion is inside the freeze's hash; `ar dispatch --check` reports `the anchored criterion was rewritten after the freeze` |
| Discharge the anchor with whatever is verified | it converts "we proved things" into "we answered the question" without anyone asserting the link | every cited claim must be `verified`; the deliverable prints the criterion and the cited claims side by side so a reader can disagree; the scope-keeper is briefed to ask whether the criterion itself drifted |
| Declare a proof claim `numeric` so it never reaches the formalizer | the claim's prose states a theorem, its checkable content is one instance, the three Lean channels `SKIP`, and one numeric channel is enough for `verified` | `ar add-claim` refuses (exit 2) a claim whose text asserts a proof while its kind is not `formal`; `ar verify` refuses (exit 3) the battery over the same mismatch, so a hand-written `claims.jsonl` cannot dodge it |
| Close gates from a wrapper instead of the CLI | a wrapper calls the library, so every CLI-side prerequisite is skipped and the gates read green with nothing behind them | the prerequisites live in `Run.check_gate_prerequisites`, called by `Run.set_gate`; a direct call raises `GateRefused` with the same text the CLI prints, and `cmd_gate` is a thin caller rather than a second implementation |
| Verify a great deal and call it a result | every claim can be true while the answer is still trivial, a special case, or a repackaging; no guard local to a claim can see it | the four substance sentences `S1`--`S4` in `anchor.json`, hashed with the freeze and printed beside the result |
| Choose the class after the method works and call it general | a class chosen for the method is not a scope, and the deliverable's quantifier then ranges over nothing | `S3` names the class and every hypothesis at `SCOPE`, before the freeze |
| Leave a named hypothesis unproved and report the theorem as proved | the reader cannot tell a theorem from a theorem-modulo-a-hypothesis, and the strength was declared rather than measured | `S3`'s grade is part of the anchored criterion, and the deliverable prints the grade inside the theorem's own sentence |
| Spend the budget on the battery before the result has been stated | the apparatus becomes the output: rows, censuses and audits accumulate while the question stays open | `S1`--`S4` are required at `SCOPE`, not at `PAPER` |
