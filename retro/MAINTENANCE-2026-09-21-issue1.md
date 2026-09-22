# MAINTENANCE note — 2026-09-21 (on-demand engine fix, user-authorized)

**Trigger**: 用户直接要求修复 ISSUE-1（属主授权——常规下 engine 层由 weekly job 落地，
本次为 on-demand），随后要求 push + bump 版本。

**Starting HEAD**: e1606ac (v3.2.1); working tree was already dirty with ledger
artifacts and two files being edited by a parallel agent (`scripts/arlib/state.py`,
`scripts/check_docs.py` per LOCAL.md).

## Health check (before, unchanged anyway)

- `ledger.py check`: OK — 2 runs, 0 open, 7 issues, all records complete.
- `check_shared.py`: OK — every entry points at the one workspace.
- `check_docs.py`: OK — 11 channels, 8 gates, layout, MathAtlas, pointer, ledger agree.
- `test_delegation_gate.py`: PASS. `test_gate_guards.py`: PASS.
- `test_lean_path.py` / `test_anchor.py`: **blocked by pre-existing Windows sandbox
  limits** (stub lake is a shebang script not executable via subprocess on Windows;
  cli subprocess path translation, both in LOCAL.md). Not regressions from this fix.

## The fix (ISSUE-1)

`scripts/arlib/lean.py` `DIAG` regex: file part `[^:\n]+` -> `(?:[A-Za-z]:)?[^:\n]+`.
Cause: on Windows hosts every diagnostic line starts with a drive-letter colon
(`E:\...`), which the old file pattern could not contain, so `compile_file` parsed
zero diagnostics; the three Lean channels share that one `diag["errors"]` read
(F9/F15), and `too_weak_probe` then misreported every weak-tactic replica as
"closed" — a false FAIL for the non-trivial C1–C3 statements.

## Demonstration (end-to-end, real toolchain)

`verify_issue1_fix.py`: replicates the engine's probe-generation + span rule on the
real Windows-path probe of `lean/round1/C1.lean`; post-fix DIAG parses 10 error
lines and `closed_by` is empty (statement correctly judged non-trivial, probe PASS).
Before the fix the same input parsed 0 errors -> all tactics "closed" -> FAIL.

## Landed (updated after user requested push + bump)

- commit `21078b3` — `scripts/arlib/lean.py` only (rebase onto origin/main v3.2.2).
- commit `e419464` — v3.2.3: `SKILL.md` version bump (3.2.2 -> 3.2.3).
- pushed `6a551b1..e419464` to `origin/main`; `git ls-remote` == local HEAD.
- pointer re-sync: `arl-attach.py --apply` refreshed all six agent skills dirs
  (`.workbuddy`, `.workbuddy-ai`, `.claude`, `.codex`, `.trae-cn`, `.zcode`);
  `check_shared.py` OK — every entry points at the one workspace.
  Note: the attach script is not idempotent on a re-run — a leftover
  `.arl-fork-backup-20260921/autonomous-research-loop` from a previous attach made
  `os.rename` raise WinError 183; worked around by moving dated `.old-NNN` copies
  aside. Engine-layer candidate for the weekly job (not filed here).
- ISSUE-1 closed-in-ledger recorded as ISSUE-2 (fix reference) in
  `issues/registry.jsonl`.
- NOT committed/pushed (belongs to a parallel agent / run ledger, left untouched):
  `scripts/arlib/state.py`, `scripts/check_docs.py` (parallel agent), the `runs/`,
  `issues/`, `retro/` ledger artifacts created by run 2026-09-21-masa-k1-multisite.

## False verdict the old behaviour would have produced

A non-trivial, kernel-passing Lean statement FAILing `lean_statement_fidelity` with
"closed by weak tactic(s) rfl, trivial, …" solely because the compiler's error
locations were invisible to the parser — which is exactly what ran 2026-09-21 on
claims C1–C3 and mislabeled the run's terminal state as `EXHAUSTED / refuted`.

## Post-fix acceptance (2026-09-21 evening)

After the fix was pushed (v3.2.3, commits `21078b3` + `e419464`), the run
`2026-09-21-masa-k1-multisite` was re-verified end to end:

- re-freeze under the fixed engine (battery refuses a moved engine, correctly);
- first re-run still FAILed 3/3 (`too_weak`) — the disk compile cache
  (`lean/.compile-cache.jsonl`) had held pre-fix `rc=1, errors=[]` entries keyed
  only on (file content, toolchain, timeout), so the fix was invisible; clearing
  the cache made the battery green;
- after cache clear: `ar verify` → **3/3 verified at kernel scope**
  (lean_statement_fidelity PASS on C1, C2, C3);
- anchor discharged with C1+C2+C3; G6 closed on the render; `ar finish` →
  **terminal SOLVED**, "3 assertion(s) passed every verification channel";
- ledger updated to SOLVED (superseding the ISSUE-1-mislabeled EXHAUSTED);
  cache-staleness finding filed as ISSUE-3 (engine layer, weekly job).

**Derived finding (ISSUE-3)**: the Lean compile cache must be keyed on the engine
implementation hash (at least lean.py), or a parser/channel bugfix is invisible
until the cache is cleared by hand.