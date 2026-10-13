#!/bin/sh
# Build the release bundle from this repository.
#
# The bundle is what gets carried to another machine: the skill tree plus install/. It is a
# BUILD ARTIFACT. Edit the repository and regenerate; do not edit the bundle in place, because
# then it is a second hand-maintained copy of the same files, and the two drift silently --
# which is the failure that made five releases invisible to the runs that needed them
# (references/pitfalls.md 51).
#
#   sh scripts/make-bundle.sh            # writes ~/Desktop/arl-handoff/
#   sh scripts/make-bundle.sh --zip      # and ~/Desktop/arl-handoff.zip, with a manifest
#   ARL_BUNDLE_OUT=/fresh/path sh scripts/make-bundle.sh
# Existing output/archive and engine overlap are refused; no history is erased.
set -eu

REPO="$(cd "$(dirname "$0")/.." && pwd)"
OUT="${ARL_BUNDLE_OUT:-${OUT:-$HOME/Desktop/arl-handoff}}"
ZIP=no
[ "${1:-}" = "--zip" ] && ZIP=yes

[ -f "$REPO/SKILL.md" ] || { echo "make-bundle: $REPO is not the skill tree" >&2; exit 2; }
[ -d "$REPO/install" ]  || { echo "make-bundle: no install/ directory" >&2; exit 2; }

# Preserve existing artifacts and reject source/output overlap before copying.
OUT="$(python3 - "$REPO" "$OUT" <<'PATH_CHECK'
from pathlib import Path
import sys
source = Path(sys.argv[1]).expanduser().resolve()
requested = Path(sys.argv[2]).expanduser()
archive = Path(str(requested) + '.zip')
if requested.exists() or requested.is_symlink() or archive.exists() or archive.is_symlink():
    raise SystemExit('make-bundle: existing output/archive preserved; choose a fresh ARL_BUNDLE_OUT')
target = requested.resolve()
if source == target or source in target.parents or target in source.parents:
    raise SystemExit('make-bundle: output must be outside and not contain the engine tree')
print(target)
PATH_CHECK
)"
if [ -e "$OUT" ] || [ -L "$OUT" ] || [ -e "$OUT.zip" ] || [ -L "$OUT.zip" ]; then
    echo "make-bundle: existing output/archive preserved; choose a fresh ARL_BUNDLE_OUT" >&2
    exit 2
fi
mkdir -p "$OUT/autonomous-research-loop"

# The skill, minus everything that is machine state or disposable. The ledger is excluded
# on purpose: runs/, issues/ and retro/ are this repository's operational history, and a
# bundle that carried them would plant a second copy of the ledger on another machine --
# the same "two copies drift silently" failure as a copied skill tree, one level down.
rsync -a \
      --exclude '.git/' --exclude '__pycache__/' --exclude '*.pyc' --exclude '.DS_Store' \
      --exclude 'LOCAL.md' --exclude '.arl-fork-backup-*/' \
      --exclude 'runs/' --exclude 'issues/' --exclude 'retro/' \
      "$REPO/" "$OUT/autonomous-research-loop/"

# The installer, flat beside the skill tree so the bundle looks like what START-HERE describes.
mkdir -p "$OUT"
for f in START-HERE.md install-check.sh mcp-lean-lsp.json PROMPT.txt attach.sh \
         WEEKLY-PROMPT.md TICK-PROMPT.md WINDOW-PROMPT.md; do
    cp "$REPO/install/$f" "$OUT/$f"
done
chmod +x "$OUT/install-check.sh" "$OUT/attach.sh"

# The proposals file is a property of the project that produced it, not of the engine, so it is
# not copied from the repository. Carry it by hand from the project workspace if a machine needs
# to see what is pending; see WORKFLOW.md "What a run may edit, and what is frozen".

if [ "$ZIP" = "yes" ]; then
    python3 - "$OUT" <<'PY'
import hashlib, pathlib, sys
D = pathlib.Path(sys.argv[1])
rows = [f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.relative_to(D)}"
        for f in sorted(D.rglob("*")) if f.is_file() and f.name != "MANIFEST.txt"]
(D / "MANIFEST.txt").write_text("\n".join(rows) + "\n", encoding="utf-8")
print(f"  manifest: {len(rows)} files")
PY
    ( cd "$(dirname "$OUT")" && zip -qr "$OUT.zip" "$(basename "$OUT")" \
        -x '*.DS_Store' -x '*__pycache__*' )
    echo "  zip: $OUT.zip"
fi

echo "bundle: $OUT"
echo "version: $(sed -n 's/^[[:space:]]*version: //p' "$REPO/SKILL.md" | head -1)"
echo
echo "accept it before you ship it:"
echo "    sh $OUT/install-check.sh"
