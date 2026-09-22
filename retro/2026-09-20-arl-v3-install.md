# Retrospective: run 2026-09-20-arl-v3-install

- run closed: (pending)
- terminal state: PARTIAL
- written by: the session that performed the installation, on the instruction
  "插件github仓库重大更新,严格执行安装"
- written: 2026-09-20
- material read: `ISSUES.md`, `RECORD.md`, `install/START-HERE.md`, `install/attach.sh`,
  `install/install-check.sh`, `scripts/check_shared.py`, `scripts/check_docs.py`,
  `scripts/ledger.py`, `scripts/ar`, `scripts/tests/test_anchor.py`,
  the whole `install-check.sh` output, and the measured behaviour of the host
- host: Windows 11, WorkBuddy shell (PortableGit 1.2.0 bash), native CPython 3.13.14,
  msys tools from `C:\Program Files\Git\usr\bin`

## 1. What the run established

The repository was updated from the installed v2.0.0 to the remote v3.0.1, whose central
change is architectural: the workflow left the skills directory and now lives in one
canonical workspace, with the skills entry holding a pointer. That change was executed
and verified:

- a full clone at `C:\Users\Andy Lv\ARL`, HEAD `0cc891a582f7`, `core.autocrlf=false`;
- all four agent skills directories on this machine hold the pointer, and
  `scripts/check_shared.py` reports `ok-pointer` for each and exits 0;
- the pre-v3 copy was **moved**, not deleted, to
  `E:\arl\skills\.arl-fork-backup-20260920\autonomous-research-loop`;
- `~/bin/arl` was repointed at the workspace (before this run its target path held
  `SKILL.md` alone, so the v3 layout had broken the launcher) and now exports
  `USERPROFILE`;
- the engine drives end to end through the launcher: `init`, `status`, and
  `run --fixture exhausted` reaching `terminal=EXHAUSTED` with
  `deliverable_checks=['PASS', 'PASS']`.

**Would the claims answer the criterion as written?** The criterion here was the
repository's own Definition of Done -- `install-check.sh` green, exit 0 -- and the answer
is **no**. It reports 13 passed, 3 failed. This is the most important thing the
retrospective can report, and it is why the terminal state is `PARTIAL` rather than
`SOLVED`: the installation is complete and the failure is not in the installation.

## 2. Where the workflow cost time

- **`attach.sh` cannot complete, and fails in the direction that looks like success.**
  It printed `attach <path>` and then an `ln` error, having written a starter `LOCAL.md`.
  Its loop had actually taken the `else` branch, because the `\r` it had picked up made
  `[ -e "$entry" ]` false -- so the pre-existing v2 entry was never touched and nothing
  in the state files said the attach had not happened. Diagnosing this cost the largest
  block of the run. Recorded as ISSUE-3.
- **Four independent host behaviours had to be measured before the scripts could run to
  their own end.** In order: PATH without coreutils; msys path conversion off;
  `USERPROFILE` absent; `sh` spawned from CPython losing conversion. Each presents as a
  different, plausible error (`dirname: command not found`, `C:\c\Users\...`, `Could not
  determine home directory`, `No module named 'arlib'`), and none names its cause. They
  are written up in `LOCAL.md` so the next session pays for them once, not twice.
- **One wasted conclusion.** The first `install-check.sh` run was invoked with `AR_PYTHON`
  pointed at a shell wrapper written to repair `USERPROFILE`. That is a real repair for
  `sh -c` chains, but it breaks every `subprocess` call that uses it as the executable --
  Windows cannot start a shebang script -- so the run reported `test_gate_guards` as
  failing when the suite passes untouched. 12 passed with the wrapper, 13 without. The
  wrapper was the defect and has been removed from the recipe.

## 3. What the run got wrong

For each: what happened, and the false verdict it would have produced. All five are in
the issue ledger; the false verdict is repeated here because that is the field that
decides whether a finding is worth landing.

