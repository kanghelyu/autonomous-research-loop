#!/bin/sh
# The campaign tick -- one read-only supervisory pass over a live campaign.
#
#   sh scripts/tick.sh [CAMPAIGN_DIR] [--refresh-views] [--launch-if-idle [N]]
#
# Contract: $ARL_WORKSPACE/workflow/tick.md   Host prompt: install/TICK-PROMPT.md
#
# IT NEVER WRITES A RUN.  It writes exactly two files inside
# CAMPAIGN_DIR/assessments/: the report TICK-RECOMMEND.md and one appended line in
# TICK.log.  It never writes a run directory, the paper, the ledger registry, or a queue
# marker.  Two exceptions, both narrow and both named: `--launch-if-idle`, which moves a
# marker only after refusing to do so while any claimed run exists, and the deliverable
# export (`PDF_EXPORT_DIR` plus PDF_EXPORT_AUTHORIZED=yes), which publishes the rendered PDF to a shared folder by
# overwriting the same name and is described in full at section 5b.
#
# WHY THIS SCRIPT HAS THE CHECKS IT HAS -- every one of them is a defect the campaign that
# produced it actually emitted, and the value of a check is the false verdict it prevents:
#   * LANE-TOKEN STRIP.  A liveness check that stripped `^[A-Z0-9]*-` turned the marker
#     `L1-4-foo` into `4-foo` and reported a live run as stalled with no directory.  Strip
#     a lane token of the documented shape and nothing else (references/pitfalls.md 62).
#   * THE INVARIANT.  `rows == DONE + OFFSET` is the fastest global consistency check a
#     campaign has: a landed run whose row is missing shows up as a delta, and rows citing
#     run directories that do not exist, or two rows sharing an id, are silent everywhere
#     else.
#   * MARKER/TERMINAL CONSISTENCY.  A run that reached a terminal while its marker is
#     still CLAIMED is a stalled bookkeeping step, not a stalled run.
#   * THE BATTERY, NOT THE GATE.  `ar gate --gate G4 --ok true` closes a gate while the
#     battery line reads `failed > 0`, so gate state is not evidence.  This is the only
#     check here that touches proof integrity.
#   * HISTORICAL MEMORY INDICATOR. The 5.5-GB Lean check is advisory; all local jobs,
#     including symbolic Python, require current joint CPU/memory admission.  A
#     single global threshold idles work that is safe.
set -u

WS="${ARL_WORKSPACE:-$HOME/ARL}"
MODE=""; CAMP=""; N=1

# --- arguments: a campaign directory, then at most one mode flag ------------------------
for a in "$@"; do
  case "$a" in
    --refresh-views|--launch-if-idle) MODE="$a" ;;
    ''|*[!0-9]*) [ -n "$a" ] && CAMP="$a" ;;
    *) N="$a" ;;
  esac
done
CAMP="${CAMP:-${AR_CAMPAIGN:-$PWD}}"
[ -d "$CAMP" ] || { echo "tick: no campaign directory: $CAMP" >&2; exit 2; }

