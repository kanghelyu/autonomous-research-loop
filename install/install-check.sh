#!/bin/sh
# Acceptance test for an autonomous-research-loop installation.
#
# Exit 0 means the loop is installed and working on this machine. Anything else is a
# failure and the raw output of the failing section is the report -- "mostly works" is
# not a result. Written to be non-interactive: it never asks and never waits.
#
# Usage:  sh install-check.sh
set -u

# Two layouts, one script. In the release bundle the skill sits beside this file; in the
# repository clone this file is `install/install-check.sh` and the skill is the parent. The
# script has to serve both, because it is the same acceptance test either way.
HERE="$(cd "$(dirname "$0")" && pwd)"
SKILL="$HERE/autonomous-research-loop"
if [ ! -f "$SKILL/SKILL.md" ] && [ -f "$HERE/../SKILL.md" ]; then
    SKILL="$(cd "$HERE/.." && pwd)"
fi
AR="$SKILL/scripts/ar"

PASS=0
FAIL=0
WARN=0

ok()   { PASS=$((PASS+1)); printf '  [ ok ]   %s\n' "$1"; }
bad()  { FAIL=$((FAIL+1)); printf '  [FAIL]   %s\n' "$1"; }
warn() { WARN=$((WARN+1)); printf '  [warn]   %s\n' "$1"; }
head_() { printf '\n== %s\n' "$1"; }

[ -d "$SKILL" ] || { echo "no skill tree: looked beside this script and in its parent" >&2; exit 2; }
[ -f "$AR" ]    || { echo "the skill has no scripts/ar entry point" >&2; exit 2; }

printf 'autonomous-research-loop installation check\n'
printf 'skill: %s\n' "$SKILL"
printf 'version: %s\n' "$(sed -n 's/^[[:space:]]*version: //p' "$SKILL/SKILL.md" 2>/dev/null | head -1)"

# ---------------------------------------------------------------- python and sympy
head_ "Python"
PY=""
for c in "${AR_PYTHON:-}" "$HOME/.workbuddy-ai/binaries/python/envs/default/bin/python" \
         "$(command -v python3 2>/dev/null || true)" "$(command -v python 2>/dev/null || true)"; do
    [ -n "$c" ] || continue
    [ -x "$c" ] && { PY="$c"; break; }
done
if [ -z "$PY" ]; then
    bad "no Python interpreter found; install python3 or set AR_PYTHON"
else
    V="$("$PY" -c 'import sys;print("%d.%d"%sys.version_info[:2])' 2>/dev/null)"
    ok "interpreter: $PY (Python $V)"
    case "$V" in
        3.1[0-9]|3.[2-9][0-9]|[4-9].*) ok "version >= 3.10" ;;
        *) bad "Python $V is below 3.10" ;;
    esac
    if "$PY" -c 'import sympy' >/dev/null 2>&1; then
        ok "sympy $("$PY" -c 'import sympy;print(sympy.__version__)' 2>/dev/null)"
    else
        bad "sympy is missing: every symbolic channel will SKIP and identity claims stay open"
        printf '           fix: %s -m pip install sympy   (or a venv, then export AR_PYTHON=...)\n' "$PY"
    fi
    if "$PY" -c 'import numpy' >/dev/null 2>&1; then
        ok "numpy present (only needed by the optional ar mathatlas surfaces)"
    else
        warn "numpy absent: fine for the loop, needed only for ar mathatlas"
    fi
fi

# ---------------------------------------------------------------- lean toolchain
head_ "Lean toolchain"
LAKE=""
[ -n "${AR_LAKE:-}" ] && [ -x "${AR_LAKE:-/nonexistent}" ] && LAKE="$AR_LAKE"
if [ -z "$LAKE" ]; then
    if command -v lake >/dev/null 2>&1; then LAKE="$(command -v lake)"; fi
