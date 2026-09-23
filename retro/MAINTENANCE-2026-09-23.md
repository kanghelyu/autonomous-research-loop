# Maintenance note: 2026-09-23

- starting HEAD: `da68231c45d139c3dbe152d5cb9f7f54d1e9d2ac`
- tree at start: dirty — 11 modified paths plus the ledger records of runs 20–32 untracked; the
  previous commit had landed the three-tier Lean feedback model, and the working tree carried the
  round's lessons on top of it
- runs in flight: **none** — `ledger.py check` reports `32 run(s), 0 open`
- mode: **full**

## Health check

| check | result |
|---|---|
| `ledger.py check` | `OK -- 32 run(s), 0 open, 36 issue(s), all records complete` |
| `check_shared.py` | `OK -- every entry points at the one workspace` (one `ok-symlink` entry) |
| `check_docs.py` | `OK -- 11 channels, 8 gates, all subcommands, the documented run layout, the MathAtlas bridge, the pointer and the ledger contract agree with the implementation; budgets 88/130 (pointer) and 770/820 (workflow)` |
| `check_guards.py` (every guard fired, tree restored) | `OK -- 16 guards fired, and the tree was restored after each` |
| `write_agents.py --check` | `OK -- 8 agent definitions match the generator` |
| test suites (4) | all passed: `test_anchor` (all anchor tests passed), `test_delegation_gate`, `test_gate_guards`, `test_lean_path` |
| fixtures (`exhausted`, `fabrication`) | both reached `EXHAUSTED` with the negative-result report |
| fixture `solved` | not run — no change touched the Lean path, the gates, the terminal logic or the anchor |

No health-check failure this week, so the review proceeded on complete data.

## Material read

- `runs/registry.jsonl`: 32 runs, the last 13 (runs 20–32) opened and closed since the previous note.
  The round's plan is `/home/kanghelyu/TRAE/masa-selection-2026-09-20/PLAN-runs27plus.md`; all seven of
  its nodes (P1–P7) closed at `SOLVED`, 18 new kernel claims, 100 → 118.
- `issues/registry.jsonl`: 36 issues — 13 `engine`, 7 `workflow`, 4 `ledger`, 12 `question`. The
  `question` layer is the round's mathematics (each run's declared boundary); the three other layers
  are this note's business.
- `retro/*.md`: the 13 retrospectives of the round, plus the two earlier maintenance notes.
- `retro/CHANGELOG.md`: what has already been landed, so a finding is not re-landed.

## Clusters