# --- configuration: CAMPAIGN/arl-tick.conf may set any of these -------------------------
RUN_PREFIX="ar-run-"
RUN_ROOT="${AR_RUNS:-}"
QUEUE_DIR=""
NOTE=""
OFFSET=""            # rows must equal DONE + OFFSET.  Unset = report, do not judge.
LEDGER_WS="$WS"      # the workspace whose runs/ + issues/ registries this campaign writes
LEDGER_CHECK="yes"   # "no" when the campaign keeps no ledger here -- then it is not checked
ACTIVE_MIN=12
STALL_MIN=25
PDF_EXPORT_DIR=""    # a shared folder the rendered deliverable is published to; "" = no export
PDF_SRC=""           # the rendered file to publish; default = the paper's own .pdf
CONF="$CAMP/arl-tick.conf"
# shellcheck disable=SC1090
[ -f "$CONF" ] && . "$CONF"
[ -z "$RUN_ROOT" ] && RUN_ROOT="$CAMP/runs"
[ -z "$QUEUE_DIR" ] && QUEUE_DIR="$CAMP/tooling/queue"
if [ -z "$NOTE" ]; then
  for f in "$CAMP"/note/*.tex "$CAMP"/*.tex; do
    [ -f "$f" ] && { NOTE="$f"; break; }
  done
fi
NOTE_LOG="${NOTE_LOG:-${NOTE%.tex}.log}"
PDF_SRC="${PDF_SRC:-${NOTE%.tex}.pdf}"
# The ledger is checked in the workspace that actually holds the registries, which is not
# always the workspace this script came from: a campaign may keep its runs elsewhere. If the
# campaign keeps none, it says `LEDGER_CHECK="no"` and the tick reports that honestly rather
# than reading an unrelated ledger and calling the result a finding.
AL="$LEDGER_WS/scripts/ledger.py"

OUT="$CAMP/assessments"
mkdir -p "$OUT" 2>/dev/null || { echo "tick: cannot create $OUT" >&2; exit 2; }
LOG="$OUT/TICK.log"
REC="$OUT/TICK-RECOMMEND.md"
ts=$(date '+%F %T')

# The lane token, and only the lane token.  `L1`, `L3-2`, `ORCH` are lanes; `L1-4-foo`
# strips to `4-foo` under a greedy pattern and that is the false positive of pitfall 62.
strip_lane() { printf '%s' "$1" | sed -E 's/^(L[0-9]+(-[0-9]+)?|ORCH)-//'; }
run_dir() { printf '%s/%s%s' "$RUN_ROOT" "$RUN_PREFIX" "$1"; }
terminal_of() {   # $1 = run dir; prints the terminal state, or nothing
  [ -f "$1/run.json" ] || return 0
  timeout 10 python3 -c \
    "import json,sys;print(json.load(open(sys.argv[1])).get('terminal') or '')" \
    "$1/run.json" 2>/dev/null
}

# --- 1. in flight: claimed markers, liveness read off the disk only ---------------------
claimed=0; active=0
stalled12=""; stalled25=""; nodir=""; notmoved=""
for f in "$QUEUE_DIR"/CLAIMED/*; do
  [ -e "$f" ] || continue
  s=$(strip_lane "$(basename "$f")")
  claimed=$((claimed+1))
  R=$(run_dir "$s")
  if [ ! -d "$R" ]; then nodir="$nodir $s"; continue; fi
  if [ -n "$(find "$R" -type f -newermt "-${ACTIVE_MIN} minutes" 2>/dev/null | head -1)" ]; then
    active=$((active+1))
  else
    stalled12="$stalled12 $s"
    [ -z "$(find "$R" -type f -newermt "-${STALL_MIN} minutes" 2>/dev/null | head -1)" ] && \
      stalled25="$stalled25 $s"
  fi
  t=$(terminal_of "$R")
  [ -n "$t" ] && notmoved="$notmoved $s($t)"
done

openq=$(ls "$QUEUE_DIR/OPEN" 2>/dev/null | wc -l | tr -d ' ')
done_=$(ls "$QUEUE_DIR/DONE" 2>/dev/null | wc -l | tr -d ' ')

# --- 2. DONE markers whose run directory carries no terminal ----------------------------
doneterm=""
for f in "$QUEUE_DIR"/DONE/*; do
  [ -e "$f" ] || continue
  s=$(basename "$f")
  R=$(run_dir "$s")
  [ -d "$R" ] || continue
  [ -z "$(terminal_of "$R")" ] && doneterm="$doneterm $s"
done

# --- 3. the paper: the invariant, duplicate ids, citations that resolve to nothing -------
rows="?"; delta="?"; dupids=""; lastid=""; missing=""; pages=""; errs=""; undef=""
if [ -n "$NOTE" ] && [ -f "$NOTE" ]; then
  rows=$(grep -c '^([A-Z][A-Z]) &' "$NOTE" 2>/dev/null)
  lastid=$(grep -o '^([A-Z][A-Z]) &' "$NOTE" 2>/dev/null | tail -1 | tr -d '() &')
  dupids=$(grep -o '^([A-Z][A-Z]) &' "$NOTE" 2>/dev/null | sort | uniq -d | tr -d ' &' | tr '\n' ' ')
  # a row id is unique by construction; a repeat means two rows for one run
  if [ -n "$OFFSET" ] && [ "$rows" != "?" ]; then
    delta=$((rows - done_ - OFFSET))
  else
    delta="rows${rows}/done${done_}"      # no offset declared: report, do not judge
  fi
  # Every run directory the paper cites must exist.  A citation that resolves to nothing is
  # the class the pointer audit found, and it is invisible to a reader of the PDF.
  missing=$( { printf ' '; tr '\n' ' ' <"$NOTE" | grep -oE "${RUN_PREFIX}[A-Za-z0-9_-]+" | sort -u | \
              while read -r c; do [ -d "$RUN_ROOT/$c" ] || printf '%s ' "$c"; done; } )
  if [ -f "$NOTE_LOG" ]; then
    pages=$(grep -o '([0-9]* pages' "$NOTE_LOG" | tail -1 | tr -d '(')
    errs=$(grep -c '^!' "$NOTE_LOG")
    undef=$(grep -ci 'Citation.*undefined\|Reference.*undefined' "$NOTE_LOG")
  fi
fi

# --- 4. the battery, not the gate: the one check that touches proof integrity ----------
battery=""
for f in "$QUEUE_DIR"/CLAIMED/*; do
  [ -e "$f" ] || continue
  s=$(strip_lane "$(basename "$f")")
  R=$(run_dir "$s")
  [ -d "$R" ] || continue
  b=$(grep -ohE 'verified=[0-9]+ failed=[0-9]+ open=[0-9]+' \
        "$R/REPORT-to-orchestrator.md" "$R/review/REVIEW.md" 2>/dev/null | tail -1)
  case "$b" in
    *"failed="[1-9]*) battery="$battery ${s}[$b]" ;;
  esac
done

# --- 5. ledger, resources, processes ----------------------------------------------------
chk="not checked"; staleviews=0
if [ "$LEDGER_CHECK" != "no" ] && [ -f "$AL" ]; then
  cout=$(ARL_WORKSPACE="$LEDGER_WS" timeout 40 python3 "$AL" check 2>&1)
  chk=$(printf '%s\n' "$cout" | head -1 | cut -c1-24)
  staleviews=$(printf '%s\n' "$cout" | grep -c 'is stale')
fi
memav=$(awk '/MemAvailable/{print int($2/1024)}' /proc/meminfo 2>/dev/null); [ -z "$memav" ] && memav=0
lean=$(pgrep -cf 'lake env lean|parallel_lean|lake build' 2>/dev/null); [ -z "$lean" ] && lean=0
if [ "$memav" -ge 5500 ]; then lean_ok="yes (>= 5.5 GB)"; else lean_ok="no (${memav} MB)"; fi

# --- 5b. the deliverable export: publish the rendered PDF, by CONTENT and never by clock ---
#
# The one write that leaves the campaign, and it is confined on purpose: exactly one file,
# the source's own name, overwritten in place -- never a version suffix, never a second copy,
# never a delete, and never read back into the campaign.  The workspace copy stays the source
# of truth; if the shared copy exists and the source does not, that is reported and NOT copied
# back.
#
# The comparison is by CONTENT (`cmp`), not by timestamp.  A shared folder is a place files
# arrive by hand and by syncing tools, so its clock is not this machine's clock -- this very
# session found a scheduled definition whose published date had never been set and a
# supervision log running hours ahead of `date` -- and an mtime comparison is a coin toss
# there.  A byte-identical copy needs no rewrite, and a differing one needs one.
export_state="not configured"; export_sha=""
if [ -n "$PDF_EXPORT_DIR" ] && [ "${PDF_EXPORT_AUTHORIZED:-no}" != yes ]; then
  export_state="not authorized (configured destination is insufficient)"
elif [ -n "$PDF_EXPORT_DIR" ]; then
  if [ ! -f "$PDF_SRC" ]; then
    export_state="source missing (${PDF_SRC})"
  elif [ ! -d "$PDF_EXPORT_DIR" ]; then
    export_state="export dir missing (${PDF_EXPORT_DIR})"
  else
    dest="$PDF_EXPORT_DIR/$(basename "$PDF_SRC")"
    export_sha=$(sha256sum "$PDF_SRC" 2>/dev/null | cut -c1-8)
    if [ -L "$dest" ]; then
      export_state="FAILED refused symlink destination (${dest})"
    elif [ ! -f "$dest" ]; then
      if cp -f "$PDF_SRC" "$dest" 2>/dev/null
      then export_state="published (first copy, ${export_sha})"
      else export_state="FAILED to write ${dest}"
      fi
    elif cmp -s "$PDF_SRC" "$dest"; then
      export_state="current (${export_sha})"
    else
      if cp -f "$PDF_SRC" "$dest" 2>/dev/null
      then export_state="updated (${export_sha})"
      else export_state="FAILED to write ${dest}"
      fi
    fi
  fi
fi

printf '%s | mode=%s chk=%s claimed=%s active%s=%s open=%s done=%s rows=%s delta=%s memav=%sMB lean=%s | quiet%s:%s | export=%s\n' \
  "$ts" "${MODE:-read}" "$chk" "$claimed" "${ACTIVE_MIN}m" "$active" "$openq" "$done_" \
  "$rows" "$delta" "$memav" "$lean" "$STALL_MIN" "${stalled25:-none}" "$export_state" >>"$LOG"

# --- 6. the report: advisory legacy diagnostics; current scope/ownership govern ------------------------------
{
  printf '# TICK recommendation -- %s\n\n' "$ts"
  printf '| item | value |\n|---|---|\n'
  printf '| claimed markers | %s |\n' "$claimed"
  printf '| of those, written to in the last %s min | %s |\n' "$ACTIVE_MIN" "$active"
  printf '| not written in the last %s min (watch) |%s |\n' "$ACTIVE_MIN" "${stalled12:- none }"
  printf '| not written in the last %s min (stale marker; liveness unverified) |%s |\n' "$STALL_MIN" "${stalled25:- none }"
  printf '| queue OPEN / DONE | %s / %s |\n' "$openq" "$done_"
  printf '| paper rows / DONE | %s / %s (offset: %s, delta %s) |\n' "$rows" "$done_" "${OFFSET:-none}" "$delta"
  printf '| paper compile (pages / ! / undefined) | %s / %s / %s |\n' "${pages:-?}" "${errs:-?}" "${undef:-?}"
  printf '| deliverable export (the shared copy) | %s |\n' "$export_state"
  printf '| Lean-wide-pass headroom | %s (lean procs %s) |\n' "$lean_ok" "$lean"
  printf '| ledger check | %s (%s) |\n\n' "$chk" "$LEDGER_WS"
  printf '## ADVISORY ACTION LIST (legacy queue diagnostics; current ownership and authorization govern)\n\n'
  act=0
  case "${delta:-}" in
    ''|'?'|rows*|0) ;;
    *) act=1
       printf -- '- **Rows owed: %s** -- landed run(s) await a paper row (last id `(%s)`). Cascade.\n' "$delta" "$lastid" ;;
  esac
  [ -n "$notmoved" ] && { act=1; printf -- '- **Marker(s) not moved** (the run already has a terminal):%s -- move to `DONE/`, then cascade.\n' "$notmoved"; }
  [ -n "$doneterm" ] && { act=1; printf -- '- **`DONE` marker(s) whose run has no terminal**:%s -- verify the `PARTIAL` is disclosed somewhere the reader will see it.\n' "$doneterm"; }
  [ -n "$stalled25" ] && { act=1; printf -- '- **Stale marker(s) >= %s min**:%s -- inspect owned PID/start identities, artifact and CPU movement twice before takeover; age alone is not proof of inactivity.\n' "$STALL_MIN" "$stalled25"; }
  [ -n "$nodir" ] && { act=1; printf -- '- **Claimed marker(s) with no run directory**:%s -- either launch, or return to `OPEN/`.\n' "$nodir"; }
  [ -n "$battery" ] && { act=1; printf -- '- **BATTERY FAILED -- proof integrity**:%s -- the battery line reads `failed > 0`. **Gate state is not evidence; read the battery line.**\n' "$battery"; }
  [ -n "$dupids" ] && { act=1; printf -- '- **Duplicate paper row ids**: %s -- a row id must be unique; renumber the later one and leave a pointer.\n' "$dupids"; }
  [ -n "$missing" ] && { act=1; printf -- '- **Cited run(s) not on disk**:%s -- fix the citation or restore the directory.\n' "$missing"; }
  [ "${staleviews:-0}" -gt 0 ] && { act=1; printf -- '- **Stale generated view(s): %s** -- cure with `python3 $ARL_WORKSPACE/scripts/ledger.py index --write` (generated files only).\n' "$staleviews"; }
  if [ "$claimed" -gt 0 ] && [ "$active" -eq 0 ]; then
    act=1
    printf -- '- **Liveness unverified** (%s claimed, 0 written in %s min). Inspect actual owner-bound activity and preserve live writers; do not automatically re-spawn.\n' "$claimed" "$ACTIVE_MIN"
  fi
  if [ "$openq" -le 4 ] && [ "$claimed" -gt 0 ]; then
    act=1
    printf -- '- **Inventory thin: OPEN %s** -- the frozen-question count is a campaign'"'"'s historical queue indicator. Select meaningful ready successors from the scientific DAG; no arbitrary frozen-question quota applies.\n' "$openq"
  fi
  case "$export_state" in
    FAILED*|*missing*)
      act=1
      printf -- '- **Deliverable export: %s** -- the shared copy is the only thing an outside reader ever sees, so a copy that is missing, stale or unwritable is a finding even when every counter above is clean.\n' "$export_state" ;;
  esac
  [ "$act" -eq 0 ] && printf -- '- none in these legacy diagnostics. Model-agent activity and scientific acceptance remain unverified.\n'
  printf '\nRESOURCE SCOPE: every local job, including symbolic Python, shares CPU/native-thread and incremental-memory admission. Historical 5.5-GB Lean indicator is advisory; current joint policy is workflow/parallelism.md.\n'
} >"$REC"

# --- optional: generated views only -----------------------------------------------------
if [ "$MODE" = "--refresh-views" ]; then
  timeout 60 python3 "$AL" index --write >/dev/null 2>&1 && echo "tick: refreshed generated ledger views"
fi

# --- optional: launch, and only while the campaign is genuinely idle --------------------
if [ "$MODE" = "--launch-if-idle" ]; then
  if [ "$claimed" -gt 0 ]; then
    echo "tick: legacy serial launcher refuses -- $claimed claimed marker(s) exist; use dependency-aware host dispatch for disjoint ready work"
    exit 0
  fi
  n=0
  for m in "$QUEUE_DIR"/OPEN/*; do
    [ -e "$m" ] || continue
    [ "$n" -ge "$N" ] && break
    s=$(basename "$m")
    mv "$m" "$QUEUE_DIR/CLAIMED/ORCH-$s" 2>/dev/null || continue
    echo "tick: launching $s"
    if [ -x "$CAMP/tooling/launch-run.sh" ]; then
      sh "$CAMP/tooling/launch-run.sh" "$s" >/dev/null 2>&1 || \
        echo "tick: launch of $s failed (the marker stays in CLAIMED -- do not lose the claim)"
    else
      echo "tick: no tooling/launch-run.sh in this campaign; marker moved, not launched"
    fi
    n=$((n+1))
  done
  echo "tick: launched $n run(s)"
fi
exit 0
