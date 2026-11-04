---
name: arl-window-watchdog
description: Decide whether a self-driving WorkBuddy/IDE window (a session driving an autonomous-research-loop campaign) is genuinely still working, and take over when it is not. Carries the measured false signals (status token vs stop note, probe matching itself, live MCP children), the per-session freshness signals, the two-reading rule, the kill discipline and the full-scale takeover rule. Use when writing or firing a recurring watchdog automation for such a window.
agent_created: true
version: 1.1.0
---

# arl-window-watchdog — is the window alive, and if not, take everything over

A "window" is one WorkBuddy/IDE session driving a campaign. One watchdog automation per window. The
automation's whole job:

    window genuinely working  ->  reply exactly `okay`, write nothing, make no further tool call
    window genuinely stopped  ->  kill its stack, then take its work over at FULL scale

The hard part is the verdict, not the takeover. Three measured traps below all produce the same wrong
answer — "still running" — so the takeover never fires and a dead session spins forever.

## 0. What is forbidden

Never judge from the campaign beacon's status TOKEN alone. Never judge from one reading. Never kill on
a single measurement. Never kill a session whose sub-experts are merely slow. When the verdict is
"alive", the reply is the single word `okay` — no summary, no writes, no extra tool call.

## 1. Identify the window

    W    the window's workspace, e.g. <workspace>/WorkBuddy/<session-dir>
    SID  its session id; find it by grepping /tmp/workbuddy-prompt-vars/*.json for W
    PV   /tmp/workbuddy-prompt-vars/$SID.prompt-vars.json

The session's host process is a `codebuddy --serve | --prewarm | --resume` whose **cwd == W**. MCP
children (`lean-lsp-mcp`, `sheetagent`, `weixinpay`, `mcp-server.mjs`) hang off it and inherit cwd == W.

## 2. The probe

    W=<watched workspace>
    C=<campaign workspace>
    SID  do NOT hardcode it: derive it, because a resumed session gets a new one.
    SIDS=$(grep -l -- "$W" /tmp/workbuddy-prompt-vars/*.json 2>/dev/null | sed 's#.*/##; s#\.prompt-vars\.json$##')
    PV=/tmp/workbuddy-prompt-vars/$SID.prompt-vars.json     # one per SID in $SIDS
    GUARD='zzq-wd-probe-7f3a'    # see §3 trap 2 — the probe carries its own exclusion marker
    MY="${CODEBUDDY_SESSION_ID:-}"
    SELF=""; q=$$; while [ "$q" != 0 ] && [ "$q" != 1 ]; do SELF="$SELF $q"; q=$(sed 's/^.*) //' "/proc/$q/stat" 2>/dev/null | awk '{print $2}'); done
    mine(){ case " $SELF " in *" $1 "*) return 0;; esac; return 1; }
    ishost(){ case "$1" in *'codebuddy --serve'*|*'codebuddy --prewarm'*|*'codebuddy --resume'*) return 0;; esac; return 1; }
    HOSTS=""
    for p in $(ls /proc | grep -E '^[0-9]+$'); do mine $p && continue
      cmd=$(tr '\0' ' ' < /proc/$p/cmdline 2>/dev/null) || continue
      case "$cmd" in *"$GUARD"*) continue;; esac
      ishost "$cmd" || continue
      [ -n "$MY" ] && case "$cmd" in *"$MY"*) continue;; esac
      [ "$(readlink /proc/$p/cwd 2>/dev/null)" = "$W" ] || continue
      HOSTS="$HOSTS $p"; echo "  HOST pid=$p et=$(ps -o etimes= -p $p|tr -d ' ')s cpu=$(ps -o cputimes= -p $p|tr -d ' ')s rss=$(ps -o rss= -p $p|tr -d ' ')KB"
    done; [ -z "$HOSTS" ] && echo "  HOST: none"
    for h in $HOSTS; do ps -eo pid,ppid,etimes,pcpu,args --no-headers | awk -v root="$h" '
     {pid[NR]=$1; pp[NR]=$2; line[NR]=$0} END{ want[root]=1; c=1; while(c){c=0; for(i=1;i<=NR;i++) if(!(pid[i] in want) && (pp[i] in want)){want[pid[i]]=1;c=1}} for(i=1;i<=NR;i++) if(pid[i] in want && pid[i]!=root) print line[i] }' \
     | while read -r pid ppid et cpu rest; do case "$rest" in *zzq-wd-probe-7f3a*|*'lean-lsp-mcp'*|*sheetagent*|*'mcp-server.mjs'*|*'mcp/start.mjs'*|*'uv tool uvx'*|*weixinpay*) continue;; esac; echo "    TOOL pid=$pid et=${et}s cpu=${cpu}% | $(echo "$rest" | cut -c1-110)"; done; done
    for s in $SIDS; do f=/tmp/workbuddy-prompt-vars/$s.prompt-vars.json; [ -f "$f" ] && stat -c "  $s prompt-vars mtime %y" "$f" || echo "  $s prompt-vars absent"; done
    find "$W/.workbuddy" -type f -printf '  mem %TY-%Tm-%Td %TH:%TM:%TS %p\n' 2>/dev/null | sort -r | head -3
    cd "$C"
    python3 tooling/night15h.py status; cat tooling/.beacon.json; echo
    echo "  writes: 10min=$(find "$C" -type f -not -path '*/.git/*' -not -name '.beacon.json' -newermt '-10 minutes' | wc -l) 3min=$(find "$C" -type f -not -path '*/.git/*' -not -name '.beacon.json' -newermt '-3 minutes' | wc -l)"
    find "$C" -type f -not -path '*/.git/*' -newermt '-3 minutes' -printf '  %TH:%TM %p\n' | sort | head -10
    for d in "$C"/records/*/; do s="$d/STATE"; [ -f "$s" ] && printf '  %s | %s\n' "$(basename "$d")" "$(tr '\n' ' ' < "$s" | cut -c1-120)"; done
    for k in OPEN CLAIMED DONE; do printf '%s=%s ' "$k" "$(ls "$C"/tooling/queue/$k 2>/dev/null | wc -l)"; done; echo

Never print a bare `%TH:%TM` on an unfiltered file list — sorting times without dates picks the largest
time-of-day across all days, which is a wrong number. Filter with `-newermt` first, or print the full date.

## 3. The three measured false signals

1. **The beacon's status token ignores the handoff note.** Measured 2026-09-26 21:32: `status` printed
   `age ALIVE, writer lead` while the same beacon's note read `... yielding -- YIELD` — the writer had
   already stopped. Read `tooling/.beacon.json` itself; `YIELD` means the previous writer has stopped.
2. **`pgrep -f '<pattern>'` matches the probe's own shell** (measured: the probe itself reported as a
   lean process, cwd == the workspace, so the check said "still running" forever). Filter by the `SELF`
   ancestor chain, by `$CODEBUDDY_SESSION_ID`, and require an age floor.
   **Re-measured 2026-09-27, in this exact probe** (a dry run for a watchdog, with the `mine`
   filter deliberately disabled): the probe runs as `/bin/bash -c '<the whole script text>'`, and that
   cmdline *contains* the literal `codebuddy --serve` — so `ishost` fires on the probe itself, and its
   cwd is the watched workspace. It then appears as a `HOST` line and the verdict is "alive" forever.
   The `SELF` chain is the only thing preventing this, so it is load-bearing, not decoration. Keep a
   **second, tree-independent gate** as belt and braces: put a unique marker in the script
   (`GUARD='zzq-wd-probe-7f3a'`), whose own text then sits in the probe's cmdline, and `continue` on any
   cmdline containing it — in both the host loop and the tool-child loop. Never "simplify" these away.
3. **A live host is NOT work.** Every session's MCP children (`lean-lsp-mcp`, `sheetagent`,
   `weixinpay`) live as long as the session and idle forever; and a session that IS working has **no
   executing tool subprocess most of the time**, because the model is thinking between calls (measured:
   a compute job ran at 99.8% CPU and exited inside two minutes, leaving a working session with an
   empty tool list). So the tool list is a POSITIVE signal only; its emptiness proves nothing.

## 4. Verdict

Positive (any one is enough -> the window is alive):

- a `TOOL` line under its host (something is executing);
- `PV` refreshed within ~15 min (its turn is being served);
- its own `.workbuddy/memory` touched recently;
- campaign-side writes in the last ~3 min, or a unit `STATE` advancing.

Not alive -> **re-run the probe after 90 seconds**; both readings must agree before killing. A single
quiet reading is not a verdict; a slow sub-expert is normal, not a death.

Fallback clause — a window that is provably a ghost while a neighbour is still writing: `PV` untouched
for **>= 45 min** AND its own workspace memory untouched for >= 45 min AND no tool subprocess under it
-> dead even though the campaign workspace is being written by someone else.

## 5. Kill, then take over

- Targets: the dead window's host pid **and its whole descendant tree** (tool shells, python/lean, and
  its MCP children — that last group is what actually frees memory). SIGTERM; SIGKILL only for what
  survives 60 s.
- Never: the `SELF` chain, anything carrying `$CODEBUDDY_SESSION_ID`, another window's host, the
  gnome / WorkBuddy daemon processes.
- Print every killed pid + cmdline + the RSS it released. If a host cannot be killed, or the daemon
  respawns it, write that down and say the next firing will re-judge. Do not claim a kill you did not make.
- Reclaim the window's lock (`python3 tooling/night15h.py beat --writer <id> --step TAKE-OVER --note "..."`)
  if it is free or stale. If another LIVE window holds it, do not take its commit right — work on
  disjoint surfaces (`records/<new slug>/`, `lean/<new dir>/`) and say so.
- Take over **at full scale**: load `autonomous-research-loop`, read `$ARL_WORKSPACE/WORKFLOW.md` for
  the engine mechanics, read the workspace's own plan documents with commands (never recall them), and
  work **every** in-flight item in order from where that window stopped — the un-terminated
  `records/*/STATE` units, the DISPATCHed units, the `tooling/queue/CLAIMED/` set, the mandate's
  unlanded rows. Work the whole hour, not one item; re-beat every <=20 min; write `YIELD` into the note
  on stopping.
- Evidence discipline on the takeover: every count printed by a command at write time; a classification
  prints its member SET; Lean counters from Lean's own diagnostics plus a per-declaration
  `#print axioms`; grep the RENDERED artefact. Deletions to the trash (`gio trash`), never `rm`. Never
  edit a frozen tree or a closed run. Never ask the author anything.