| cluster | runs citing it | layer | bar met? | action |
|---|---|---|---|---|
| the concurrency model in the policy docs is wrong: `6.6 GB` is shared mmap, not a per-worker cost, and the derived `N = 1` left a 20-core host running one core | -- (the host measurement, and the round's own plan §0 which repeated the wrong model) | workflow | yes — a measurement on the host, re-run five times | **landed** |
| the criteria freeze hashes the channel spec, so a per-claim numeric channel must be declared at `HYPOTHESIS` | `2026-10-09-masa-ce-unique` (run 20) | workflow | yes — one run, with the false verdict recorded | **landed** (in the tree before this note; committed here) |
| the engine's weak-tactic probe replicates only the last declaration, so a multi-claim file needs a local probe of every claim | `2026-10-09-masa-ce-unique` (run 20) | workflow | yes — one run | **landed** (same) |
| `workflow/archive-obsidian.md` told runs to run `ar ledger issue`, a subcommand that does not exist | `2026-10-09-masa-ce-unique` (run 20) | workflow | yes — one run, the command fails | **landed** (same) |
| a numeric channel's `pass` can be satisfied by the empty set: an upper bound, a finite set, or a container that keeps its cancelled elements | `2026-10-09-masa-ce-unique`, `2026-10-10-masa-modulus`, `2026-10-13-masa-composite`, `2026-10-19-masa-generic`, `2026-10-20-masa-thin`, `2026-10-21-masa-poly` | engine (a channel) | the evidence bar is met six times over, but the change is to **what counts as a verified result** | **needs the user** — see below |
| `ledger.py outputs` does not deduplicate by `(id, path, artifact)`, so a corrected hash leaves the superseded value in the registry | `2026-10-17-masa-cycle`, `2026-10-18-masa-union` (ISSUE-2 of each) | engine (the ledger tool) | yes — two independent runs citing the same defect | **deferred** — see below |

## Landed

| file | what changed | false verdict the old behaviour would have produced |
|---|---|---|
| `workflow/parallelism.md` | the measurement table carries the 2026-09-23 concurrency curve (1 → 3.84, 2 → 2.07, 4 → 1.33, 6 → 0.94–1.02, 8 → 0.83–0.98 s/file), the note that the `6.6 GB` RSS is shared mmap, the picker formula `N_lean = min(6, max(1, (avail_GB − 3) / 1))`, and the `ar decision` assumption text | the old policy computed `workers=1` on a 20-core host and left 19 cores idle; the *intermediate* curve's "knee at 6, 8 degrades to 2.38 s/file" would have capped a host that measurably keeps improving to 8 — that point was taken while the zram experiment was churning the same host and is **not reproduced** |
| `scripts/parallel_lean.sh` | `PER_WORKER_GB=1`, `HEADROOM_GB=3`, `MAX=6` (was 7 GB/worker, `N = 1`), with the header comment rewritten to the re-measured curve | the wrapper itself printed `workers=1 (MemAvailable=10GB, 7GB/worker)` and ran the batch serially |
| `SKILL.md` | item 3 of the read-order now says milestone compiles run several-wide and that the 6.6 GB is shared mmap; `version: 3.2.4` | an agent reading only the pointer would repeat the memory-bound model |
| `WORKFLOW.md` | the ordering rule records that the freeze hashes the channel spec; a new hard rule requires a local weak-tactic probe of every registered claim | a run could not wire the numeric channel it had promised, and a multi-claim file shipped unbacked "no weak tactic closes it" statements |
| `workflow/archive-obsidian.md` | `ar ledger issue` → `python3 "$WS/scripts/ledger.py" issue` | the documented command does not exist, so a run following it would report a finding it never recorded |
| `workflow/lessons.md` | 15 new lessons from runs 20–32 (the freeze channel spec, the line-range attribution of probe errors, the `WithLp` instance wall, `dotProduct`, the check-vacuity family, `omit` placement, and the rest) | the next run repeats a defect this round paid a compile for |
| `retro/CHANGELOG.md` | two rows for 3.2.4 | a change with no line in the CHANGELOG did not happen |

## New guard demonstration

None landed this week. No new engine guard was added, so there is nothing to demonstrate; the
`check_guards.py` run above is the existing sixteen.

## Rejected, and why

Nothing was rejected this week. The two findings that are not landed are **deferred** and **waiting on
the user**, not refused.

## Deferred

| issue | why | what would unblock it |
|---|---|---|
| `ledger.py outputs` keeps the superseded hash (`2026-10-17-masa-cycle` ISSUE-2, `2026-10-18-masa-union` ISSUE-2) | the bar for an engine change is met (two independent runs, same defect), but landing it needs a case in `scripts/check_guards.py` that injects the fault — a second `outputs` call for one path — asserts the refusal, and rolls the tree back. That demonstration was not written this week | a session that writes the guard case first; the fix itself is a key change in `ledger.py outputs` from `path` to `(id, path, artifact)` |

## Waiting on the user

**One change to what counts as a verified result.** The check-vacuity family — a numeric channel whose
`pass` is satisfied by the empty set, or by a container that cannot represent zero — has now been
found by six runs (`2026-10-09`, `2026-10-10`, `2026-10-13`, `2026-10-19`, `2026-10-20`,
`2026-10-21`). The rule is landed in `workflow/lessons.md`; what is *not* landed is the only version
that would stop it mechanically: a battery-level check that a `pass` condition mentions its sample
count, or that a representation can express the trivial element. That is a change to the battery, and
the contract says the user decides those — so it is presented here and not landed.

The concrete question: **should `ar verify` refuse a numeric claim whose artifact declares no sample
count?** It would have caught all six occurrences and it cannot be satisfied by a channel that
examined nothing. Against it: it constrains the shape of every numeric channel, including one whose
family is a single constructed instance.

## Published

- commit: `d0c513fd828124e9c16a84aaa2fa37f1f590f895` — `da68231..d0c513f main -> main`
- version: 3.2.4 (`version:` in `SKILL.md`, two rows for it in `retro/CHANGELOG.md`)
- verified: `git ls-remote origin main` returns `d0c513fd828124e9c16a84aaa2fa37f1f590f895`, i.e. the
  remote ref equals local `HEAD`. The blob-sha check against the contents API returned **404** for
  every file, which the contract records as expected for a private repository on an unauthenticated
  fetch and not as a failure. Local blob shas, for a later comparison:
  `SKILL.md` `2821cf08dc22`, `workflow/parallelism.md` `8f0f45e6dd8c`,
  `scripts/parallel_lean.sh` `786405167533`.
