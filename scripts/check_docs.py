#!/usr/bin/env python3
"""Doc/code consistency check.

Documentation drifts silently. This script turns the parts of the docs that can
be checked mechanically into assertions, so a renamed channel or a removed CLI
command fails loudly instead of leaving a plausible-looking lie in the README.

Checked:
  1. Every channel named in the docs exists in the implementation, and vice
     versa -- a channel that exists but is undocumented is as bad as the reverse.
  2. The channel count stated in prose matches the implementation.
  3. Every `ar <command>` shown in the docs is a real subcommand, and every real
     subcommand is documented.
  4. Every relative path the docs tell the reader to expect inside a run
     directory is actually created by `Run.create`.

Run it after touching the channel set, the CLI surface, or the run layout:

    python scripts/check_docs.py            # exit 0 = consistent
"""
from __future__ import annotations

import pathlib
import re
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from arlib import cli as arcli          # noqa: E402
from arlib import state as st            # noqa: E402
from arlib import verify as vf           # noqa: E402

#: Normative documents. `references/pitfalls.md` is deliberately EXCLUDED: it is
#: a defect log whose case studies quote broken strings verbatim (for example
#: the bad channel count that motivated this check). Scanning it would make the
#: checker flag its own examples, and the obvious "fix" would be to stop
#: recording the exact strings that failed -- which is the most valuable part of
#: the log. The exclusion is stated here so it is a decision rather than an
#: accident.
DOCS = [ROOT / "SKILL.md", ROOT / "README.md", ROOT / "references" / "protocol.md"]

WORDS = {3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight",
         9: "nine", 10: "ten", 11: "eleven", 12: "twelve"}

problems: list[str] = []


def docs_text() -> str:
    return "\n".join(p.read_text(encoding="utf-8") for p in DOCS if p.exists())


def implemented_channels() -> set[str]:
    """Channel names as they appear in `verify_claim`, read off the source.

    Parsed from the call sites rather than hardcoded, so the check cannot drift
    from the implementation it is checking.
    """
    src = (ROOT / "scripts" / "arlib" / "verify.py").read_text(encoding="utf-8")
    names = set(re.findall(r'channels\["([a-z_]+)"\]\s*=\s*_ch\("([a-z_]+)"', src))
    return {b for _, b in names} | {a for a, _ in names}


def check_channels(text: str) -> None:
    impl = implemented_channels()
    if not impl:
        problems.append("could not parse any channel from verify.py -- check_docs itself is stale")
        return

    for ch in sorted(impl):
        if f"`{ch}`" not in text:
            problems.append(f"channel `{ch}` is implemented but never named in the docs")

    documented = set()
    for m in re.finditer(r"^##\s+The verification battery\s*$(.*?)^##\s", text, re.M | re.S):
        documented |= set(re.findall(r"^\|\s*`([a-z_]+)`\s*\|", m.group(1), re.M))
    if not documented:
        problems.append("could not locate the verification-battery table in the docs")
    for ch in sorted(documented - impl):
        problems.append(f"docs name channel `{ch}` but no such channel is implemented")

    n = len(impl)
    expected = WORDS.get(n)
    if expected:
        # Two shapes have to be caught, and the first version of this check
        # missed the second entirely:
        #   "nine channels", "nine-channel battery"   -> number before the noun
        #   "one named channel out of nine"           -> number after the noun
        # The separator is `[\s-]+`, not `\s+`; requiring whitespace let
        # "nine-channel" through, which was a live occurrence in README.md.
        patterns = [
            # "nine channels", "nine-channel battery"
            (r"\b(" + "|".join(WORDS.values()) + r")\b[\s-]+channels?\b",
             lambda m: m.group(1)),
            # "one named channel out of nine". The connector is required to be
            # "of": a looser span matched the breakdown sentence
            # "Ten channels: three structural, six independent ..." and read
            # "three" as the total. A checker that cries wolf gets ignored.
            (r"\bchannels?\b\s+(?:out\s+)?of\s+(" + "|".join(WORDS.values()) + r")\b",
             lambda m: m.group(1)),
        ]
        for rx, pick in patterns:
            for m in re.finditer(rx, text, re.I):
                said = pick(m).lower()
                if said != expected:
                    line = text[:m.start()].count("\n") + 1
                    problems.append(
                        f"docs say '{m.group(0).strip()}' (line {line}) but {n} "
                        f"channels are implemented")


def check_cli(text: str) -> None:
    parser = arcli.build()
    real = set()
    for action in parser._subparsers._group_actions[0].choices:  # noqa: SLF001
        real.add(action)

    for cmd in sorted(real):
        if not re.search(rf"(?<![\w/.-])(?:\$AR|ar)\s+{re.escape(cmd)}\b", text):
            problems.append(f"subcommand `ar {cmd}` exists but is not documented")

    # `ar` must be a standalone token. Without the lookbehind, a path followed by
    # another path -- `chmod +x scripts/ar scripts/check_docs.py` -- reads as the
    # invocation `ar scripts`, which is a false positive that cost a round trip.
    # `$AR` is matched too, since the README defines that alias and uses it for
    # every example; matching only the bare `ar` left those examples unchecked.
    for m in re.finditer(r"(?<![\w/.-])(?:\$AR|ar)\s+([a-z][a-z-]+)\b", text):
        if m.group(1) not in real:
            line = text[:m.start()].count("\n") + 1
            problems.append(f"docs reference `ar {m.group(1)}` (line {line}) "
                            f"but it is not a subcommand")


def check_layout(text: str) -> None:
    """Paths the docs promise inside a run directory must be created by init."""
    with tempfile.TemporaryDirectory(prefix="ar-checkdocs-") as tmp:
        run = st.Run.create(tmp, "layout check")
        made = {str(p.relative_to(run.root)) for p in run.root.rglob("*")}
        made |= {str(run.meta_p.relative_to(run.root)), "run.json"}

    # NOTE: `.jsonl` must precede `.json` in the alternation. Python's regex
    # alternation is first-match, so the other order silently truncates
    # `claims.jsonl` to `claims.json` and reports a file that was never meant.
    promised = set(re.findall(
        r"^\s{2}([A-Za-z][\w./*<>-]*\.(?:jsonl|json|md|html|tex|py|lean|log))",
        text, re.M))
    promised |= {"run.json", "decisions.md", "claims.jsonl", "progress.log",
                 "archive/failures.jsonl", "artifacts/provenance.jsonl"}
    for p in sorted(promised):
        if "<" in p or "*" in p:
            continue
        if p not in made and p not in ("NEXT_STEP.md",):
            problems.append(f"docs promise `{p}` in a run directory but init does not create it")


def main() -> int:
    text = docs_text()
    check_channels(text)
    check_cli(text)
    check_layout(text)

    if problems:
        print(f"FAIL -- {len(problems)} inconsistency(ies):\n")
        for p in problems:
            print("  -", p)
        return 1
    n = len(implemented_channels())
    print(f"OK -- {n} channels, all subcommands, and the documented run layout agree "
          f"with the implementation")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
