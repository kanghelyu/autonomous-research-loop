#!/bin/sh
# Rolling invocation pool. PASS means command success, not theorem certification.
# See parallel_lean.py for resource reservations and retained logs.
set -eu
SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
exec "${AR_PYTHON:-python3}" "$SCRIPT_DIR/parallel_lean.py" "$@"
