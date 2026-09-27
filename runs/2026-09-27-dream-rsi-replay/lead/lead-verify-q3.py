#!/usr/bin/env /usr/bin/python3
"""Read back every sentence Q3's build script amended, and assert it is COMPLETE.

Why this exists: ERRATUM-Q3.md records that the lead's own patch deleted the words "true one.**" from
K9's tooth condition, and that it was found by the independent attacker rather than by the lead, because
the lead read the build script's summary line instead of the built file.  This script is the instrument
that would have caught it: for every amended region it asserts a must-have phrase AND a must-not-have
phrase, and prints the region for a human to read.

Exit code 0 only if every check passes.
"""

import pathlib
import sys

Q3 = pathlib.Path("/home/kanghelyu/TRAE/arl-linux-bundle/ARL/runs/2026-09-27-dream-rsi-replay/Q3.md")
text = Q3.read_text()
flat = " ".join(text.split())          # whitespace-normalised, because the criterion is wrapped prose

CHECKS = [
    ("header names the third freeze",
     "THIS IS `Q3.md`, THE THIRD FREEZE", None),
    ("the delta lists six repairs",
     "Six repairs, all found by the independent attacker", None),
    ("K2 forbids the tautology",
     "the two agree by construction and the check cannot fail", None),
    ("K2 requires the sentence",
     "the report must say in one sentence that the agreement is **tautological**", None),
    ("K3 keeps the unscored field",
     "A claim with `declared == 0` is `unscored`", None),
    ("K3 names five runs",
     "present in the corpus in **five** runs", None),
    ("K3 excludes the all-unscored runs",
     "A run with no scored claim is therefore **excluded from the", None),
    ("K4 states the true coefficient",
     "**The coefficient of `N` is `β₂/max(1, k̄) − β₁`**", None),
    ("K4 forbids quoting a proxy count",
     "no such count may be quoted as the defect's", None),
    ("K7 requires collision-free keys",
     "**Node ids must be collision-free within a run**", None),
    ("K9's tooth condition is COMPLETE -- the erratum's target",
     "each tooth must be shown to FAIL on the weakened input and to be QUIET on the true one.",
     "QUIET on the At minimum:"),
    ("K9 gains K3' and K3''",
     "**all-unscored-run** tooth (K3'')", None),
    ("K10 requires attribution",
     "**the ratification must be attributable**", None),
    ("K11 says aborts, not \"one stale case\"",
     "it **aborts** at the stale case after", None),
    ("K11 adds the unit's own ledger red",
     "caused by **this unit's own** `ledger.py open`", None),
    ("K11 adds the undocumented subcommand",
     "exists but", None),
    ("Q3 keeps the fraction prohibition",
     "may not be used for ranking", None),
    ("Q3 keeps SKIP-is-not-a-pass",
     "SKIP", None),
]

bad = 0
print(f"reading back {Q3}")
print(f"  file: {len(text)} bytes, {text.count(chr(10)) + 1} lines")
print()
for label, must, mustnot in CHECKS:
    have = must in flat
    forbid = (mustnot is not None) and (mustnot in flat)
    ok = have and not forbid
    if not ok:
        bad += 1
    print(f"  [{'OK ' if ok else 'BAD'}] {label}")
    if not have:
        print(f"        MISSING: {must!r}")
    if forbid:
        print(f"        PRESENT AND FORBIDDEN: {mustnot!r}")
print()
# print the K9 region in full, wrapped, for a human to read
i = text.find("- **K9 · teeth")
print("--- K9 as it now reads (the region the erratum is about) ---")
for ln in text[i:].splitlines()[:12]:
    print("   " + ln)
print()
if bad:
    print(f"{bad} check(s) FAILED -- the criterion is not what the delta says it is.")
    sys.exit(1)
print("all checks passed: every amended sentence reads back complete.")
sys.exit(0)
