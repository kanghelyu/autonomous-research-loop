# The shared workspace

One workflow, one copy, every agent on the machine. This file is the contract for
*where* the workflow lives and *why* it is not copied per agent.

## Why the workflow is a pointer

`SKILL.md` in this repository is a pointer, not the contract. It names one absolute
path -- the workspace -- and the workspace holds the workflow. The reasons, in order
of how much they cost when ignored:

1. **A copy per agent is a fork per agent.** This machine has more than one agent
   config directory (`~/.workbuddy/`, `~/.workbuddy-ai/`, `~/.agents/`, and whatever
   the next tool adds). Before v3.0.0 the skill existed as a full copy in two of them
   and they diverged: five releases of a guard were invisible to the runs that needed
   it. A guard that is not in the copy your agent loaded is not a guard.
2. **A workflow update must reach every agent at once.** With one copy there is
   nothing to synchronise. With copies, "updated" is a claim about one of them.
3. **The runs must be readable in one place.** The run ledger, the issue ledger and
   the retrospectives are how the workflow improves. Split across agents they become
   three partial histories nobody can cluster.

The pointer costs one indirection and buys all three.

## The canonical path

| what | where |
|---|---|
| the workspace | `$ARL_WORKSPACE`, defaulting to `$HOME/ARL` |
| the workflow | `$ARL_WORKSPACE/WORKFLOW.md` |
| this repository | `https://github.com/kanghelyu/autonomous-research-loop` (private) |

The workspace is a git clone of that repository. It is the only copy: every agent's
skill directory holds a **symlink** to it, or a copy of the 60-line pointer. Both are
safe; a copy of the *workflow* is not.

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

`attach.sh` never deletes. A diverging copy is moved aside to
`<skills-dir>/.arl-fork-backup-<date>/` and the path is printed, so the divergence can
be read before it is discarded -- a fork is evidence about how the drift happened.

## Detecting a fork

```sh
python3 scripts/check_shared.py     # exit 1 if any agent entry points somewhere else
```

The check resolves every `autonomous-research-loop` entry under the known skills
directories and asks one question: **does it point at the canonical workspace?** A
symlink is resolved; a directory is read for its pointer line. Anything that points
elsewhere, or that holds no pointer at all, is reported as a fork with the remedy.
The weekly maintenance job runs this; a run does not need to.

## What is *not* in the workspace

Heavy run artifacts. Lean sources, artifact tables and `lake` build products stay
wherever `ar init --run DIR` was pointed -- typically a session directory outside this
tree. The workspace holds the run's **record**: the question, the terminal state, the
deliverables with their hashes, the issues, and the retrospective. That is what makes
the ledger reviewable in a git diff; the artifacts are reached through the paths and
hashes the record names.

Do not point `--run` at `$ARL_WORKSPACE/runs/`: that directory is the *index* of runs,
not a place for one. Use `~/arl-runs/<slug>` or a session directory.
