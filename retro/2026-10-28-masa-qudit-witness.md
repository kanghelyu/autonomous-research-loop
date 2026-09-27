# Retrospective: run 2026-10-28-masa-qudit-witness

- run closed: 2026-09-23
- terminal state: SOLVED
- written by: the orchestrator of the run
- written: 2026-09-23
- material read: `ISSUES.md`, `RECORD.md`, decisions ledger, `progress.log`,
  `archive/failures.jsonl`, `claims.jsonl`, the deliverable, `review/*.md`

## 1. What the run established

An exact witness that the corner reduction of the note's Ising-chain result fails at
`d = 3`: on `C^3 (x) C^3`, `V = Zhat(x)Zhat + (Xhat(x)1 + 1(x)Xhat)` and the family member
`C(3/4) = eig(Zhat + (3/4) Xhat)` give `Phi_V(C(3/4)(x)C(3/4)) = 66349/625 > 97`, the
corner maximum, in exact arithmetic over `Q(sqrt3, i)`; the exact margin is `5724/625`
(ratio `5724/60625`, `9.4416%`), replacing the note's "up to 9.5%" for a named instance.

**Would the claims answer the criterion as written at SCOPE?** Yes. The criterion asked
for an explicit `V` and `C` with the comparison decided exactly, the corner family being the
four product corners plus the monomial pairs; C1 does that, C3 gives the margin, and C2 ties
the same `V` to the note's numerical paragraph. Nothing was narrowed after seeing the
answer: the criterion was written at SCOPE, before the first claim, and the freeze held
(`ar dispatch --check`: no anchor movement, no engine change).

## 2. Where the workflow cost time

* **EXECUTE, one repair round (~4 min).** The first `ar verify` crashed with
  `KeyError: 'columns'` in `ch_independent_recompute`: a claim with `sympy.rhs` but an
  artifact that is a dict (no `columns` key) reaches `cols = table["columns"]` before the
  `params` guard. Fixed by giving the dict artifacts `columns`/`rows` keys. Cost: one
  battery round plus three re-executions.
* **EXECUTE, one repair round (~6 min).** The runbook's `ar exec --script ... --probe`
  appended a *probe-scaled* provenance record as the newest for the artifact, so
  `ch_probe` compared the probe against itself and reported `FAIL`. Fixed by re-running the
  unprobed executions last. Both costs were mechanical, not mathematical.

## 3. What the run got wrong

* **The `--probe` execution in the runbook is a trap.** Following "probe_sensitivity needs
  this" literally produced a `probe_sensitivity FAIL` on a script that is genuinely
  probe-sensitive. False verdict: *"the witness output is hardcoded"*, which would have
  discarded a correct exact certificate.
* **The engine's `ch_independent_recompute` is unguarded on `columns`.** A dict artifact plus
  `sympy.rhs` crashes the whole battery rather than SKIPping. False verdict: none recorded
  (the battery aborted), but the abort is worse than a SKIP.
* **The note mixes two families in one paragraph.** Chasing "the same V shows both numbers"
  was a misreading; the `2.6`-`3.9` factor belongs to the random family. False verdict: *"the
  chain witness is non-coordinate by a factor 2.6-3.9"* (it is `1.0948`).

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| `--probe` exec leaves a scaled provenance record, breaking `probe_sensitivity` | workflow | no (issue only) |
| `ch_independent_recompute` KeyError on a dict artifact with `sympy.rhs` | engine | no (issue only) |
| the `2.6-3.9` factor is a random-family statement, not the chain's | question | yes (ISSUE-1, in the claim gaps) |
| the `2.6-3.9` upper end is optimiser-dependent | question | yes (ISSUE-2, in `review/REVIEW.md`) |
| the witness entries live in `Q(sqrt3, i)`, not `Q` | question | yes (ISSUE-3, in the claim gaps) |

## 5. Would the amendment have been right *before* this run?

* *Do not run `ar exec --probe`; `ch_probe` runs the probe itself.* **Yes** — the channel
  reads its own probe, and the extra execution can only poison the base record.
* *Give every dict artifact a `columns` key, or guard the channel.* **Yes** — the crash is
  reachable by any run that declares `sympy.rhs` on a dict artifact.
* *State the family next to each numerical claim in the note.* **Yes** — it is what the two
  numbers already are, and the run's C2 does it.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| (none) | | |

## Deliberately not landed

| finding | why not |
|---|---|
| engine guard for `ch_independent_recompute` | a sub-agent may not edit `$WS/scripts/arlib/**`; filed as an ISSUE for the weekly review |
| workflow edit to the runbook | same: the runbook is the orchestrator's, not this run's, to change |

## For the weekly job

Cluster with the other runs' engine issues: the `--probe` provenance trap (workflow) and
the `ch_independent_recompute` `columns` KeyError (engine). The three `question`-layer
issues belong to the note: its qudit paragraph should name the family each number describes.