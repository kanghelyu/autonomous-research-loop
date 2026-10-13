# autonomous-research-loop -- cross-machine installation instructions

**Who this is for**: the agent that has to install this on a new machine. Non-interactive throughout: do
not ask the user questions, and when you hit something with no solution, stop and report honestly which
step you are stuck on.

**What this package is**: a fully autonomous research-loop engine that takes a question in and produces
either a paper or an honest negative result (the version is in `SKILL.md` under `version:` -- do not
hard-code a version number in any document, it drifts). It is for mathematics and mathematical physics.
The host coordinator executes supported literature, computation, Lean verification,
independent review and writing within current authorization. The engine's unit states
SOLVED/PARTIAL/EXHAUSTED do not certify the entire scientific goal. Installation launches
no research or recurring jobs. Routine implementation choices use justified defaults.

Installation acceptance requires dependency and self-test success. Run install-check.sh and
report each failure's cause. A live-project ledger failure is separate from installation
health; it must be disclosed, not hidden by a generic green claim or forced project closure.

---

> ## ⚠️ Read this first: size and location
>
> There are two kinds of thing here, and only one of them is small.
>
> | | size | where it goes |
> |---|---|---|
> | **the workspace** (workflow + run ledgers + retrospectives, all text) | text plus retained history; measure actual size | anywhere; `%USERPROFILE%\ARL` on `C:` is fine |
> | **the environment** (Lean toolchain, Mathlib, interpreter, model weights) | **6-10 GB, and still growing during `lake build`** | a data drive with room; respect measured LOCAL.md storage constraints |
> | **one run's artefacts** (Lean source, tables, the paper) | unbounded | a data drive, **outside** the workspace (`ar init --run`) |
>
> Large things are **never copied into the workspace**; the environment is reached through
> `ELAN_HOME` / `AR_LAKE` / `AR_MATHLIB` / `AR_PYTHON`. On Windows: install to `D:\lean\`, set those
> variables when those LOCAL.md constraints apply. The concrete commands are in the **warning box at the start of §3**.
>
> **The converse also matters**: do not move the workspace around, or refuse to clone it, because of
> "space" without measuring its actual retained history; and being cloneable / diffable / shareable is the whole reason it
> exists (the boundary is in `workflow/workspace.md`).

## What is in the package

| file | purpose |
|---|---|
| `START-HERE.md` | this file |
| `PROMPT.txt` | the launch instruction you can paste to an agent (the sentence you send by hand) |
| `install-check.sh` | the acceptance script: probes dependencies, runs the engine's self-check, three assertion suites and an end-to-end fixture |
| `mcp-lean-lsp.json` | the MCP configuration fragment for the Lean language server, to be merged into this machine's config |
| `MANIFEST.txt` | sha256 of every file in the package, to confirm the transfer was not corrupted |
| `attach.sh` | attaches the workspace to every skills directory on this machine (as a symlink; a copy is moved aside, not deleted) |
| `WEEKLY-PROMPT.md` | the instruction to paste into the weekly scheduled task: it points at `workflow/maintenance.md` and nothing else |
| `TICK-PROMPT.md` | the instruction to paste into the hourly campaign tick's scheduled task: it points at `workflow/tick.md` and nothing else |
| `autonomous-research-loop/` | the workspace itself (revision in SKILL.md; without `.git` and operational history) |
| `SKILL-FEEDBACK.md` | **a proposal, not a rule**: defects and lessons reported back by research sessions using this engine, awaiting the maintainer's ruling. **Do not change the skill on the strength of it, and do not treat it as this machine's behaviour spec.** |

---

**About `SKILL-FEEDBACK.md`**: it is the product of the rule that "changing the skill goes through a
proposal" -- a research run that finds a defect writes it here, and the maintainer decides whether it
lands. Two of the current entries are worth noting: one is that **criterion freezing did not cover
`comment`/`gaps`** (so the frozen part of a claim was true while the unfrozen prose asserted a false
theorem, and editing that prose moved not one hashed byte); the other is that **a literature check that
only reaches abstract pages errs in both directions** -- a **negative** conclusion like "this precedent
does not exist" is as unverified as a positive one, and in a novelty judgement it is the more dangerous
of the two, because it looks like diligence while actually inflating novelty. Both are still proposals.

## Optional GPU capability

Numerical research can use an available CUDA GPU, including RTX 3080 Ti, following
`references/gpu-compute.md` and `workflow/parallelism.md`. GPU support is optional:
a CPU-only installation remains valid, and numerical output does not become proof.
Run `scripts/gpu_probe.py` with the intended campaign interpreter to record device and
backend availability. Only an explicit `--smoke` runs a tiny device operation. Acquire
its lease through `scripts/gpu_job.py` on Linux during authorized setup/execution.
Reuse existing environments; use current backend installation documentation for an
isolated environment when dependency setup is within scope. Do not change shared drivers,
install a second engine or claim readiness from nvidia-smi alone. Record device budgets
and interpreter paths in LOCAL.md; keep portable policies hardware-independent.

## 0. First, be clear about what must be installed and what can wait

| component | required? | consequence of skipping it |
|---|---|---|
| Python **3.10+** (3.12+ better) | **required** | nothing runs at all. Current installer requires 3.10+; older 3.9.6 measurements are historical |
| `sympy` | **strongly recommended** | every symbolic channel `SKIP`s and identity-style assertions stay `open` forever |
| elan + the Lean 4 toolchain | needed if you want formalisation | the three Lean channels `SKIP` and **theorem-style assertions cannot be verified** (see the important consequence in §5) |
| mathlib4 (already compiled) | as above | as above; this is the only step that eats time |
| `uv` + `lean-lsp-mcp` | optional | use available LSP when supported; bounded local CLI verification remains available |
| anything for `ar mathatlas` | **do not install** | that is a separate offline snapshot and the loop does not need it; install `numpy onnxruntime tokenizers` only if you want to use it |

**The core engine uses only the Python standard library.** The single third-party dependency is `sympy`,
and it is there for the generated computation scripts.

---

## 1. Install the workspace (one copy, shared by every agent on the machine)

SKILL.md is the compact scope and routing contract. Attach the complete canonical tree;
relative policy references require it. Existing sessions must reread changed files and
acknowledge the loaded revision; disk attachment does not prove context adoption.
Reuse an existing engine instead of cloning over it. The following clone is for a missing
workspace under an authorized installation, never for a live dirty checkout.

```sh
WS="${ARL_WORKSPACE:-$HOME/ARL}"
git clone https://github.com/kanghelyu/autonomous-research-loop.git "$WS"
sh "$WS/install/attach.sh"           # attach the workspace to every skills directory on this machine
sh "$WS/install/attach.sh" --check   # re-check: who points here, and who has kept a copy
cd "$WS"
```

From the archive (no git history): put `autonomous-research-loop/` somewhere fixed as the workspace and
run the same `attach.sh`:

```sh
WS="${ARL_WORKSPACE:-$HOME/ARL}"
if [ -e "$WS" ]; then
  echo "Existing workspace: inspect and preserve it; do not copy over it" >&2
  exit 2
