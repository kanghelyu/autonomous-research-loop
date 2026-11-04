# One shared scientific record for every agent

User instruction, 2026-10-16: after every round, preserve the important mathematics,
physics, failed attempts, evidence and open work in **one English Markdown** in ARL.
Every agent uses that same file. This supersedes older per-run narrative ledgers,
private reports, Q/R/A Markdown packets, computation diaries and "write no records"
rules. Scientific scope, acceptance, user stops and the no-Lean instruction remain intact.

## The only narrative target

Default: `$ARL_WORKSPACE/RESEARCH-RECORD.md`, or the path in `ARL_RESEARCH_RECORD`. Never select a campaign- or agent-specific
copy. `ARL_RESEARCH_RECORD` is permitted only for an explicitly authorized host mapping;
all agents on that host must resolve the same shared file. Isolated software tests may
use a temporary record that is not a research record or deliverable.

Existing historical Markdown is preserved as evidence, not deleted or silently rewritten.
Existing plans remain execution routers; add pointers and necessary queue state there,
not duplicate scientific round narratives. Manuscript sources, code, raw data, machine
registries and temporary stdin JSON are artifacts, not additional narrative records.
Do not create new REPORT.md, REVIEW.md, RECORD.md, ISSUES.md, OUTPUTS.md, Q.md, R.md,
A.md, per-round notes or retrospectives for scientific work. Put those sections here.
When an old template asks for one, use its fields inside the shared round entry.

## What counts as a round

A bounded scientific attempt, literature comparison, independent review, computation,
integration or manuscript pass that reaches an outcome or yields to another agent.
Every participating worker records its own contribution before returning; the root records
its integration by citing the committed worker entry IDs, without copying their proofs.
An interruption or unrecorded substantive material leaves the round OPEN at a checkpoint.
Do not wait until a context limit to preserve a long derivation or failed route.

## Required scientific content

Each completion contains the exact question and scope; objects, notation, domains,
quotients and quantifiers; precise claims with assumptions; derivations sufficient to
reconstruct nontrivial steps; and named unresolved implications instead of invented proofs.
Record physical preparation/evolution/readout, observables and decision task, utilities,
units and normalization, approximation parameters, validity regimes, timing and error
bounds, extra controls and priors. State explicitly when no new physics was introduced.

Preserve failed methods, counterexamples, negative and inconclusive results, instrument
defects, corrections and their effect on dependent claims. Distinguish a mathematical
failure from a computation or measurement defect. Record computation commands, versions,
parameters, exact tested member sets or artifact bindings, outputs, errors and reproducibility
limits. Sources need exact versions/locators and consumed-file hashes. Literature searches
state their scope; absence of a hit is not a novelty proof.

Distinguish candidate, finite evidence, conventionally reviewed restricted proof, historical
kernel evidence, refuted and OPEN. A review receipt, hash, compilation or record entry is
not mathematical acceptance. Preserve prior versions through dated append-only corrections.
State changed artifacts, downstream dependencies, first open implication, next action,
resumption conditions, coverage reviewed and material not checked. A summary or path list
does not replace a substantive derivation; existing long derivations may be pinned to an
entry or exact archived source in this same Markdown instead of copied again.

## Write and completion gate

Use `scripts/research_record.py`, never direct appends or editor replacement. It uses an OS
lock, SHA-256 chain, fsync and read-back; duplicate retries are idempotent. A failed lock,
source mismatch, incomplete section, changed entry or unrecorded-material declaration
refuses completion. Do not work around it by writing another Markdown. Preserve unfinished
work with `checkpoint`, report the recording failure honestly and repair it before closure.

The coordinator binds `round_id`, exact agent, campaign and this record path in each task.
The worker loads SKILL.md, runtime and this contract at a safe checkpoint, then:

```sh
python "$WS/scripts/research_record.py" begin --round-id ROUND --agent AGENT --campaign CAMPAIGN --scope "Exact task"
python "$WS/scripts/research_record.py" append --input -
python "$WS/scripts/research_record.py" check --round-id ROUND --agent AGENT --campaign CAMPAIGN
python "$WS/scripts/task_guard.py" finish-round --task TASK --ack ACK --round-id ROUND
```

`append` reads UTF-8 JSON from stdin. Required strings: `round_id`, `agent`, `campaign`,
`scope`, `outcome`, `mathematics`, `physics`, `attempts`, `evidence`, `changes`, `open_items`,
`next_actions`, `coverage_statement`. Required `sources` is a list of absolute `path`, exact
`sha256`, and `role`; [] needs an explicit source-free explanation. `coverage` contains
`declared_complete: true`, `unrecorded_material: []`, and an honest `not_checked` list.
Outcome is OPEN, PARTIAL, PROVED-RESTRICTED, CANDIDATE, REFUTED, MAINTENANCE, NO-CHANGE or
ARCHIVAL-BACKFILL. It describes scientific scope, not the success of the append operation.
Use `checkpoint` instead of `append` for unfinished work, with a distinct `checkpoint_id`
and explicit unrecorded/unfinished material. Checkpointing never closes the round.

Return the committed entry ID, SHA-256 and recording check alongside the scientific result.
`task_guard.py finish-round` verifies the task's exact agent/campaign/round and committed
completion after current contract acknowledgments. The shared record is the sole permitted
exception to exclusive worker output roots; only the locked helper writes it.

## Backfill and readable retrieval

Do not close another agent/window's round under its identity merely because an artifact
exists, a round is old, or a process appears idle. A missing ROUND-END is evidence of an
unclosed record, not evidence that its substantive content was preserved. Backfill uses
the backfiller's own identity and a new round, cites the original entry and marks missing
derivations/coverage UNKNOWN. The original owner completes its round or explicitly
acknowledges a source-bound completion. Administrative archival closure requires explicit
user authority and cannot certify substantive completeness or scientific acceptance.
If an earlier backfill has already closed an owner's round, preserve it and append the
owner's substantive continuation/correction under a new round ID; never rewrite history.

Backfill is retrospective. Put a readable English synthesis and unresolved conflicts first,
retain complete core derivations, and bind historical source snapshots with SHA-256.
Deduplicate identical source bytes while retaining every source path. Large legacy payloads,
including original non-English evidence, may be encoded losslessly in a source ZIP block
inside this same Markdown; they are source bytes, not newly authored prose or a claimed
English translation. The synthesis, explanations and new entries are entirely English.
Specify corpus roots, exclusions, capture revisions and limits of semantic review.

`check --archives` verifies embedded ZIP digests and every deduplicated source snapshot.
`tail --count 5` displays recent entry metadata without loading the entire archive into a
model context. `show --id ENTRY --max-chars 16000` reads a bounded entry range and labels
truncation; use `--offset-chars` for subsequent ranges. `source --sha256 HASH` returns exact archived source bytes to stdout.
No auxiliary Markdown index, mirror or per-agent record is generated.

## Legacy compatibility and limits

`scripts/ledger.py` and historical `runs/`, `issues/`, `retro/` remain readable evidence.
Their old per-run Markdown writers are retired for this shared-record workspace. No
engine gate, registry row, retrospective or old template substitutes for this round gate.
The checker validates declared structure, identities and stored bytes. It cannot prove
that an agent disclosed every idea, that all historical sources were interpreted, or that
the mathematics is true. Report those limits explicitly; never advertise absolute coverage.