| id | what happened | false verdict it would have produced |
|---|---|---|
| ISSUE-1 | `check_docs.py` builds its file sets with `str(Path.relative_to(...))`, which renders backslashes on Windows, and compares them against forward-slash names taken from the docs and from `share_manifest.json` | *"ar init does not create `archive/failures.jsonl` / `artifacts/provenance.jsonl`, and the vendored snapshot ships 8 files the review never saw."* Both files exist (measured, 0 bytes); the 8 files are in the manifest. Only the comparison is broken, and it makes the Definition of Done unreachable on Windows. |
| ISSUE-2 | `scripts/ar` exports a POSIX `PYTHONPATH` and depends on msys converting it; `test_anchor.py` spawns `["sh", AR, ...]` from native CPython, where msys does not convert | *"test_anchor fails, so the question anchor or gate G7 is broken."* The guard is fine; the child could not import the engine. |
| ISSUE-3 | `attach.sh` reads a native-Python program's CRLF stdout with `while read`, so every path it builds carries `\r` | *"the attach failed for a filesystem or permission reason"* -- and, worse, the printed line says `attach`, which reads as *"there was nothing to replace"*. Nothing was modified, and no state file records that. |
| ISSUE-4 | `check_shared.py` tests `is_symlink()`; a Windows junction is not a symlink to Python, and through the junction the workspace `WORKFLOW.md` is visible | *"an agent has forked the workflow, and `sh install/attach.sh` will fix it."* On this host `ln -s` makes another junction, so the recommended remedy reproduces the verdict forever. |
| ISSUE-5 | `install-check.sh`'s `mktemp -d \|\| echo /tmp/arl-check-$$` fallback yields a POSIX path that native CPython resolves to `C:\Windows\...` | *"ar init did not create a run directory, so the engine is broken."* The fixture's own two assertions pass when the run directory is writable. |

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| ISSUE-1 `check_docs.py` path separators | engine | no -- engine layer, the weekly job lands it |
| ISSUE-2 `scripts/ar` + non-msys parent | engine | no -- engine layer |
| ISSUE-3 `attach.sh` CRLF from native Python | workflow | no -- amendable only in a retrospective, and the amendment would change the install path this run is standing on |
| ISSUE-4 `check_shared.py` junction vs symlink | workflow | no -- same |
| ISSUE-5 `install-check.sh` temp-dir fallback | workflow | no -- same |
| the `USERPROFILE` / conversion / PATH repairs | *not a finding* | properties of this machine's shell, not of the workflow; they belong in `LOCAL.md` and `~/bin/arl`, and that is where they are |

Default is *question*; none of these is a question finding. Every one is a portability
defect with a mechanism statable in one sentence and a false verdict a reader would have
believed.

## 5. Would the amendment have been right *before* this run?

- **ISSUE-1, `.as_posix()` at two sites: yes.** A portability fix with no dependence on
  this run; `check_docs.py` fails identically on any Windows host, and the first Windows
  installation demonstrates it. It cannot make the check weaker: the same two sets are
  compared, one of them now spelled the same way.
- **ISSUE-2, making `arlib` findable without PYTHONPATH conversion: yes.** The defect is
  a property of the entry point plus the test harness, not of this question.
- **ISSUE-3, stripping the CR: yes.** Any host with native CPython and an msys shell has
  it; the fix is one `tr -d '\r'`.
- **ISSUE-4, accepting a junction: yes, and the one needing most care** -- the check must
  keep rejecting a *copy*, which is what it exists for. Accepting a reparse point that
  resolves to the canonical workspace does not weaken that.
- **ISSUE-5, a fallback the interpreter can resolve: yes.** A fallback that produces an
  unusable path is not a fallback.

All five are *yes* on the "before" test, so none is fitted to this run. They are still not
landed here: the three workflow ones are amendable only in a retrospective, and this is
the retrospective of the installation those amendments would alter.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `LOCAL.md` | every machine-specific value and every measured host behaviour, so the next session does not re-derive them | v3.0.1 |
| `~/bin/arl` (outside the workspace) | resolves `$ARL_WORKSPACE` / `$HOME/ARL` instead of the pre-v3 skills path; exports `USERPROFILE`; the rationale for each repair written down | n/a |
| `runs/2026-09-20-arl-v3-install/` | the run's record, issues and outputs | n/a |

The workspace's own engine and workflow files were **not** edited.

## Deliberately not landed

| finding | why not |
|---|---|
| ISSUE-1, ISSUE-2 (engine) | the engine layer is landed by the weekly maintenance job, not by the run that found the defect -- the engine is the source of the criteria, and a run that rewrites it rewrites what counts as a result |
| ISSUE-3, ISSUE-4, ISSUE-5 (workflow) | amendable in a retrospective, but the retrospective has to cite a defect a *run* demonstrated, and the only run here is the installation itself; changing the install path from inside that installation leaves the install unreproducible |
| adding a `.gitattributes` to the repository | it would fix the `core.autocrlf=true` hazard recorded alongside ISSUE-3, but it is repository surface and `check_docs.py` has no rule for it yet |

## For the weekly job

Cluster on the two engine issues first; they are independent of this machine's shell and
each makes the Definition of Done unreachable on Windows:

- **ISSUE-1** (engine, high) -- `check_docs.py:227,279`, `.as_posix()`.
- **ISSUE-2** (engine, high) -- `scripts/ar:31` + `test_anchor.py:36`. Note the second
  half: `test_anchor.py:17,298` also hardcode `/tmp/...`, a separate Windows portability
  defect in the same file.
- **ISSUE-3** (workflow, high) -- `install/attach.sh:102,120`.
- **ISSUE-4** (workflow, high) -- `scripts/check_shared.py:82,93`. This one and ISSUE-3
  are the same story told twice: *the v3 attach cannot be completed on Windows by the
  documented route*. Landing one without the other leaves `attach.sh --check` and
  `attach.sh` disagreeing.
- **ISSUE-5** (workflow, medium) -- `install/install-check.sh:159,161`.

A second host reporting ISSUE-3 or ISSUE-4 would be worth reading for its `ln -s`
behaviour alone: this host produces junctions, and both findings turn on that.
