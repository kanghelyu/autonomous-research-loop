#!/bin/sh
# preflight.sh -- audit gate A1 for the autonomous-research-loop.
#
# Read-only. It resolves the workspace, probes the four variables the engine reads, probes the
# interpreter for sympy, and prints ready-to-eval export lines. It never edits the workspace,
# never edits the engine, and never clones anything.
#
# The failure it exists to prevent: with AR_MATHLIB / AR_LAKE / AR_PYTHON unresolved, the three
# Lean channels report SKIP and every symbolic channel is silently disabled -- and a battery then
# reports every claim `verified` at a reduced scope with nothing red. SKIP is never a pass.
#
# Usage:
#   sh preflight.sh                    # report only
#   sh preflight.sh --eval             # additionally print export lines suitable for eval
#   . ./preflight.sh --export          # set the variables in the current shell (source it)

set -u

EVAL_LINES=0
EXPORT_NOW=0
for arg in "$@"; do
  case "$arg" in
    --eval)   EVAL_LINES=1 ;;
    --export) EXPORT_NOW=1 ;;
    -h|--help) sed -n '2,20p' "$0"; exit 0 ;;
  esac
done

WS="${ARL_WORKSPACE:-$HOME/ARL}"
fail=0
warn=0

say()  { printf '  %s\n' "$1"; }
ok()   { printf '  OK    %s\n' "$1"; }
bad()  { printf '  FAIL  %s\n' "$1"; fail=$((fail+1)); }
note() { printf '  WARN  %s\n' "$1"; warn=$((warn+1)); }

echo "ARL preflight (audit gate A1)"
echo

# ---------------------------------------------------------------- 1. workspace
echo "1. workspace"
if [ -d "$WS" ]; then
  if [ -f "$WS/WORKFLOW.md" ] && [ -f "$WS/SKILL.md" ]; then
    ok "found a workspace at $WS"
  else
    bad "$WS exists but holds no WORKFLOW.md / SKILL.md -- not an ARL workspace"
  fi
else
  bad "no workspace at $WS"
  say "  fix: git clone https://github.com/kanghelyu/autonomous-research-loop.git \"\$WS\""
  say "       sh \"\$WS/install/attach.sh\""
fi
if [ -z "${ARL_WORKSPACE:-}" ]; then
  note "ARL_WORKSPACE is unset, so the default \$HOME/ARL is in use -- a session that forgets to set it"
  say  "        clones a second copy, which is the fork this repository exists to prevent"
  say  "        export ARL_WORKSPACE=\"$WS\""
fi
echo

# --------------------------------------------------------- 2. python + sympy
echo "2. symbolic interpreter (AR_PYTHON)"
PY="${AR_PYTHON:-}"
candidates=""
if [ -n "$PY" ]; then
  candidates="$PY"
else
  for cand in /usr/bin/python3 python3 /usr/local/bin/python3; do
    [ -n "$candidates" ] && candidates="$candidates $cand" || candidates="$cand"
  done
fi
found_py=""
for cand in $candidates; do
  if command -v "$cand" >/dev/null 2>&1; then
    if "$cand" -c 'import sympy, sys; sys.exit(0 if sympy.__version__ else 1)' >/dev/null 2>&1; then
      found_py="$cand"
      break
    fi
    [ -n "$found_py" ] || found_py=""
    note "$cand runs but has no sympy -- every symbolic channel would be silently disabled"
  fi
done
if [ -n "$found_py" ]; then
  ok "sympy available via $found_py ($("$found_py" -c 'import sympy;print(sympy.__version__)' 2>/dev/null))"
  EXPORT_PY="$found_py"
else
  bad "no interpreter with sympy found; a run with an \`open\` claim cannot reach any terminal state"
  say "  fix: export AR_PYTHON=<python with sympy>, or launch through the bundle wrapper, which probes"
  say "       for sympy instead of trusting PATH"
  EXPORT_PY=""
fi
echo

# ------------------------------------------------------------- 3. Lean lookup
echo "3. Lean toolchain (AR_MATHLIB / AR_LAKE)"
if [ -n "${AR_MATHLIB:-}" ] && [ -d "${AR_MATHLIB:-}" ]; then
  ok "AR_MATHLIB=$AR_MATHLIB"
  EXPORT_MATHLIB="$AR_MATHLIB"
