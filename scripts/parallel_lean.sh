#!/bin/sh
# Bounded parallel `lake env lean`, for the milestone tier of workflow/parallelism.md.
#
# Why a wrapper: the budget is memory, not cores. One Mathlib-loaded `lean` peaks at ~6.6 GB
# (measured), so a 20-core/14 GiB machine takes ONE such process comfortably and two when it is
# otherwise idle; four is a swap-thrash (measured: 17 s wall for 4 x 5.7 s of serial work, at
# 2m11 s of CPU). A wrapper that computes N from measured free memory is therefore the only
# honest way to use `xargs -P` on Lean files.
#
#   sh scripts/parallel_lean.sh file1.lean file2.lean ...
#   PER_WORKER_GB=7 HEADROOM_GB=2 MAX=4 sh scripts/parallel_lean.sh *.lean
#
# Prints one line per file (PASS/FAIL + seconds) and a summary; exit 0 only if every file passes.
set -eu

WS="${ARL_WORKSPACE:-$(cd "$(dirname "$0")/.." && pwd)}"
LAKE="${AR_LAKE:-$HOME/.elan/bin/lake}"
MATHLIB="${AR_MATHLIB:-$HOME/lean-mathlib4}"
PER_WORKER_GB="${PER_WORKER_GB:-7}"
HEADROOM_GB="${HEADROOM_GB:-2}"
MAX="${MAX:-8}"

if [ "$#" -eq 0 ]; then
  echo "usage: $0 FILE.lean [FILE.lean ...]" >&2
  exit 2
fi

avail_gb=$(awk '/^MemAvailable/ {printf "%d", $2/1048576}' /proc/meminfo)
n=$(( (avail_gb - HEADROOM_GB) / PER_WORKER_GB ))
[ "$n" -lt 1 ] && n=1
[ "$n" -gt "$MAX" ] && n="$MAX"
[ "$n" -gt "$#" ] && n="$#"

echo "[parallel_lean] files=$# workers=$n (MemAvailable=${avail_gb}GB, ${PER_WORKER_GB}GB/worker, ${HEADROOM_GB}GB headroom)"
echo "[parallel_lean] lake=$LAKE mathlib=$MATHLIB"

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT

i=0
for f in "$@"; do
  i=$((i + 1))
  (
    start=$(date +%s.%N)
    if (cd "$MATHLIB" && "$LAKE" env lean "$f" > "$work/$i.log" 2>&1); then
      verdict=PASS
    else
      verdict=FAIL
    fi
    end=$(date +%s.%N)
    printf '%s\t%s\t%.1f\t%s\n' "$verdict" "$(date +%s.%N)" "$(echo "$end - $start" | bc)" "$f" > "$work/$i.res"
  ) &
  # a bounded worker pool: wait for the oldest job when N are running
  if [ "$((i % n))" -eq 0 ]; then wait; fi
done
wait

fails=0
for r in "$work"/*.res; do
  [ -e "$r" ] || continue
  verdict=$(cut -f1 "$r"); secs=$(cut -f3 "$r"); file=$(cut -f4 "$r")
  printf '%-5s %6ss  %s\n' "$verdict" "$secs" "$file"
  if [ "$verdict" = FAIL ]; then
    fails=$((fails + 1))
    log=$(echo "$r" | sed 's/\.res$/.log/')
    echo "--- first errors from $file"
    grep -m 5 -E '^.*error' "$log" || tail -5 "$log"
  fi
done

echo "[parallel_lean] $((i - fails))/$i passed"
[ "$fails" -eq 0 ]