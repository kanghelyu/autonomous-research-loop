#!/bin/sh
# product-census.sh — READ-ONLY. Nothing here writes, moves or deletes a byte.
#
# The standard's acceptance test is: every product rebuilt, and pages / LaTeX errors / undefined
# references re-printed. This prints exactly those numbers, per product, plus whether the source is
# newer than the rendered PDF (i.e. the product is stale), and the PDF's sha256.
#
# Usage:
#   sh product-census.sh [<campaign-root>]
#   RESIDUAL=<file-of-phrases> sh product-census.sh [<campaign-root>]   # grep the RENDERED text
#
# <campaign-root> defaults to $ARL_CAMPAIGN, then to the current directory.
# Exit status is always 0: this is an instrument, not a gate.

set -u

WS="${1:-${ARL_CAMPAIGN:-$PWD}}"
if [ ! -d "$WS/papers" ]; then
  echo "product-census: no $WS/papers — refusing to guess. Pass the campaign root as \$1." >&2
  exit 0
fi

have() { command -v "$1" >/dev/null 2>&1; }
sha() { if have sha256sum; then sha256sum "$1" | cut -c1-16; else shasum -a 256 "$1" | cut -c1-16; fi; }

echo "product-census  root=$WS"
echo "generated-by    sh $0"
echo

printf '%-42s %6s %7s %11s %10s %10s %s\n' \
  "PRODUCT" "PAGES" "ERRORS" "UNDEFINED" "PDF-hash16" "STALE?" "PDF"
printf '%s\n' "-------------------------------------------------------------------------------------------------------"

# The member set, printed explicitly. A count is a lossy summary of a set.
set -- "$WS"/papers/*/
found=0
for d in "$@"; do
  [ -d "$d" ] || continue
  found=1
  name=$(basename "$d")

  tex=$(ls -t "$d"*.tex 2>/dev/null | sed -n 1p)
  pdf=$(ls -t "$d"*.pdf 2>/dev/null | sed -n 1p)
  log=$(ls -t "$d"*.log 2>/dev/null | sed -n 1p)

  pages="n/a"; errors="n/a"; undef="n/a"; hash="-"; stale="-"

  if [ -n "$pdf" ]; then
    hash=$(sha "$pdf")
    if have pdfinfo; then
      pages=$(pdfinfo "$pdf" 2>/dev/null | sed -n 's/^Pages:[[:space:]]*//p')
      [ -n "$pages" ] || pages="n/a"
    fi
    if [ "$pages" = "n/a" ] && [ -n "$log" ]; then
      # "Output written on main.pdf (6 pages, ...)"
      pages=$(grep -o "([0-9][0-9]* pages" "$log" | tail -1 | grep -o "[0-9][0-9]*")
      [ -n "$pages" ] || pages="n/a"
    fi
  fi

  if [ -n "$log" ]; then
    errors=$(grep -c '^!' "$log" 2>/dev/null)
    undef=$(grep -ci 'undefined' "$log" 2>/dev/null)
  fi

  if [ -n "$tex" ] && [ -n "$pdf" ]; then
    if [ "$tex" -nt "$pdf" ]; then stale="YES"; else stale="no"; fi
  fi

  printf '%-42s %6s %7s %11s %10s %10s %s\n' \
    "$name" "$pages" "$errors" "$undef" "$hash" "$stale" \
    "$( [ -n "$pdf" ] && basename "$pdf" || echo - )"
done

[ "$found" = 1 ] || echo "(no product directories under $WS/papers/)"
echo
echo "STALE? = the .tex is newer than the .pdf, so the rendered numbers above are not the source's."
echo "n/a    = no PDF, or no .log, or no pdfinfo and no 'Output written on' line. Say so; do not guess."

# Optional: grep the RENDERED text. A phrase deleted from the .tex can survive a line break and stay
# visible to the reader while a source grep returns zero. That is why this exists.
if [ -n "${RESIDUAL:-}" ] && [ -f "$RESIDUAL" ] && have pdftotext; then
  echo
  echo "RENDERED-TEXT RESIDUAL CHECK  phrases=$RESIDUAL"
  tmp=$(mktemp) || exit 0
  for d in "$WS"/papers/*/; do
    [ -d "$d" ] || continue
    p=$(ls -t "$d"*.pdf 2>/dev/null | sed -n 1p)
    [ -n "$p" ] || continue
    pdftotext "$p" "$tmp" 2>/dev/null || continue
    while IFS= read -r phrase; do
      [ -n "$phrase" ] || continue
      # collapse whitespace so a line break cannot hide a hit
      n=$(tr '\n' ' ' < "$tmp" | tr -s ' ' | grep -c -i -F -- "$phrase")
      printf '  %-38s %-52s %s\n' "$(basename "$d")" "$phrase" "$n"
    done < "$RESIDUAL"
  done
  rm -f "$tmp" 2>/dev/null
elif [ -n "${RESIDUAL:-}" ]; then
  echo
  echo "RESIDUAL set but pdftotext is absent, or $RESIDUAL is not a file — check skipped, said so."
fi

exit 0
