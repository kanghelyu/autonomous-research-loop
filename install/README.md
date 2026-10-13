# install/ — getting this engine onto a machine

Everything in this directory is **generic**: it is about installing and accepting the engine
anywhere, not about any particular research question.

| file | what it is |
|---|---|
| `START-HERE.md` | the runbook: what to install, the Lean toolchain, the MCP configuration, the traps, and the definition of done. Written for the agent on the new machine, not for a human reader |
| `install-check.sh` | the acceptance test. Probes Python/sympy/Lean/mathlib, runs `check_docs.py`, the three test suites and an end-to-end fixture. Exit 0 means installed. **It reads `ARL_WORKSPACE`/`AR_LAKE`/`AR_MATHLIB`/`AR_PYTHON` from the ambient environment**, so export them first or run the bundle's `ar-linux`; `START-HERE.md` §5.1 has the measured cost of not doing so, and explains why one FAIL there can be the project's state rather than the installation's |
| `mcp-lean-lsp.json` | the Lean language server's MCP entry, to merge into the machine's MCP config. Carries notes on the three ways it goes wrong |
| `PROMPT.txt` | the sentence to paste at the agent that will do the install |
| `attach.sh` | the one-copy arrangement: symlink the canonical workspace into every skills directory found, moving a diverging copy aside rather than deleting it |
| `WEEKLY-PROMPT.md` | the sentence to paste at the host that runs the weekly review; it names `workflow/maintenance.md` rather than restating it |
| `TICK-PROMPT.md` | the sentence to paste at the host that runs the hourly campaign tick; it names `workflow/tick.md` and the tick log rather than restating either |

`install-check.sh` serves two layouts with one script, because it is the same acceptance test
either way:

- **from a clone** — this file is `<repo>/install/install-check.sh` and the skill is `..`
- **from the release bundle** — this file sits beside `autonomous-research-loop/`

```sh
sh install-check.sh          # run it from wherever it landed
```

## The release bundle

    sh scripts/make-bundle.sh [--zip]

writes a fresh `~/Desktop/arl-handoff/` (or `ARL_BUNDLE_OUT`) — this directory plus a copy of the skill tree — and the zip of
it. Existing output/archive is refused; choose a fresh path. The bundle is a **build artifact**: regenerate it, never edit it in place. A hand-edited
bundle is a second copy of the same files with the same silent-drift problem that made five
releases invisible to the runs that needed them.

The bundle deliberately **excludes `runs/`, `issues/` and `retro/`**. Those are this
repository's operational history; a bundle carrying them would plant a copy of the ledger on
another machine, which is the same two-copies hazard one level down. A machine that needs
the history clones the repository.

## What is deliberately not here

The Lean toolchain and `mathlib4` (6–10 GB). `START-HERE.md` §3 gives the commands; they are
version-pinned and belong to the machine, not to this repository.