fi
mkdir -p "$WS"
cp -R ./autonomous-research-loop/. "$WS"/
sh "$WS/install/attach.sh"
```

`attach.sh` turns `autonomous-research-loop` in each skills directory into a **symlink** to the
workspace; if a **copy** is already there, it first moves the copy to
`<skills-dir>/.arl-fork-backup-<date>/` and then creates the link -- it does not delete, because the fork
is itself the evidence of how this happened. `scripts/check_shared.py` is an independent entry point for
the same check: exit code 1 means some agent is not pointing at the workspace.

`WORKBUDDY_CONFIG_DIR` is the configuration root for this installation, and the skills live in
`$WORKBUDDY_CONFIG_DIR/skills/`. `attach.sh` discovers those directories itself -- **let it report once,
do not guess.**

Self-check immediately after installing (both layouts are recognised):

```sh
sh "$WS/install/install-check.sh"
python3 "$WS/scripts/check_shared.py"
```

> **Attach the complete canonical tree.** A standalone copied SKILL.md cannot resolve
> its relative policy references; copying the workflow creates a divergent fork. This machine once had two full
> copies (`~/.workbuddy/skills/` and `~/.workbuddy-ai/skills/`), and after the fork five releases of a
> guard were completely invisible to the runs that needed them. To change the workflow elsewhere: point
> `ARL_WORKSPACE` at it, do not copy it.

---

## 2. Python and sympy

```sh
python3 --version                     # needs >= 3.9 (3.9.6 and 3.13.12 measured working)
python3 -m pip install sympy
python3 -c 'import sympy; print(sympy.__version__)'
```

If `pip` reports `externally-managed-environment` (common on Homebrew / Debian), **do not add
`--break-system-packages`**; create a venv and point the engine at it:

```sh
python3 -m venv ~/.arl-venv
~/.arl-venv/bin/pip install sympy
export AR_PYTHON=~/.arl-venv/bin/python      # the engine's entry script honours this variable
```

The entry point `scripts/ar` resolves in this order: `AR_PYTHON` →
`~/.workbuddy-ai/binaries/python/envs/default/bin/python` → `python3` → `python`. It prints a warning
when it cannot find sympy; it does not degrade silently.

---

## 3. The Lean toolchain (the only time-consuming step, about 6-10 GB)

> **Storage example from the historical Windows host; current LOCAL.md constraints govern.** The toolchain plus compiled Mathlib
> is 6-10 GB and keeps growing during `lake build`. Install it on a data drive with room, then **point at
> it with environment variables**:
>
> ```sh
> # Windows (Git Bash): install on D:, leave C: alone
> export ELAN_HOME=/d/lean/elan            # PowerShell: $env:ELAN_HOME="D:\lean\elan"
> export AR_LAKE=/d/lean/elan/bin/lake
> export AR_MATHLIB=/d/lean/mathlib4
> # same for the run directory -- do not let it land in a user directory on C:
> #   ar init --run /d/arl-runs/<slug>
> ```
>
> **Measure actual workspace size, including retained history.** Its location follows current storage constraints and
> can live anywhere. It **does not** hold the toolchain, Mathlib, the interpreter, model weights, or a
> run's heavy artefacts (Lean source, tables and the paper stay in the `--run` directory). That boundary
> is in `workflow/workspace.md`.

Reuse the installed project-pinned toolchain first. Install only when formalisation and dependency installation are authorized; the pinned commands below are historical examples, not a reason to replace a current working toolchain. The commands (same on macOS / Linux):

```sh
# 1) elan itself + a pinned Lean toolchain
curl -sSfL https://raw.githubusercontent.com/leanprover/elan/master/elan-init.sh | sh -s -- -y --default-toolchain none
export PATH="$HOME/.elan/bin:$PATH"
elan toolchain install leanprover/lean4:v4.35.0-rc2
elan default leanprover/lean4:v4.35.0-rc2

