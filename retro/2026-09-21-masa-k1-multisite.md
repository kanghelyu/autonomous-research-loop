# Retrospective: run 2026-09-21-masa-k1-multisite

- run closed: 2026-09-21
- terminal state: EXHAUSTED (engine labeling; see the correction in section 1)
- written by: the orchestrator of the run
- written: 2026-09-21
- material read: `ISSUES.md`, `RECORD.md`, decisions ledger, `progress.log`,
  `archive/failures.jsonl`, `claims.jsonl`, the deliverable

## 1. What the run established

C1 (Fin-n per-site identity), C2 (stacked k-site identity) and C3 (strict off-axis
drop) were written as Lean kernel sources over `Fin n -> Real` / `Fin k -> VN 3`, all of
which compile with `lake env lean` at rc=0 with no `sorry` and no user axiom; the
battery's `lean_kernel` and `lean_obligations` channels PASS on all three, and an
independent arithmetic recompute (40 draws of unit/orthogonal data, |lhs-rhs| <
1e-9) reports no violation.

**Would the claims answer the criterion as written before they existed?** Yes - the
claim set is exactly the anchor's terms: the Fin-n generalization of `dot_sq_of_unit_orth`
plus the off-axis strict-decrease corollary, at `kernel` scope - **if** the Lean channels
had been allowed to count. They were not: the run's state reads `EXHAUSTED / every
candidate assertion was refuted`, and that sentence is **false**. No claim was refuted on
mathematics or by counterexample. All three failed a single channel,
`lean_statement_fidelity`, through the known F9/F15 defect: the engine's `DIAG` regex
(`arlib/lean.py`) cannot parse Windows absolute paths (`[^:\n]+` stops at the drive-letter
colon), so the weak-tactic probe's error list is empty and every replica is misreported as
"closed by a weak tactic". The kernel work is real and re-checkable (`lean_kernel` PASS,
obligations PASS, statement pinning PASS, probe genuinely fails all weak tactics when
compiled directly); the terminal labeling is an engine artifact, filed as ISSUE-1.

## 2. Where the workflow cost time

- **VERIFY (dominant cost, ~19 min of 39)**: per-claim `lake env lean` (single-site compile
  ~30-60 s from the machine record) plus one weak-probe compile per claim; the compile cache
  hid repeats between runs. Not wasteful *per se* - the honest cost of Lean checks.
- **Two repair rounds on the Lean file layout** (docstring containing the word `sorry`; and a
  docstring immediately preceding the last theorem breaking the weak-probe generator). Each
  round cost a fresh ~30-60 s compile. The first was a genuine source defect (a docstring word
  tripping `scan_source` - cheap to have caught at write time); the second was the probe
  generator's *last-theorem-`:= by`* layout requirement, documented in `references/protocol.md`
  but easy to violate. A one-line checklist at EXECUTE write-time would have saved both rounds.
- **Ledger `record` two failed attempts** - ISSUE-6 (Windows backslashes in `re.sub`
  replacement); routed around by dropping `--run-dir`, already-filed defect, no extra engine
  work this run.

## 3. What the run got wrong

- **I, the run, put the literal word `sorry` in a docstring** ("No `sorry`, no user axiom").
  `scan_source` scans comments too; the first battery failed all three claims on
  `lean_kernel` for a word in a comment, not for a proof gap. **False verdict avoided**: the
  kernel channel would have failed a file that compiles clean - this is exactly the
  self-review hazard the battery exists to catch, and it worked as intended once the comment
  was reworded.
- **I, the run, placed a `/--` docstring on the last theorem**, which the weak-probe
  generator (which injects `set_option` after the file's last `:= by` region) turned into a
  parse error that made every replica look "closed" even on POSIX paths. Reworked the comment
  to a non-doc `/- ... -/`.
- Engine defect (not this run's doing): ISSUE-1 / F9 / F15 - Windows absolute paths invisible
  to `DIAG`, so `too_weak` concluded "closed by weak tactics" for a statement that all weak
  tactics genuinely fail to prove. **False verdict**: `lean_statement_fidelity` FAIL on a
  non-trivial, kernel-passing statement; carried into the terminal state as "refuted".

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| `sorry` in docstring trips scan_source (whole-word regex on comments) | brief | no - a one-line write-time check is a workflow-layer suggestion; see section 5 |
| last-theorem docstring breaks weak-probe generator | engine (roundtrip.py layout coupling) | no - engine layer, WEEKLY only |
| DIAG regex fails on Windows absolute paths | engine | no - filed ISSUE-1; weekly job lands it |
| ledger `record --run-dir` backslash escape (ISSUE-6) | ledger | no - previously filed, worked around |

## 5. Would the amendment have been right *before* this run?

- **Write-time `scan_source` self-check (don't spell `sorry`/`admit`/`axiom` in comments)**: yes
  and trivial - but it is a *documented practice*, not a workflow amendment; nothing in the
  workflow layer needs to change for it.
- **Probe generator last-theorem coupling / Windows-path `DIAG`**: both engine-layer,
  already in the issue ledger as F9/F15 and now ISSUE-1. A run may not land them; the weekly
  maintenance job must, since both have bitten at least two real runs independently.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| - | none (all findings engine/ledger layer; nothing to amend in the workflow layer) | - |

## Deliberately not landed

| finding | why not |
|---|---|
| weak-probe generator last-theorem coupling | engine layer; weekly job |
| DIAG Windows-path regex | engine layer; ISSUE-1 already filed with evidence; weekly job |
| ledger `record --run-dir` (ISSUE-6) | ledger layer; previously filed |

## For the weekly job

Cluster with the other issues: ISSUE-1 (this run) with F9/F15 (SKILL-FEEDBACK) - the three
Lean channels share one `diag["errors"]` path and one compile, plus the Windows-path regex
failure, are the same root cause and should be fixed together; ISSUE-6 (ledger backslash),
already separately recorded. The engine fix for ISSUE-1 makes `ar verify` on this machine
report truthful `lean_statement_fidelity` verdicts; until then, runs on this host cannot
discharge a `kernel`-scope anchor through the battery, and their kernel work should be
recorded as evidence + compilation (as sections 50-52 did) rather than through `ar verify`.