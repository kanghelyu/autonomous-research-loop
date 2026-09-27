# Retrospective: run 2026-09-26-masa-substance-anchor

- run closed: 2026-09-26 (the night window's follow-up session)
- terminal state: PARTIAL
- written by: the orchestrator session, which is also the party the finding is about — stated so the
  reader can discount it accordingly, and because this campaign's own rule is that a session must not
  silently amend the process it is being measured against
- written: 2026-09-26
- material read: `$ARL/WORKFLOW.md` (in full: §The substance test, §What a run may edit and what is
  frozen, §The five hard guarantees, §Anchoring the run to its question, §Recording the run, §The
  retrospective), `$ARL/scripts/arlib/anchor.py`, `$ARL/scripts/arlib/state.py`, `ar anchor --help`,
  `ar --help`, and the 381 `anchor.json` of this campaign's workspace

## 1. What the run established

The work this campaign's runs actually organise — the ledger discipline, the freeze, the per-row
provenance, the channel battery, the `SKIP`-is-not-a-pass rule — is **not** in question. What this run
established is narrower and exact: **the substance test has no discharge channel.**

`WORKFLOW.md` states it twice — §"The substance test" ("Four sentences therefore belong in
`anchor.json` … are hashed with the freeze, and are printed beside the result") and the terminal table
("`SOLVED` | every claim verified, no gate unmet **including G7**, and the four substance sentences
`S1`–`S4` recorded") — and the §"Anchoring the run to its question" enumeration, which is the section
that says what belongs in that file, **omits it**. The engine agrees with the omission:

| check | result |
|---|---|
| `ar anchor --help` | flags are `--sharpened`, `--criterion`, `--scope`, `--met`, `--claims`, `--how` — **no substance slot** |
| `scripts/arlib/anchor.py` | writes `sharpened`, `criterion`, `criterion_scope`, `met` only |
| `scripts/arlib/state.py:642 decide_terminal` | returns `SOLVED` from channel verdicts alone |
| `grep -rn 'substance\|S1' scripts/arlib/*.py` | **no hits** |
| measured on disk | **0 of 381** `anchor.json` carry `S1`–`S4` |

**Would the claims the run verified answer the criterion as it was written before those claims existed?**
For this run the answer is yes, and unusually cleanly: the criterion was a measurement (`0 of 381`) plus
the presence or absence of a discharge channel, both fixed before any artefact was written, and the run
produced the count it predicted. It is the *campaign* whose claims do not answer the substance test, and
that is the point of this retrospective.

So the run reached its terminal state the way the workflow requires: by naming what is missing instead of
hiding it.

## 2. Where the workflow cost time

- **The two documents that should have agreed did not, and nothing checked that they did.** The substance
  test and the anchoring enumeration are 580 lines apart in the same file and describe the same object. No
  gate reads `WORKFLOW.md` for internal consistency, so the contradiction cost a full audit session and
  would have cost more had the campaign not happened to ask.
- **The `SOLVED` condition was, and remains, unenforced at the strongest point.** 353 of this campaign's
  runs closed `SOLVED`; none could have satisfied the workflow's own condition for that state. The cost is
  not the audit — it is that the word `SOLVED` in 353 run directories reads as a stronger claim than the
  record supports.
- **The campaign-level remedy costs one script.** Once the gap is seen, the campaign owns its freeze files,
  so the requirement can be enforced today without touching the engine. That asymmetry — the document is
  wrong, the remedy is cheap — is why the retrospective lands a document amendment and files only the
  engine part.

## 3. What the run got wrong

| # | defect | the false verdict it would have produced |
|---|---|---|
| 1 | The first pass of this audit reported "**0 of 381** anchors carry `S1`–`S4`" from a key-union scan that looked for the strings `S1`/`substance` anywhere in the JSON. A later pass found **13** files matching that loose pattern and reported them as if they might carry the sentences. They do not: their key sets are the same four keys as every other anchor, and the matches are incidental text inside the question. The corrected statement is the one kept: **key-level, 0 of 381.** | the audit either under-reports (0, by the right test) or over-reports (13, by the wrong one); the **over**-report is the dangerous direction, because it would let a reader conclude the campaign had begun adopting the test |
| 2 | The `--adopt` timestamp was written before the checker had been shown to fail on anything. | a gate adopted without a negative control is a gate of unknown strength — the same defect this project files against every extremal claim, here applied to its own tooling |
| 3 | The probe file used to test the checker was removed with `rm -f`. The shell's `rm` is shimmed to a safe-delete binary, so nothing was destroyed, but the campaign's standing rule is that deletions go to the trash and the command should have said so rather than relied on it. | a rule honoured by accident is not honoured; the next session may not have the shim |

Defect 2 was fixed inside this run — the checker was proved to bite: a synthetic freeze without the four
sentences gives `rc=1`, and `rc=0` once it is removed. Defect 1 is corrected in the ledger entry's
evidence, which states the key-level count. Defect 3 is recorded rather than hidden.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| `WORKFLOW.md`'s anchoring section omits `S1`–`S4` while the substance test requires them and the terminal table makes them a `SOLVED` condition | **workflow** | **yes — this retrospective** |
| the engine has no anchor slot for `S1`–`S4`, does not hash them with the freeze, does not print them, and does not require them for `SOLVED` | **engine** | filed as `ISSUE-1`; the weekly job lands it, per §"What a run may edit" |
| the campaign's own freezes must carry the four sentences until the engine does | **workflow** (campaign layer) | yes: `tooling/check-substance.py`, `tooling/substance-adoption.json`, `tooling/FREEZE-TEMPLATE.txt`, verified to bite |
| the loose-pattern over-count in this audit | **question** (this session's own instrument) | recorded in §3 |

Default is *question*, and it is right here for the last row: what went wrong was an instrument, not a
process.

## 5. Would the amendment have been right *before* this run?

**Yes.** The amendment makes the anchoring section list the fifth piece that the substance test already
requires. It is right before this run for three reasons, none of which this run produced:

1. The requirement is repeated in **the terminal table of the same document**, making the four sentences a
   condition of `SOLVED` — a stranger inconsistency than a missing bullet.
2. This campaign's own history is the case the rule was written from. The substance-test paragraph names
   the failure the rule exists for as *"341 verified rows, one headline theorem still conditional on an
   unproved hypothesis, and a central claim whose quantifier was never defined"* — 341 rows was this note's
   count before its last row; the headline theorem is conditional on `(RH)`; the quantifier item is this
   campaign's own desk-reject risk. The rule was written **citing this project**, and the project never
   adopted it.
3. The remedy is available without the engine, so the amendment waits on nothing.

The **engine** proposal was checked against the same test and also stands: the four slots belong on the
anchor object, the ordering guard ("refused once a claim exists") must apply to them exactly as it applies
to the criterion, and the freeze projection must hash them — otherwise they are prose, and prose can be
reworded after the result is known.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `$ARL/WORKFLOW.md` §"Anchoring the run to its question" | the enumeration goes from **four pieces to five**, and the fifth is `S1`–`S4`, with the engine gap and the interim carrier stated in place | local, uncommitted |

## Deliberately not landed

| finding | why not |
|---|---|
| any edit under `scripts/arlib/**`, the gates, the channels or `state.py` | engine layer: the instrument that decides what counts as verified is not rewritten by the party being judged |
| back-filling `S1`–`S4` into the campaign's 381 existing anchors | a substance sentence written after the result is a sentence fitted to the result, which is exactly what writing them at `SCOPE` exists to prevent. The backlog is reported, not repaired |
| a verdict-vocabulary change for the 353 existing `SOLVED` terminals | the vocabulary is fixed, and label inflation was already refused once in this campaign; the honest remedy is to say which state they reach under the amended reading |
| committing or pushing the `WORKFLOW.md` amendment | the workflow is reviewed outside the run; the edit is local and its publication is the author's |

## For the weekly job

- `2026-09-26-masa-substance-anchor / ISSUE-1` — **engine** layer, `high`. Proposed shape: `S1`–`S4` as
  anchor slots, required at the same point and under the same ordering guard as the criterion, included in
  the criteria freeze projection, printed beside the result, and required for `SOLVED`.
- The **campaign-layer** adoption is in place and needs no weekly action; it expires when the engine gains
  the slots, at which point `tooling/check-substance.py` should read the anchor instead of the freeze file
  and say so.