# 2) mathlib4, in one of the places the engine finds automatically
git clone https://github.com/leanprover-community/mathlib4 ~/mathlib4
cd ~/mathlib4 && cat lean-toolchain        # must match the toolchain above; if not, reinstall to match
lake exe cache get                          # fetch the precompiled cache. Skipping this compiles from source: hours
lake build                                  # optional but recommended: stops the MCP's first `lake serve` timing out
```

The engine's search order (`scripts/arlib/lean.py` -- **follow it, do not invent paths**):

- `lake`: `AR_LAKE` → `lake` on `PATH` → `~/.elan/toolchains/*/bin/lake`
- `mathlib4`: `AR_MATHLIB` → `~/WorkBuddy AI/*/lean/mathlib4` → `~/mathlib4` →
  `~/lean/mathlib4` → `~/projects/mathlib4` → `/opt/mathlib4`

So `~/mathlib4` is the least trouble; anywhere else, `export AR_MATHLIB=/path/to/mathlib4`.

**If the toolchain installation fails halfway** (on macOS, unpacked artefacts in a sandboxed environment
carry a `com.apple.provenance` extended attribute, which makes elan's final `rename` fail with
`Operation not permitted`): strip the attribute and rename by hand:

```sh
find ~/.elan/toolchains/*.tmp -exec xattr -c {} + 2>/dev/null
mv ~/.elan/toolchains/leanprover--lean4---v4.35.0.tmp ~/.elan/toolchains/leanprover--lean4---v4.35.0-rc2
elan toolchain list
```

---

## 4. Configure the MCP (the Lean language server)

```sh
curl -LsSf https://astral.sh/uv/install.sh | sh
export PATH="$HOME/.local/bin:$PATH"
uv tool install lean-lsp-mcp
```

**Merge** the `lean-lsp` entry from `mcp-lean-lsp.json` into this machine's agent MCP configuration
(`$WORKBUDDY_CONFIG_DIR/mcp.json`, usually `~/.workbuddy/mcp.json` or `~/.workbuddy-ai/mcp.json`), under
`mcpServers` -- **add just that one entry, do not overwrite the whole file**.

```json
"lean-lsp": {
  "type": "stdio",
  "command": "/Users/YOU/.local/bin/uvx",
  "args": ["lean-lsp-mcp"],
  "env": {
    "PATH": "/Users/YOU/.elan/bin:/opt/homebrew/bin:/usr/bin:/bin:/usr/sbin:/sbin",
    "LEAN_LOG_LEVEL": "WARNING"
  }
}
```

Replace both `/Users/YOU` with this machine's real home directory (they must be **absolute** paths).
Three points:

1. **`PATH` must contain `~/.elan/bin`**, or the server cannot find `lake`/`lean`.
2. **Do not set `ELAN_HOME`**, and do not set `--lean-project-path`, provided elan is installed at the
   default `~/.elan` and that toolchain is installed.
3. **Without `--lean-project-path`, tool calls must pass absolute file paths.** A relative path does not
   raise an error; it silently returns an empty result `{}`, which is very easily misread as "the server
   is broken".

**Writing MCP configuration does not prove tool availability.** Inspect the actual host
tool inventory; a Trust click/restart is required only where that host actually reports it.

---

## 5. Acceptance: run `install-check.sh`

```sh
cd ~/Desktop/arl-handoff        # or wherever you unpacked it
sh install-check.sh
```

It probes Python / sympy / Lean / mathlib, then runs `check_docs.py`, three test suites (51 + 16 + 21
assertions) and an end-to-end fixture. Full exit-zero acceptance applies to an isolated installation fixture; on a live engine disclose dependency/self-test results separately from ledger-state failures. For any FAIL
item, give the raw output in the report; do not just say "roughly usable".



### 5.1 The environment the check itself needs -- and why a green install can still run blind

`install-check.sh` resolves `ARL_WORKSPACE` / `AR_LAKE` / `AR_MATHLIB` / `AR_PYTHON` from the
**ambient environment** only, so export them before running it, or run the bundle's launcher
(`ar-linux`) instead, which supplies them. Measured 2026-09-25 on this machine with all four unset --
the normal state of a non-interactive agent shell, because `~/.bashrc` returns immediately for a
non-interactive shell and `setup-linux.sh` writes its exports *below* that return:

| environment | `install-check.sh` |
|---|---|
| nothing exported | **13 passed, 4 failed, 3 warnings** |
| the four supplied | **20 passed, 1 failed, 0 warnings** |

Both missing values degrade silently, which is why this gets a section rather than a line:

* **`AR_PYTHON` unset** -> the engine takes whichever `python3` is first on `PATH`. Where that is a
  managed interpreter with no `sympy`, **every symbolic channel `SKIP`s** and identity claims stay
  `open`. Two of the four failures above were this single defect: the symbolic channels, and the
  end-to-end fixture, which cannot reach its terminal state while any claim is `open`.
* **`AR_MATHLIB` unset** -> the three Lean channels `SKIP`. `SKIP` is never a pass, so a `formal`
  claim cannot be judged `verified` and a run can reach no better than `PARTIAL`.

A `SKIP` caused by a missing environment variable is indistinguishable in the artifact from a `SKIP`
caused by a machine that genuinely cannot check the claim. Set the four explicitly, and confirm that
the acceptance output names the interpreter and the Mathlib checkout you expect.

**The one remaining failure is not an installation failure, and it has two causes worth naming.**
`install-check.sh` also runs `ledger.py check`, which reads the *project's* state rather than the
installation's. `scripts/ledger.py:569` requires **every** run in the registry to carry at least one
registered output -- with no exemption for `status: open`, so a run that is still in flight, and
therefore by construction has no deliverable yet, is counted as a defect. Worse, the message it
prints (`scripts/ledger.py:571`) offers a remedy the implementation does not have: *"or states the
absence in RECORD.md"* names a mechanism that no code path reads, so the documented escape does not
exist either. Both are engine-layer defects and belong in the issue ledger, not in a fixed install.

Historical observation on the original host: **`install-check.sh` failed on unfinished
in-flight ledger outputs**, so inspect current failure causes rather than forcing an active run to close for an installation receipt. Read
the summary line and the FAIL *causes*, and separate them: an installation failure names a dependency
(Python/sympy/Lean/mathlib) or a test suite; a project-state failure names a run id.

## 6. The first real run (only when research execution is authorized)

```sh
AR=~/Desktop/arl-handoff/autonomous-research-loop/scripts/ar
mkdir -p ~/arl-runs && sh $AR init --run ~/arl-runs/first --question "your research question verbatim"
sh $AR next    --run ~/arl-runs/first     # read this file and do what it says
sh $AR status  --run ~/arl-runs/first
```

Then loop through the operating procedure in `WORKFLOW.md`. **Read these three first, in order**:

1. `SKILL.md` -- the compact mode and policy-routing contract;
2. `WORKFLOW.md` -- the operating contract: five hard guarantees, the phase machine, the commands, the
   hard rules, the verification battery, the anchor;
3. `workflow/ledgers.md` -- what this run must record, where, and with which command; when the run is
   over, retrospect it with `workflow/retrospective.md`.

Read things in `references/` on demand; do not pull them all in at once.

**The ledger is part of the loop, not a closing formality.** `ar init` is accompanied by
`ledger.py open`, which opens a record; file a defect with `ledger.py issue` the moment you find it;
write the retrospective with `ledger.py retro` after `ar finish`; then `close` (which is refused without
a retrospective). Every run record lands in the workspace, where an explicitly authorized maintenance review can inspect them together.

---

## 7. Pitfalls already paid for on this machine (follow them and save yourself hours)

1. **`bash`'s `grep`/`find` can silently return nothing in some environments**, which gets misread as
   "this symbol is not in the code". Search contents with `python3` or `rg`; do not trust an empty
   `grep` result.
2. **Do not install elan inside a sandbox** (see the provenance problem in §3). Use an ordinary
   terminal.
3. **A missing `sympy` is silent**: every symbolic channel `SKIP`s and assertions stop at `open`, which
   looks like "not run yet" rather than "installed wrong". After installing, always verify with the last
   line of §2.
4. **Two ways to call `ar`**: `sh scripts/ar <cmd>`, or `python3 -c 'from arlib.cli import main; main()'`
   with `scripts/` on `PYTHONPATH`. **Do not** use `python3 -m arlib.cli`; `arlib` is not on that path.
5. **`ar run --fixture solved` needs Mathlib** and takes about 3-8 minutes; `exhausted` and
   `fabrication` take seconds, so run those first.
6. **Three kinds of file, three kinds of permission** (written up in `WORKFLOW.md` under "What a run may
   edit"): the ledgers (`runs/`/`issues/`/`retro/`) **must** be written; the workflow (`WORKFLOW.md`,
   `workflow/`, `README.md`, `install/`, `agents/`) may be changed only during the **retrospective**
   phase, and only citing a defect this run demonstrated; the **engine** (`scripts/arlib/**`, a gate, a
   channel, `check_docs.py`, the tests) **may not be changed during a run at all** -- write the defect
   with its evidence into the issue ledger (`--layer engine`), and let the weekly maintenance task (which
   has no run in flight) land it. The reason: the engine is the source of the criterion for what counts
   as a result, and a criterion rewritten by the party being judged means no two runs are ever judged by
   the same rules.
7. **Inside the sandbox you cannot see a toolchain outside the workspace.** Measured (2026-09-21): a
   process inside the agent sandbox hitting `~/.elan` or `~/mathlib4` gets "file does not exist" while
   the same path exists outside the sandbox -- which shows up as all three Lean channels `SKIP`ping
   together and looks like "Lean was never installed". Diagnose by running `ls` **in the same process**,
   never by drawing a conclusion from another shell's result.
   **The fix is to put the toolchain where the sandbox can see it and point `AR_LAKE` / `AR_MATHLIB` at
   it explicitly -- not to stuff it into the shared workspace.** The workspace holds **knowledge and
   history** (the workflow, the run ledgers, the retrospectives), not an environment: the toolchain,
   Mathlib, the interpreter and model weights are machine state, several GB, different per machine, and
   putting them in would make this workspace impossible to clone / diff / review -- and being shareable
   is its only reason to exist. The **fact** that this machine "has no toolchain / the sandbox cannot see
   it" (not the toolchain itself) goes into `LOCAL.md`, so the next agent does not have to diagnose it
   again.
8. **`lake exe cache get` is mandatory**, or `lake` compiles mathlib from source: that is the difference
   between **hours** and seconds.
9. **Do not use Lean to look up lemmas.** A local clone plus ripgrep offline (8,536 `.lean` files
   measured on this machine) is millisecond-fast and exact; making the elaborator try repeatedly costs a
   full import per attempt. Use the LSP's search tools only for semantic retrieval (you remember the
   shape or meaning but not the name).
10. **Do not use `lake build` as a checking device.** It triggers a full downstream rebuild after any
    upstream change. To check one file use `lake env lean FILE`.
11. **After changing the engine, compile it with a genuinely old interpreter.** An instance caught while
    packaging: a one-line f-string in `arlib/driver.py` used a backslash escape inside an expression,
    which only PEP 701 allows -- it compiled on the machine it was written on (Python 3.12+) and is a
    straight `SyntaxError` on 3.9/3.10/3.11, with **the whole engine refusing to start**. Note that
    `ast.parse(src, feature_version=(3,9))` **does not catch** this (that flag does not fully implement
    the restriction); only `python3.9 -m py_compile` does. It has been fixed, but this is the routine
    check when adding code:

    ```sh
    find scripts -name '*.py' -exec /usr/bin/python3 -m py_compile {} +
    ```

---

## 8. What is **not** in this package, and why

- **No Lean toolchain and no mathlib4** (about 6-10 GB, against a 1.3 MB archive). Install them per §3.
- **No `.git`**. This is a snapshot, not a repository clone. For history, go to
  `github.com/kanghelyu/autonomous-research-loop` (private).
- **No restoration of the absolute paths in `examples/`**: the absolute paths in the three example runs
  have been compressed to `~`. They are **evidence** (produced by the code of the time); do not
  regenerate them to make some check pass.

---

## 9. Three things you must report to the user after installing

1. The complete output of `install-check.sh` and its exit code.
2. The actual state of Lean and sympy: the verbatim output of `lake --version`, the verbatim output of
   `elan show` inside the mathlib4 directory, and the verbatim output of
   `python3 -c 'import sympy; print(sympy.__version__)'`.
   If any of them is missing, **state plainly which channels will therefore `SKIP` indefinitely** -- the
   concrete consequence being that assertions of type `formal` cannot be judged `verified`, so a run can
   reach no better than `PARTIAL`.
3. The MCP Trust status. Only the user can click that; an agent cannot do it for them.
