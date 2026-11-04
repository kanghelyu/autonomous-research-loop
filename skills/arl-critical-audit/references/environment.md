# Environment — the four variables, and why an agent shell cannot see them

The workflow's own words: **"this machine has no Lean checking" and "this skill has no Lean
checking" are different statements, and the second is false.** The channels exist. What goes missing
is the *toolchain lookup*, and it goes missing silently.

## The four variables

| variable | unset → | symptom |
|---|---|---|
| `AR_MATHLIB` | the Lean channels cannot find a Mathlib | all three Lean channels report **`SKIP`**, and a battery then reports every claim `verified` at a *reduced* scope **with nothing red** |
| `AR_LAKE` | the same | as above |
| `AR_PYTHON` | **every symbolic channel is silently disabled** | the engine takes whichever `python3` is first on `PATH`; if that one has no `sympy`, every identity claim stays `open` — and a run with an `open` claim cannot reach a terminal state, so an end-to-end fixture reads as *broken engine code* rather than as an unset variable |
| `ARL_WORKSPACE` | the workflow resolves to the default `$HOME/ARL` | a workspace anywhere else means one session that forgets to set it clones a **second copy** — the fork the repository exists to prevent |

## Why the exports do not reach you

The measured cause is **not** merely "a non-interactive shell does not source `~/.bashrc`". It is
that `~/.bashrc` **returns at its own head**:

```sh
case $- in *i*) ;; *) return;; esac
```

so on a host whose exports sit at line 118, and whose installer writes them *below* that return
line, **no agent shell can ever reach them**. This is worth knowing before spending a session
debugging the engine.

## The lookups are also too narrow by default

- `find_mathlib()` searches `~/WorkBuddy AI/*/lean/mathlib4`, `~/mathlib4`, `~/lean/mathlib4`,
  `~/projects/mathlib4`, `/opt/mathlib4`. A complete Mathlib at `~/lean-mathlib4` is in **none** of
  them.
- `find_lake()` globs `~/.elan/toolchains/*/bin/lake` with **no extension**, while the file on a
  Windows host is `lake.exe` — so the glob never matches.

Setting the variables explicitly is therefore mandatory, not defensive.

## Symptoms, and what each one actually means

| symptom | means | do this |
|---|---|---|
| `lean_kernel=SKIP` and a green battery | the criterion's scope is unreachable | export `AR_MATHLIB` / `AR_LAKE`; re-run and require `PASS` |
| every identity claim `open`, engine "broken" | `AR_PYTHON` points at an interpreter without `sympy` | point it at one with sympy, or launch through the bundle wrapper, which probes for sympy instead of trusting `PATH` |
| `exit=2, wrote_output=False` then a `FileNotFoundError` from the provenance layer | `ar exec --script` resolves the path against the **caller's** cwd, not the run root | pass an absolute script path |
| whole stretches of the phase chain silently do not run | a driver that `cd`s and then calls `ar` by a relative path | call the CLI by absolute path |
| `G2` refuses although the roles were recorded | dispatch lines are keyed to the phase the run is **in** when they are recorded | record each phase's roles *after* moving into that phase; if the gate already refused, move back, re-record, close, advance |
| `G2` refuses although the literature pass happened | the phase's `ar lit` pass was not recorded | record every phase's literature pass before closing its gate |
| the weak-tactic probe "closes everything" | the probe was run with a relative path | absolute paths from the start |
| `install-check.sh` reports one failure | `ledger.py check` counts a run in flight as a defect for having no output | count the causes, do not read the exit code — the honest reading of a single FAIL on a machine with live runs |

## The campaign's own paths, and the two that no longer exist

| path | what it is |
|---|---|
| `<campaign>/note/` | the full-record notes — the source of truth |
| `<campaign>/lean/` | the Lean formalisation, a git repository on `main` |
| `<campaign>/papers/` | the submittable products; **one directory each, with its own builder** |
| `<campaign>/records/` | the **only** records folder. `.md` only |
| `<campaign>/tooling/` | support: `night15h.py`, `freeze/` (**never edit**), `queue/` (**never edit**) |
| `../tbd/` | the parked material. **Never touched, never cited** |

**`assessments/` and `workspaces/` do not exist any more.** They were renamed to `records/` and
`papers/`. Measured 2026-09-26: a live agent team's five member prompts still resolved
`assessments/ULTIMATE-GOAL-2026-09-25.md` and `workspaces/<product>/`, and a set of records still
cites them — so the prompts point at nothing, every dispatch resolves a path that is not there, and the
failure is silent. **When a directory is renamed, grep for the component (`workspaces`), not for the
literal full path** — that is failure mode 2 in the parent skill, and this is the second time it has been
paid for.

## Liveness — the handshake that comes before any work

```sh
cd <campaign> && python3 tooling/night15h.py status
# BEACON <age> (<ALIVE|YIELD|STALE-DEAD>, writer, step) | ...
python3 tooling/night15h.py beat --writer <name> --step <id> --note "<one line>"
```

- **`ALIVE`** → a session is live. **Write no file, not even a memory line.** Stop. This is the cheap path.
- **`YIELD` / `STALE-DEAD`** → take over: beat, then work the first unfinished row of the table, and
  re-beat at least every 20 minutes.
- On stopping, beat with **`YIELD`** in the note so the next firing takes over at once instead of waiting
  out a staleness window.
- The helper's "minutes to close" constant is **informational, not a stop condition**. Do not read it as
  a deadline, and do not let it end a round that is mid-rebuild.
- The beacon lives in `tooling/.beacon.json`. It is an **orphaned-state-file hazard**: it must be
  re-pointed *before* any folder containing it is emptied, or the keep-alive dies silently reporting
  `NO-BEACON`.

## The acceptance test

The skill's own definition of done is: **`install-check.sh` is fully green, exit code 0; nothing else
counts as installed.** Three sections worth running by hand:

```sh
python3 $WS/scripts/check_docs.py        # docs and implementation agree
python3 $WS/scripts/check_shared.py      # every agent skills directory points at the one workspace
sh      $WS/install/install-check.sh     # the end-to-end fixture
```

`check_shared.py` reporting anything other than `ok-pointer` per entry is a **fork**, and a fork is
how a guard becomes invisible to the runs that needed it. Repair with `install/attach.sh`, which
replaces the copy with a symlink — **never** by re-copying the workflow.

## Cost model (so the preflight is not paid for repeatedly)

- A warm language-server session answers `lean_goal` / `lean_diagnostic_messages` /
  `lean_multi_attempt` in **seconds**. A `lake env lean <file>` invocation loads Mathlib's oleans and
  costs **minutes**. The load dominates, so speed comes from *fewer invocations*, not shorter proofs.
- The engine caches compiles **by content**: a file you rewrite is compiled again, a file you leave
  alone is not. So iterate against the language server and hand the engine a file you have stopped
  editing — a typo fix invalidates the verification of everything in that file.
- Concurrency is charged at roughly **1 GB per worker with 3 GB headroom**, default cap 6. The
  earlier "7 GB per worker, workers=1" model left 19 of 20 cores idle for a whole round.
- Measured wall clock per run on a frozen question: **3–16 minutes, median ≈ 9**. `--budget-min` is a
  ceiling, not an estimate: budgeting "ten hours per agent" produced three runs of work.
