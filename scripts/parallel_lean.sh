#!/bin/sh
# Bounded parallel `lake env lean`, for the milestone tier of workflow/parallelism.md.
#
# Why a wrapper: the budget is memory, not cores -- but the memory a worker costs is NOT its
# RSS. Measured on this host 2026-09-23 (real files, `import Mathlib`, oleans warm, host idle):
#
#   N=1  3.8 s wall (3.84 s/file)     N=4  5.3 s wall (1.33 s/file, 2.9x)
#   N=2  4.1 s wall (2.07 s/file)     N=6  5.7-6.1 s wall (0.94-1.02 s/file)
#                                     N=8  6.6-7.9 s wall (0.83-0.98 s/file, 4.3x)
#
#   No knee up to 8 on five clean measurements. An earlier reading of this header claimed 8
#   degraded to 2.38 s/file; that was taken while the zram experiment was churning the same host
#   and is not reproduced, so MAX=6 below is a conservative default rather than an optimum -- set
#   MAX=8 when nothing else is running.
#
#   The ~6.6 GB peak RSS is dominated by *shared* mmap of the Mathlib oleans: one compile moved
#   MemAvailable by under 0.1 GB, and the 4-, 6- and 8-way runs left it above 6 GB with the spill
#   absorbed by zram. The old 7 GB/worker model therefore returned N=1 on a 20-core host and left
#   it idle; the marginal worker costs well under 1 GB, and the limit is memory pressure, not RSS.
#
#   sh scripts/parallel_lean.sh file1.lean file2.lean ...
#   PER_WORKER_GB=1 HEADROOM_GB=3 MAX=8 sh scripts/parallel_lean.sh *.lean
#
# Prints one line per file (PASS/FAIL + seconds) and a summary; exit 0 only if every file passes.
set -eu

WS="${ARL_WORKSPACE:-$(cd "$(dirname "$0")/.." && pwd)}"
LAKE="${AR_LAKE:-$HOME/.elan/bin/lake}"
MATHLIB="${AR_MATHLIB:-$HOME/lean-mathlib4}"
PER_WORKER_GB="${PER_WORKER_GB:-1}"
HEADROOM_GB="${HEADROOM_GB:-3}"
MAX="${MAX:-6}"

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