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
  5. The vendored MathAtlas snapshot matches its own manifest exactly, and every
     `ar mathatlas <surface>` in the docs is real, and vice versa.
  6. The number of entries in `references/pitfalls.md` matches the count the
     README states about it.
  7. `agents/*.md` is byte-identical to what `scripts/write_agents.py` generates
     -- the files are generated, so a hand-edit to one is drift, not an edit.
  8. The documented gate list equals the implemented one, in both directions and
     in order -- a gate missing from the list reads as a gate nobody has to close.

Run it after touching the channel set, the gate set, the CLI surface, the run
layout, the vendored MathAtlas snapshot, or the sub-agent definitions:

    python scripts/check_docs.py            # exit 0 = consistent
"""
from __future__ import annotations

import json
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

#: Spelled-out counts for the defect log, which is longer than a channel list.
NUMBER_WORDS = {
    1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven",
    8: "eight", 9: "nine", 10: "ten", 11: "eleven", 12: "twelve", 13: "thirteen",
    14: "fourteen", 15: "fifteen", 16: "sixteen", 17: "seventeen",
    18: "eighteen", 19: "nineteen", 20: "twenty", 21: "twenty-one",
    22: "twenty-two", 23: "twenty-three", 24: "twenty-four", 25: "twenty-five",
    26: "twenty-six", 27: "twenty-seven", 28: "twenty-eight",
    29: "twenty-nine", 30: "thirty", 31: "thirty-one",
    32: "thirty-two",
    33: "thirty-three", 34: "thirty-four", 35: "thirty-five",
    36: "thirty-six", 37: "thirty-seven", 38: "thirty-eight",
    39: "thirty-nine", 40: "forty", 41: "forty-one",
    42: "forty-two", 43: "forty-three", 44: "forty-four", 45: "forty-five",
    46: "forty-six", 47: "forty-seven", 48: "forty-eight",
    49: "forty-nine", 50: "fifty", 51: "fifty-one", 52: "fifty-two", 53: "fifty-three",
    54: "fifty-four", 55: "fifty-five",
}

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


def check_mathatlas(text: str) -> None:
    """The vendored snapshot and the bridge surface must agree with the docs.

    Two distinct failure modes, both silent without this check:

    * the snapshot is *partial or polluted* -- a file the review manifest lists
      is absent, or the tree carries files the manifest never reviewed. The
      vendor's own checker validates only the listed files and is content to
      ignore extras, which is right for its own boundary but wrong for a
      snapshot whose whole claim is "byte-identical to the reviewed fork".
    * a bridge surface is added or renamed without the docs following, so the
      agent reads about a subcommand that does not exist.
    """
    root = ROOT / "mathatlas"
    manifest_p = root / "share_manifest.json"
    if not manifest_p.is_file():
        problems.append("mathatlas/ has no share_manifest.json -- snapshot missing")
        return
    try:
        manifest = json.loads(manifest_p.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        problems.append(f"vendored share_manifest.json is unreadable: {exc}")
        return
    if manifest.get("schema") != "mathatlas.source_share_manifest.v1":
        problems.append("vendored manifest declares an unexpected schema")

    declared = set(manifest.get("files") or [])
    if not declared:
        problems.append("vendored manifest declares no files")
    for name in sorted(p for p in declared if not (root / p).is_file())[:8]:
        problems.append(f"vendored manifest lists `{name}` but the file is absent")

    on_disk = {str(p.relative_to(root)) for p in root.rglob("*")
               if p.is_file() and "__pycache__" not in p.parts}
    for name in sorted(on_disk - declared)[:8]:
        problems.append(f"vendored tree contains `{name}`, which the manifest never reviewed")

    # Nested subcommands are invisible to check_cli, which only walks the
    # top-level subparsers, so the bridge needs its own pass.
    choices = arcli.build()._subparsers._group_actions[0].choices  # noqa: SLF001
    mm = choices.get("mathatlas")
    if mm is None:
        problems.append("no `mathatlas` subcommand is registered")
        return
    real = set(mm._subparsers._group_actions[0].choices)  # noqa: SLF001
    for surface in sorted(real):
        if not re.search(rf"ar mathatlas {re.escape(surface)}\b", text):
            problems.append(f"`ar mathatlas {surface}` exists but is not documented")
    for m in re.finditer(r"ar mathatlas ([a-z][a-z-]+)", text):
        if m.group(1) not in real:
            line = text[:m.start()].count("\n") + 1
            problems.append(
                f"docs reference `ar mathatlas {m.group(1)}` (line {line}) "
                f"but it is not a subcommand")


def check_pitfalls(text: str) -> None:
    """The defect log and the count the docs claim about it must agree.

    This drifts silently by construction: appending an entry to pitfalls.md
    cannot fail any check that only reads code, which is why it had already
    drifted before this check existed -- the log held eighteen entries while the
    README said seventeen. The log is excluded from the prose scan (its case
    studies quote broken strings verbatim), so the count is checked here
    instead.
    """
    log = ROOT / "references" / "pitfalls.md"
    if not log.is_file():
        problems.append("references/pitfalls.md is missing")
        return
    numbers = [int(n) for n in re.findall(r"^## (\d+)\.", log.read_text(encoding="utf-8"), re.M)]
    if not numbers:
        problems.append("references/pitfalls.md contains no numbered entries")
        return
    if numbers != list(range(1, len(numbers) + 1)):
        problems.append(
            f"references/pitfalls.md numbering is not 1..{len(numbers)} contiguous: "
            f"{numbers[:12]}{' ...' if len(numbers) > 12 else ''}")

    expected = NUMBER_WORDS.get(len(numbers))
    for m in re.finditer(r"([A-Za-z][A-Za-z-]*) defects found", text):
        if expected and m.group(1).lower() != expected:
            line = text[:m.start()].count("\n") + 1
            problems.append(
                f"docs say '{m.group(0)}' (line {line}) but the defect log holds "
                f"{len(numbers)} entries")
        elif expected is None:
            problems.append(
                f"defect log holds {len(numbers)} entries, outside the range this "
                f"check can spell; extend NUMBER_WORDS")


def check_agents() -> None:
    """`agents/*.md` must equal what `scripts/write_agents.py` generates.

    Every other generated artefact in this repo has a checker; these files did
    not. So a hand-edit to a generated agent file survived with all checks green,
    until the next regeneration silently reverted it -- which is exactly how the
    targeted-EXECUTE paragraph in `arl-literature.md` went missing once.
    `write_agents.py` is now import-safe and exposes `check()`; this compares its
    output with the tree, so the drift class fails loudly here instead.
    """
    try:
        import write_agents  # on sys.path via the ROOT/scripts insert above
    except Exception as exc:  # pragma: no cover - import failure is the report
        problems.append(f"could not import scripts/write_agents.py: {exc}")
        return
    for d in write_agents.check(ROOT / "agents"):
        problems.append(f"agents/ drifts from write_agents.py: {d}")


def check_gates(text: str) -> None:
    """The documented gate list must equal the implemented one, in both directions.

    Same defect class as the channel count (item 44): a list of gates in prose,
    about something the code owns, with nothing comparing the two. G7 was added in
    v1.6.0 and is derived rather than stored, which makes it *more* important that a
    reader can trust the documented set: a gate missing from the list reads as a gate
    that does not have to be closed.
    """
    try:
        import arlib.state as _st
    except Exception as exc:  # pragma: no cover - import failure is the report
        problems.append(f"could not import scripts/arlib/state.py: {exc}")
        return
    block = re.search(r"## Gates\s*\n+```\n(.*?)```", text, re.S)
    if not block:
        problems.append("no ```-fenced gate block under a '## Gates' heading")
        return
    documented = re.findall(r"^(G\d+)\s", block.group(1), re.M)
    implemented = list(_st.GATES)
    if documented != implemented:
        problems.append(
            f"the documented gate list {documented} differs from the implemented "
            f"{implemented} (order and membership both count)")


#: Budgets for the loaded surface. `SKILL.md` is what the Skill tool injects into a
#: session, so its length is a cost every run pays; `description` is what a model reads
#: when deciding whether to load the skill at all. Neither may grow past these without an
#: edit to this dict, which makes growth a decision rather than a drift. The numbers are
#: stated in `README.md` so a reader can see the budget without opening this file.
#:
#: The line budget was 620 and was raised to 720 on 2026-09-19 by the maintainer, on the
#: grounds that the check had started driving documentation surgery rather than
#: documentation discipline: three hard rules were compressed to their headlines purely
#: to fit, which is the check making the contract worse to make the number smaller. The
#: point of the budget is to catch *drift*, not to ration a decision the maintainer has
#: already made. If it starts causing surgery again, move rationale out instead of
#: raising it again.
SKILL_MD_MAX_LINES = 720
DESCRIPTION_MAX_CHARS = 1700


def check_skill_size() -> None:
    """The loaded surface has a budget, and exceeding it is a failure rather than a trend.

    This skill grew from ~200 to 669 lines in one day of releases, most of it rationale
    that belongs in `references/`. A document that only grows stops being read, and a
    skill that stops being read is not a contract. The budget is checked here so that
    "the skill got too big" is a failing test instead of an observation made a week later.
    """
    p = ROOT / "SKILL.md"
    if not p.is_file():
        problems.append("SKILL.md is missing")
        return
    text = p.read_text(encoding="utf-8")
    n = len(text.splitlines())
    if n > SKILL_MD_MAX_LINES:
        problems.append(
            f"SKILL.md is {n} lines, over the {SKILL_MD_MAX_LINES}-line budget: move "
            f"rationale into references/ rather than extending the loaded surface, or "
            f"raise the budget in check_docs.py deliberately")
    m = re.search(r"^description: (.*)$", text, re.M)
    if not m:
        problems.append("SKILL.md has no description")
        return
    if len(m.group(1)) > DESCRIPTION_MAX_CHARS:
        problems.append(
            f"the description is {len(m.group(1))} chars, over the "
            f"{DESCRIPTION_MAX_CHARS}-char budget: it is the selection surface, not a "
            f"second SKILL.md")


def main() -> int:
    text = docs_text()
    check_channels(text)
    check_cli(text)
    check_layout(text)
    check_mathatlas(text)
    check_pitfalls(text)
    check_gates(text)
    check_skill_size()
    check_agents()

    if problems:
        print(f"FAIL -- {len(problems)} inconsistency(ies):\n")
        for p in problems:
            print("  -", p)
        return 1
    n = len(implemented_channels())
    print(f"OK -- {n} channels, {len(st.GATES)} gates, all subcommands, the documented "
          f"run layout, the MathAtlas bridge and the SKILL.md budget "
          f"({len((ROOT / 'SKILL.md').read_text(encoding='utf-8').splitlines())}"
          f"/{SKILL_MD_MAX_LINES} lines) agree with the implementation")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