fi
if [ -z "$LAKE" ]; then
    for c in "$HOME"/.elan/toolchains/*/bin/lake; do
        [ -x "$c" ] && { LAKE="$c"; break; }
    done
fi
if [ -z "$LAKE" ]; then
    warn "lake not found (looked at AR_LAKE, PATH, ~/.elan/toolchains/*/bin/lake)"
    warn "the three Lean channels will SKIP; kind: formal claims cannot reach verified"
else
    ok "lake: $LAKE"
    LV="$("$LAKE" --version 2>&1 | head -1)"
    ok "$LV"
    if command -v elan >/dev/null 2>&1 || [ -x "$HOME/.elan/bin/elan" ]; then
        ok "elan: $("$HOME/.elan/bin/elan" toolchain list 2>/dev/null | tr '\n' ' ')"
    else
        warn "elan not on PATH (lake still runs, but toolchain switching will not)"
    fi
fi

# ---------------------------------------------------------------- mathlib4
head_ "mathlib4"
ML=""
[ -n "${AR_MATHLIB:-}" ] && [ -f "${AR_MATHLIB:-/nonexistent}/lakefile.lean" ] && ML="$AR_MATHLIB"
for c in "$HOME"/mathlib4 "$HOME"/lean/mathlib4 "$HOME"/projects/mathlib4 /opt/mathlib4 \
         "$HOME"/WorkBuddy?AI/*/lean/mathlib4; do
    [ -z "$ML" ] || break
    [ -f "$c/lakefile.lean" ] && ML="$c"
done
if [ -z "$ML" ]; then
    warn "mathlib4 not found (looked at AR_MATHLIB, ~/mathlib4, ~/lean/mathlib4, ~/projects/mathlib4, /opt/mathlib4)"
    warn "the Lean channels will SKIP; set AR_MATHLIB=/path/to/mathlib4 if it is elsewhere"
else
    ok "mathlib4: $ML"
    if [ -f "$ML/lean-toolchain" ]; then
        ok "pinned toolchain: $(cat "$ML/lean-toolchain")"
    fi
    if [ -d "$ML/.lake/build/lib/lean" ]; then
        N="$(ls "$ML/.lake/build/lib/lean" 2>/dev/null | wc -l | tr -d ' ')"
        ok "build tree present ($N entries in .lake/build/lib/lean)"
    else
        warn ".lake/build/lib/lean is missing: run 'lake exe cache get' then 'lake build'"
    fi
fi

# ---------------------------------------------------------------- the engine itself
head_ "Engine self-consistency (docs vs code)"
if [ -z "$PY" ]; then
    bad "skipped: no interpreter"
else
    OUT="$(cd "$SKILL" && "$PY" scripts/check_docs.py 2>&1)"
    RC=$?
    if [ $RC -eq 0 ]; then ok "$OUT"; else bad "check_docs.py exit $RC"; printf '%s\n' "$OUT" | sed 's/^/           /'; fi
fi

head_ "Prompt contract routing and delegation"
if [ -n "$PY" ]; then
    OUT="$(cd "$SKILL" && "$PY" scripts/check_prompt_contract.py 2>&1)"
    RC=$?
    if [ $RC -eq 0 ]; then ok "$OUT"; else bad "check_prompt_contract.py exit $RC"; printf '%s\n' "$OUT"; fi
else
    bad "prompt contract skipped: no interpreter"
fi

head_ "The ledger and the one-copy arrangement"
if [ -z "$PY" ]; then
    bad "skipped: no interpreter"
else
    OUT="$(cd "$SKILL" && "$PY" scripts/ledger.py check 2>&1)"
    RC=$?
    if [ $RC -eq 0 ]; then ok "ledger: $OUT"; else bad "ledger.py check exit $RC"; printf '%s\n' "$OUT" | sed 's/^/           /'; fi
    OUT="$(cd "$SKILL" && "$PY" scripts/check_shared.py 2>&1)"
    RC=$?
    if [ $RC -eq 0 ]; then ok "$(printf '%s\n' "$OUT" | tail -1)"
    else
        bad "an agent's skills directory does not point at the canonical workspace"
        printf '%s\n' "$OUT" | sed 's/^/           /'
        printf '           remedy: sh %s/install/attach.sh\n' "$SKILL"
    fi
fi

head_ "Refusal-path test suites"
for t in test_anchor test_delegation_gate test_gate_guards test_lean_path; do
    [ -f "$SKILL/scripts/tests/$t.py" ] || { bad "$t.py is missing from the package"; continue; }
    if [ -z "$PY" ]; then bad "skipped: no interpreter"; continue; fi
    OUT="$("$PY" "$SKILL/scripts/tests/$t.py" 2>&1)"
    RC=$?
    LAST="$(printf '%s\n' "$OUT" | tail -1)"
    if [ $RC -eq 0 ]; then ok "$t: $LAST"; else bad "$t exit $RC: $LAST"; fi
done

head_ "Runtime and GPU helpers (hardware optional)"
if [ -z "$PY" ]; then
    bad "runtime/GPU helper tests skipped: no interpreter"
else
    for t in test_gpu_probe test_gpu_job test_task_guard; do
        if { [ "$t" = test_gpu_job ] || [ "$t" = test_task_guard ]; } && [ "$(uname -s)" != Linux ]; then
            warn "process-group/lease tests are Linux-only; use equivalent host controls on this host"
            continue
        fi
        if [ ! -f "$SKILL/scripts/tests/$t.py" ]; then
            bad "$t.py is missing from the package"
            continue
        fi
        OUT="$("$PY" "$SKILL/scripts/tests/$t.py" 2>&1)"
        RC=$?
        if [ $RC -eq 0 ]; then ok "$t: hardware-free admission/readiness checks passed"
        else bad "$t exit $RC"; printf '%s\n' "$OUT" | sed 's/^/           /'; fi
    done
    printf '  GPU hardware/backend availability is optional; inspect scripts/gpu_probe.py results.\n'
    printf '  These fixtures do not establish CUDA workload correctness or speedup.\n'
fi

head_ "End-to-end fixture (no Mathlib needed)"
if [ -z "$PY" ]; then
    bad "skipped: no interpreter"
else
    TMP="$(mktemp -d 2>/dev/null || echo /tmp/arl-check-$$)"
    RUN="$TMP/run"
    sh "$AR" init --run "$RUN" --question "installation acceptance fixture" >/dev/null 2>&1
    if [ ! -f "$RUN/run.json" ]; then
        bad "ar init did not create a run directory"
    else
        ok "ar init"
        OUT="$(sh "$AR" run --run "$RUN" --fixture exhausted 2>&1)"
        if printf '%s' "$OUT" | grep -q "terminal=EXHAUSTED"; then
            ok "ar run --fixture exhausted reaches EXHAUSTED"
        else
            bad "the exhausted fixture did not reach its terminal state"
            printf '%s\n' "$OUT" | tail -5 | sed 's/^/           /'
        fi
        if printf '%s' "$OUT" | grep -q "deliverable_checks=\['PASS', 'PASS'\]"; then
            ok "its deliverables state the terminal outcome"
        else
            bad "a deliverable check did not pass"
        fi
        OUT="$(sh "$AR" status --run "$RUN" 2>&1)"
        printf '%s' "$OUT" | grep -q "^anchor" && ok "ar status reports the anchor" \
                                            || bad "ar status does not report an anchor line"
    fi
    rm -rf "$TMP"
fi

# ---------------------------------------------------------------- verdict
printf '\n== Summary\n'
printf '  %d passed, %d failed, %d warnings\n' "$PASS" "$FAIL" "$WARN"
if [ "$FAIL" -eq 0 ]; then
    printf '\nINSTALL OK\n'
    [ "$WARN" -gt 0 ] && printf 'Read the warnings: a skipped channel is a class of claim this machine cannot verify.\n'
    exit 0
fi
printf '\nINSTALL FAILED -- fix the [FAIL] lines above and re-run. Do not report this as installed.\n'
exit 1
