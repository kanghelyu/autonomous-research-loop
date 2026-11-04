# The shared workspace

One workflow, one copy, every agent on the machine. This file is the contract for
*where* the workflow lives, *what belongs in it*, and why it is not copied per agent.

## What the workspace is for: knowledge, not environment

The workspace exists so that **different agents running the same plugin share one body of
knowledge through one canonical source tree**. An attached agent reads the compact entrypoint
and the relevant current policies. A disk attachment is not proof of a live session's loaded
prompt version; require a current version/hash read and acknowledgment at a safe checkpoint:

1. **The current workflow.** Not a copy from whenever that agent was installed -- the live text.
2. **Every other agent's history.** `runs/` holds what each run asked, what it established and where
   its artifacts are; `issues/` holds what went wrong; `retro/` holds what was concluded. An agent
   starting today reads yesterday's dead ends instead of re-entering them.
3. **A place for its own record.** Its run's entry, issue list and retrospective land where the
   others are read, so the knowledge accumulates in one tree rather than in one agent's context.
4. **Versioned improvement.** Maintenance updates the shared source; an already-running agent
   must read and acknowledge the applicable revision at a safe checkpoint. `check_shared.py`
   checks disk attachment only; it cannot inspect or refresh TRAE's loaded model context.

So the workspace holds **documents and history**: the workflow, the reference material, the run
ledger, the issue ledger, the retrospectives, the changelog, the templates.

## What is *not* in the workspace, and why

**The environment.** No Lean toolchain, no Mathlib checkout, no Python interpreter, no `sympy`, no
model weights. Those are **machine state, not knowledge**: they are gigabytes, they differ per
machine, they are already reachable through environment variables, and putting them in a shared tree
would make the tree impossible to clone, diff or review -- which is the only reason it can be shared
at all. Choose storage from current user policy and actual available space. The historical
Windows profile placed `ELAN_HOME`, Mathlib and runs on a data drive (`$HOME/lean/...`) via
`AR_LAKE` / `AR_MATHLIB` / `--run`; that is not a portable ban on the system drive.
The text workspace may sit anywhere its attachment resolves. The same goes for heavy run artifacts (Lean sources, artifact tables, `lake`
build products): the run directory stays wherever `ar init --run DIR` pointed, and the workspace
keeps its **record** -- the question, the terminal state, the deliverables' paths and hashes.

| | where it lives | how another agent learns it |
|---|---|---|
| the workflow, the ledger, the retrospectives | **the workspace** (committed) | it reads the same tree |
| the interpreter, Lean, Mathlib, model weights | the machine, on storage selected by current policy/capacity | `LOCAL.md` (gitignored) says where, and records the *fact* of what is missing |
| a run's Lean sources, tables, paper | the run directory | the workspace's `OUTPUTS.md` names the path and the hash |
| one machine's absolute paths and quirks | `LOCAL.md`, gitignored | never -- they are not portable, and a shared file that carries them is wrong everywhere else |

That last row is the one that keeps the division honest: an environment fact that costs time to
rediscover -- "the Lean channels `SKIP` here because there is no toolchain, or because a sandbox
cannot see it" -- is written into `LOCAL.md` as a *fact*, so the next agent on that machine starts
from the conclusion instead of the diagnosis. The toolchain itself is never copied into the tree to
make that fact go away.

## Why the workflow is a pointer

`SKILL.md` is the compact mode/routing contract. Its linked policy files provide scoped
procedure; the canonical workspace supplies their current source. The reasons, in order
of how much they cost when ignored:

1. **A copy per agent is a fork per agent.** This machine has more than one agent
   config directory (`~/.workbuddy/`, `~/.workbuddy-ai/`, `~/.agents/`, and whatever
   the next tool adds). Before v3.0.0 the skill existed as a full copy in two of them
   and they diverged: five releases of a guard were invisible to the runs that needed
   it. A guard that is not in the copy your agent loaded is not a guard.
2. **A workflow update has one source.** Every continuing agent explicitly loads that
   revision; separate copies require separate attachment and revision checks.
3. **The runs must be readable in one place.** The run ledger, the issue ledger and
   the retrospectives are how the workflow improves. Split across agents they become
   three partial histories nobody can cluster.

The pointer costs one indirection and buys all three.

The pointer also states the shape of what the engine verifies -- eleven channels, three of them
Lean, and that an absent toolchain makes those three `SKIP` while `SKIP` is never a pass. That
is not padding: a pointer that names a file is, to an agent that does not follow it, a skill with
no capability list, and the capability list is what such an agent reports. "This machine has no
Lean checking" is a fact about the machine; "this skill has no Lean checking" is a false claim
about the engine, and the one line in the pointer is what keeps the two apart.

## The canonical path