else
  if [ -n "${AR_MATHLIB:-}" ]; then
    bad "AR_MATHLIB is set but is not a directory: $AR_MATHLIB"
  else
    note "AR_MATHLIB is unset -- find_mathlib() does not search ~/lean-mathlib4 among others"
  fi
  guess=""
  for cand in "$HOME/lean-mathlib4" "$HOME/mathlib4" "$HOME/projects/mathlib4" /opt/mathlib4; do
    if [ -d "$cand" ]; then guess="$cand"; break; fi
  done
  for cand in "$HOME"/WorkBuddy*/lean/mathlib4 "$HOME"/WorkBuddy*/*/lean/mathlib4; do
    if [ -z "$guess" ] && [ -d "$cand" ]; then guess="$cand"; break; fi
  done
  if [ -n "$guess" ]; then
    say "  candidate found: $guess"
    EXPORT_MATHLIB="$guess"
  else
    bad "no Mathlib found; all three Lean channels will report SKIP"
    say "  SKIP is never a pass: the run degrades to PARTIAL instead of reaching SOLVED by omission"
    EXPORT_MATHLIB=""
  fi
fi

if [ -n "${AR_LAKE:-}" ] && [ -x "${AR_LAKE:-}" ]; then
  ok "AR_LAKE=$AR_LAKE"
  EXPORT_LAKE="$AR_LAKE"
else
  note "AR_LAKE is unset or not executable -- find_lake() globs ~/.elan/toolchains/*/bin/lake with no"
  say "        extension, so a Windows host's lake.exe never matches"
  guess_lake=""
  for cand in "$HOME/.elan/bin/lake" "$HOME/.elan/bin/lake.exe"; do
    if [ -x "$cand" ]; then guess_lake="$cand"; break; fi
  done
  for cand in "$HOME"/.elan/toolchains/*/bin/lake "$HOME"/.elan/toolchains/*/bin/lake.exe; do
    if [ -z "$guess_lake" ] && [ -x "$cand" ]; then guess_lake="$cand"; break; fi
  done
  if [ -n "$guess_lake" ]; then
    say "  candidate found: $guess_lake"
    EXPORT_LAKE="$guess_lake"
  else
    bad "no lake found; the Lean channels will report SKIP"
    EXPORT_LAKE=""
  fi
fi
echo

# --------------------------------------------------------- 4. shared pointer
echo "4. one workspace, one pointer (fork check)"
if [ -f "$WS/scripts/check_shared.py" ]; then
  py="$found_py"
  [ -n "$py" ] || py="python3"
  if out=$("$py" "$WS/scripts/check_shared.py" 2>&1); then
    ok "$(printf '%s' "$out" | tail -n 1)"
  else
    bad "check_shared.py reports a fork or a stale pointer:"
    printf '%s\n' "$out" | sed 's/^/        /'
    say "  do not re-copy the workflow; install/attach.sh replaces a copy with a symlink"
  fi
else
  note "scripts/check_shared.py absent -- cannot rule out a forked workflow copy"
fi
echo

# ------------------------------------------------------------ 5. bashrc trap
echo "5. shell trap"
if [ -f "$HOME/.bashrc" ] && head -n 20 "$HOME/.bashrc" | grep -q 'return'; then
  note "~/.bashrc appears to return early (non-interactive guard), so exports written below that"
  say "        point are unreachable from any agent shell -- do not rely on .bashrc"
fi
echo

# ------------------------------------------------------------------ summary
echo "summary: $fail FAIL, $warn WARN"
echo

if [ "$EXPORT_NOW" = 1 ] || [ "$EVAL_LINES" = 1 ]; then
  echo "# export lines (eval these, or source this script with --export):"
  echo "export ARL_WORKSPACE=\"$WS\""
  [ -n "${EXPORT_PY:-}" ]      && echo "export AR_PYTHON=\"$EXPORT_PY\""
  [ -n "${EXPORT_MATHLIB:-}" ] && echo "export AR_MATHLIB=\"$EXPORT_MATHLIB\""
  [ -n "${EXPORT_LAKE:-}" ]    && echo "export AR_LAKE=\"$EXPORT_LAKE\""
  echo
fi

if [ "$EXPORT_NOW" = 1 ]; then
  ARL_WORKSPACE="$WS"
  [ -n "${EXPORT_PY:-}" ]      && AR_PYTHON="$EXPORT_PY"
  [ -n "${EXPORT_MATHLIB:-}" ] && AR_MATHLIB="$EXPORT_MATHLIB"
  [ -n "${EXPORT_LAKE:-}" ]    && AR_LAKE="$EXPORT_LAKE"
  export ARL_WORKSPACE
  [ -n "${EXPORT_PY:-}" ]      && export AR_PYTHON
  [ -n "${EXPORT_MATHLIB:-}" ] && export AR_MATHLIB
  [ -n "${EXPORT_LAKE:-}" ]    && export AR_LAKE
fi

if [ "$fail" -gt 0 ]; then
  echo "NOT READY: resolve the FAIL lines above before claiming any kernel- or symbolic-level result."
  exit 1
fi
echo "READY -- re-run the battery and require lean_kernel=PASS (not SKIP) on a criterion at kernel level."
exit 0
