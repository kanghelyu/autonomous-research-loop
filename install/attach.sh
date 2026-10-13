#!/bin/sh
# attach.sh -- point every agent's skills directory at the one canonical workspace.
#
# Run this on a machine that has more than one agent, and after cloning the workspace on
# a new one. It preserves divergent directories and symlinks by moving them aside to
# <skills-dir>/.arl-fork-backup-<date>/ and the path is printed, because a fork is
# evidence about how the drift happened.
#
#   sh install/attach.sh --check      # report only, same as scripts/check_shared.py
#   sh install/attach.sh --dry-run    # say what would change
#   sh install/attach.sh              # do it
#
# The skills directories are **discovered by shape** -- any hidden directory with a `skills/`
# subdirectory -- rather than from a list of product names, because the list is what missed an
# agent the first time (`.trae-cn/skills` on a Windows machine). `scripts/check_shared.py
# --list-dirs` prints the set it found, and a directory that holds no other skill is noted.
#
# Windows: run it from Git Bash (it is POSIX `sh`) and read `workflow/workspace.md`'s "Two
# machines" section first. Creating a symlink there needs Developer Mode or
# `MSYS=winsymlinks:nativestrict`; without it the sanctioned fallback is a **copy of the
# routed entry** that explicitly reads the canonical SKILL.md and resolves its policies;
# copying the current relative-reference SKILL.md alone is incomplete.
#
# Environment: ARL_WORKSPACE (default $HOME/ARL), ARL_PYTHON (default python3 on PATH).

set -eu

WS="${ARL_WORKSPACE:-$HOME/ARL}"
REPO="https://github.com/kanghelyu/autonomous-research-loop.git"
NAME="autonomous-research-loop"

CHECK_ONLY=0
DRY=0
for arg in "$@"; do
  case "$arg" in
    --check)   CHECK_ONLY=1 ;;
    --dry-run) DRY=1 ;;
    -h|--help) sed -n '2,12p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) echo "unknown option: $arg" >&2; exit 2 ;;
  esac
done

PY="${ARL_PYTHON:-}"
if [ -z "$PY" ]; then
  if command -v python3 >/dev/null 2>&1; then PY=python3
  else echo "ERROR: no python3 on PATH; set ARL_PYTHON" >&2; exit 2; fi
fi

if [ ! -f "$WS/WORKFLOW.md" ]; then
  if [ "$CHECK_ONLY" = 1 ]; then echo "ERROR: no workspace at $WS (check is read-only)" >&2; exit 2; fi
  echo "no workspace at $WS -- cloning the workflow"
  if [ "$DRY" = 1 ]; then echo "  (dry run: would clone $REPO)"; exit 0; fi
  git clone "$REPO" "$WS"
else
  echo "workspace: $WS"
fi
WS="$(cd "$WS" && pwd -P)"

if [ "$CHECK_ONLY" = 1 ]; then
  exec "$PY" "$WS/scripts/check_shared.py" --workspace "$WS"
fi

# A starter LOCAL.md: the machine-specific values the generic docs deliberately do not
# carry. Gitignored, so the repository stays portable and this file stays true.
if [ ! -f "$WS/LOCAL.md" ]; then
  if [ "$DRY" = 1 ]; then
    echo "would write a starter $WS/LOCAL.md"
  else
    echo "writing a starter $WS/LOCAL.md"
    cat > "$WS/LOCAL.md" <<'LOCAL_EOF'
# LOCAL.md -- this machine's values

Gitignored. The shipped docs are written in terms of `$HOME`, `$ARL_WORKSPACE` and the
environment variables the engine reads; anything that is true only here belongs in this
file. Fill in what differs, and nothing else -- a value that is machine-independent and
lives here is a value that will be wrong on the next machine.

## Workspace

    ARL_WORKSPACE=~          # the canonical workspace; default $HOME/ARL

## Interpreter the engine picks

    # scripts/ar resolves $AR_PYTHON, then an isolated venv, then python3 on PATH.
    # If sympy is installed in a venv the resolution does not reach, the symbolic
    # channels SKIP silently -- pin it here rather than trusting the SKIP.
    AR_PYTHON=

## Lean toolchain (only needed for the kernel channels)

    AR_LAKE=
    AR_MATHLIB=

## Agent skills directories on this machine

    # Written by install/attach.sh. Every one of them must point at the workspace.
    # Regenerate with: sh install/attach.sh --check

## Notes
LOCAL_EOF
  fi
fi

if [ "$DRY" = 1 ]; then
  echo "--- directories that would be attached ---"
  "$PY" "$WS/scripts/check_shared.py" --workspace "$WS" --list-dirs
  echo "--- current state (unchanged) ---"
  "$PY" "$WS/scripts/check_shared.py" --workspace "$WS" || true
  exit 0
fi

DATE="$(date +%Y%m%d)"

"$PY" "$WS/scripts/check_shared.py" --workspace "$WS" --list-dirs | while read -r dir; do
  [ -n "$dir" ] || continue
  entry="$dir/$NAME"
  # A skills directory that holds nothing else is worth saying out loud: the discovery is by
  # shape (`<hidden dir>/skills`) rather than by a list of product names, so a directory
  # planted by something unrelated would otherwise be attached to in silence.
  if [ ! -e "$entry" ] && ! ls "$dir"/*/SKILL.md >/dev/null 2>&1; then
    echo "note     $dir holds no other skill; attaching here anyway (use --check to see the set)"
  fi
  if [ -L "$entry" ]; then
    if [ "$(cd "$entry" && pwd -P)" = "$WS" ]; then
      echo "ok       $entry (symlink)"
      continue
    fi
    echo "replace  $entry (symlink to the wrong place)"
    backup=$(mktemp -d "$dir/.arl-fork-backup-$DATE-XXXXXX")
    mv "$entry" "$backup/$NAME"
  elif [ -e "$entry" ]; then
    backup=$(mktemp -d "$dir/.arl-fork-backup-$DATE-XXXXXX")
    echo "backup   $entry -> $backup/$NAME   (a second copy of the workflow is a fork)"
    mv "$entry" "$backup/$NAME"
  else
    echo "attach   $entry"
  fi
  ln -s "$WS" "$entry"
done

echo
echo "state after attaching:"
"$PY" "$WS/scripts/check_shared.py" --workspace "$WS"
echo
echo "For other hosts, route their skill entry to the complete canonical tree:"
echo "  $WS/SKILL.md (reread current instructions and resolve policy paths here)"
echo "  A standalone copied SKILL.md is incomplete; verify the actual host loader."