| what | where |
|---|---|
| the workspace | `$ARL_WORKSPACE`, defaulting to `$HOME/ARL` |
| the workflow | `$ARL_WORKSPACE/WORKFLOW.md` |
| this repository | `https://github.com/kanghelyu/autonomous-research-loop` (upstream repository) |

The workspace is a git clone of that repository. It is the only copy: every agent's
skill directory holds a **symlink** to it or a minimal routing pointer. Check both the
attachment and the revision a live worker acknowledges; stale copied workflows are forks.

Every path in this repository is written in terms of `$HOME`, `$ARL_WORKSPACE` and the
environment variables the engine already reads, never in terms of one machine's user
name -- `check_docs.py` fails the build on a hardcoded home directory. The concrete
values for *this* machine, if any differ, belong in `LOCAL.md` at the workspace root,
which is gitignored. `install/attach.sh` writes a starter `LOCAL.md` when one is absent.

If the workspace is missing, the first agent to need it creates it:

```sh
WS="${ARL_WORKSPACE:-$HOME/ARL}"
git clone https://github.com/kanghelyu/autonomous-research-loop.git "$WS"
sh "$WS/install/attach.sh"          # point every agent's skills directory at it
```

## Attaching a new agent

```sh
sh install/attach.sh --check        # report only: who points here, who has a fork
sh install/attach.sh                # symlink the workspace into every skills dir found
```

**The skills directories are discovered by shape, not by a list of product names**: any hidden
directory in `$HOME` that has a `skills/` subdirectory, plus `~/.config/*/skills` and `~/skills`.
That is not a stylistic preference. The first version enumerated `.workbuddy*`, `.claude*` and
`.codex*`, and it was blind twice over -- it missed a Windows agent's `.trae-cn/skills`, and it
missed five of the ten skills directories on the machine it was written on (`.agent-flow`,
`.codebuddy`, `.hermes`, `.omni-flow`, `.zcode`). A list of names is a list somebody has to
remember to extend, which is the same defect as a copy of a skill that somebody has to remember
to update. `check_shared.py --list-dirs` prints the set it found; treat that, not any list in a
document, as the answer to "which agents are covered".

`attach.sh` never deletes. A diverging copy is moved aside to
`<skills-dir>/.arl-fork-backup-<date>/` and the path is printed, so the divergence can
be read before it is discarded -- a fork is evidence about how the drift happened.

## Detecting a fork

```sh
python3 scripts/check_shared.py     # exit 1 if any agent entry points somewhere else
```

The check resolves every `autonomous-research-loop` entry under the discovered skills
directories and asks one question: **does it point at the canonical workspace?** A
symlink is resolved; a directory is read for its pointer line. Anything that points
elsewhere, or that holds no pointer at all, is reported as a fork with the remedy.
The weekly maintenance job runs this; a run does not need to.

Do not point `--run` at `$ARL_WORKSPACE/runs/`: that directory is the *index* of runs, not a place
for one. Use `~/arl-runs/<slug>` or a session directory -- the table above is the reason, not a
style preference about directories.

## Two machines

The unit of this design is **one machine, one workspace**. A second machine gets its *own*
clone at its own canonical path -- it does not copy the first one's directory, and it must not:
a copied workspace is a fork with a different hostname, and the two ledgers would then disagree
about what happened without either being wrong.

What is shared across machines is the **repository**. The workflow arrives by `git pull`; each
machine's runs land in its own `runs/`, `issues/` and `retro/`, and are shared by being pushed.
So a weekly review on either machine sees both machines' runs after a pull, which is the point of
putting the ledger in the repository.

| | macOS example | Windows example |
|---|---|---|
| workspace | `$HOME/ARL` | `%USERPROFILE%\ARL` |
| pointer's shell | POSIX `sh` | Git Bash; PowerShell spells home `$env:USERPROFILE` |
| `attach.sh` | `sh`, symlinks | `sh` from Git Bash; a symlink needs Developer Mode or `MSYS=winsymlinks:nativestrict` |
| if symlinks are unavailable | -- | copy the **pointer** into the skills directory; never the workflow. `check_shared.py` then reports `ok-pointer` instead of `ok-symlink` |
| `ledger.py`, `check_shared.py`, `check_guards.py`, `check_docs.py` | portable Python 3, standard library only | same |

Two operational rules that follow, and the second one is the one that bites:

- **`LOCAL.md` is per machine and must stay that way** (the table at the top of this file says what
  belongs in the workspace and what belongs in it). Editing one machine's `LOCAL.md` to describe
  another makes both wrong.
- **Synchronize under an authorized integration lease, preserving dirty and live state.** Do
  not automatically pull into an active owner's tree. When registries conflict, preserve both
  event histories with identities/order/provenance checked rather than select one side blindly. A resolution that leaves conflict markers
  behind fails `ledger.py check` as an unparseable line, which is how the mistake announces
  itself instead of silently shortening the history.