## 6. Standing facts to re-measure on the host

    campaign      ${ARL_CAMPAIGN:-$ARL_WORKSPACE}, the root that holds records/, tooling/ and papers/
    beacon        tooling/.beacon.json  (ts / writer / step / note)
    beacon tool   python3 tooling/night15h.py {status,predicate,next,beat}
    stale after   the helper's own STALE_MIN; ticks re-beat at least every 20 minutes
    writer names  read them from the beacon; never assume a fixed roster
    windows       discover each session's workspace and SID from the prompt-vars grep (§1);
                  never hardcode a session id or a window directory
    products      read the campaign plan's product table; one script plus one `.out.txt` per
                  decided number, in the evidence directory the plan names
    plan/handoff  the campaign's current plan and its `# HANDOFF` section, read at the path its
                  owner names; do not cache a dated snapshot here
    Lean          run the project's own toolchain, e.g. `cd "$AR_MATHLIB" && lake env lean
                  -DmaxErrors=100000 <abs>.lean`; a bare `lean <file>` checks nothing. Ordered
                  fields are mixin-style `[Field K] [LinearOrder K] [IsStrictOrderedRing K]`
    markers       a `RESULT-READY` marker can carry its own superseded line; read it top-down,
                  line 1 is current
    deleted work  a citation that does not resolve may point at material in the platform trash;
                  inspect the trash before concluding the file is gone
    superproject  a persistent ` M lean` is not necessarily a gitlink drift: compare
                  `git ls-files -s lean` against `git -C lean rev-parse HEAD` before changing it

A helper's `WINDOW_END` constant (if present) is informational; the automation's own schedule is the
schedule. Re-measure paths, session ids, writer names and product rows rather than trusting a cached
block.
