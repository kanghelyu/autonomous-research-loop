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
  9. The pointer resolves: `SKILL.md` names a workspace, that workspace holds the
     workflow, and every relative path the pointer and the workflow name exists. The
     thin-skill architecture traded a big loaded document for an indirection, and an
     indirection that dangles fails silently -- the agent is told to read a path and has
     nothing. This is the check for that failure mode.
 10. The ledger contract exists: the three ledger directories, the templates
     `scripts/ledger.py` fills in, and the document that specifies them agree.
 11. No document hardcodes one machine's home directory. The repository is mirrored to
     other machines; a path naming one user is wrong everywhere else, and it is how a
     documented instruction becomes a plausible-looking lie.

Run it after touching the channel set, the gate set, the CLI surface, the run
layout, the vendored MathAtlas snapshot, the sub-agent definitions, or anything the
pointer resolves to:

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
#:
#: The split between `SKILL.md` and the workflow documents is deliberate: the pointer is
#: scanned so that a dangling one fails, and the workflow is scanned because it is now
#: what the other checks were written against.
DOCS = [ROOT / "SKILL.md", ROOT / "WORKFLOW.md", ROOT / "references/unit-workflow.md",
        *sorted((ROOT / "workflow").glob("*.md")),
        ROOT / "README.md", ROOT / "references" / "protocol.md"]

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
    54: "fifty-four", 55: "fifty-five", 56: "fifty-six", 57: "fifty-seven",
    58: "fifty-eight", 59: "fifty-nine", 60: "sixty",
    61: "sixty-one", 62: "sixty-two",
    63: "sixty-three", 64: "sixty-four",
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
    """Paths the docs promise inside a run directory must be created by init.

    Only fenced blocks that are *labelled* as a run layout are scanned -- those containing
    a line that is exactly `<run>/`. The previous version scanned every 2-space-indented
    filename in every document, which was wrong in both directions:

    * too wide -- a filename indented two spaces anywhere in the docs was read as a
      promise about a run directory. The workspace-ledger trees in `workflow/ledgers.md`
      are the first real example, and the tempting "fix" would have been to indent them
      four spaces to hide them from the checker, which is the checker dictating the
      document;
    * too narrow -- it never verified that the run-layout block was there at all, so
      deleting the block left the check green on the strength of the hardcoded fallback
      set below.

    The marker is the contract now: no block, no check, and the absence is itself a
    failure.
    """
    # Fences may carry an info string (```sh), so the opener is matched as
    # ```[^\n]*\n. Matching only a bare ``` opener mispaired every tagged block with
    # the fence after it, and the mispairing hid the run-layout block entirely -- the
    # check reported "no fenced block documents a run directory" while three documents
    # contained one. A checker that looks for a marker has to read fences the way
    # markdown does.
    layouts = [b for b in re.findall(r"```[^\n]*\n(.*?)```", text, re.S)
               if re.search(r"^\s*<run>/\s*$", b, re.M)]
    if not layouts:
        problems.append("no fenced block documents a run directory (no line reading "
                        "`<run>/`), so the documented run layout cannot be checked")
        return

    # The union of the blocks is not enough: `WORKFLOW.md` is the document a run follows,
    # so the layout has to be in *it*. Requiring only that some document carries the block
    # meant the block could be deleted from the contract while a copy in `README.md` kept
    # the check green -- injecting exactly that is how this assertion was found.
    wf = ROOT / "WORKFLOW.md"
    if wf.is_file() and not [b for b in re.findall(r"```[^\n]*\n(.*?)```",
                                                   wf.read_text(encoding="utf-8"), re.S)
                             if re.search(r"^\s*<run>/\s*$", b, re.M)]:
        problems.append("WORKFLOW.md documents no run directory: the file a run follows is "
                        "where the layout has to be stated")

    with tempfile.TemporaryDirectory(prefix="ar-checkdocs-") as tmp:
        run = st.Run.create(tmp, "layout check")
        made = {p.relative_to(run.root).as_posix() for p in run.root.rglob("*")}
        made |= {str(run.meta_p.relative_to(run.root)), "run.json"}

    # NOTE: `.jsonl` must precede `.json` in the alternation. Python's regex
    # alternation is first-match, so the other order silently truncates
    # `claims.jsonl` to `claims.json` and reports a file that was never meant.
    promised = set()
    for block in layouts:
        promised |= set(re.findall(
            r"^\s{2}([A-Za-z][\w./*<>-]*\.(?:jsonl|json|md|html|tex|py|lean|log))",
            block, re.M))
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

    on_disk = {p.relative_to(root).as_posix() for p in root.rglob("*")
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
#:
#: v3.0.0 split that surface in two. `SKILL.md` is a pointer now -- sixty-odd lines that
#: name the workspace and say what to read -- so its budget is tight, because anything
#: that grows there is either a second copy of the workflow or a rule that a run must
#: obey before it has read the contract. `WORKFLOW.md` inherits the 720-line surface the
#: pointer shed, and gets the same treatment: move rationale into `references/` or
#: `workflow/` rather than extending it.
#: v4.12 keeps entrypoints/worker startup short; the complete unit rules remain in
#: references/unit-workflow.md and still participate in normative consistency checks.
SKILL_MD_MAX_LINES = 75
WORKFLOW_MD_MAX_LINES = 80
DESCRIPTION_MAX_CHARS = 600

#: The budget above covered `WORKFLOW.md` and the pointer. The documents *around* them had
#: none, so the corpus grew exactly where nothing was watching: measured 2026-09-25, the
#: rule-bearing corpus reached 2,237 lines with no objection, and the same audit found the
#: heartbeat log was the largest text class in the archive. A rule-bearing document has a
#: budget; a log that records history may be long, but it too has a ceiling so that "it is
#: only a log" cannot become an unbounded exemption.
CONTRACT_MAX_LINES = 2500
CONTRACT_FILES = (
    "workflow/lessons.md", "workflow/campaigns.md", "workflow/maintenance.md",
    "workflow/parallelism.md", "workflow/workspace.md", "workflow/tick.md",
    "workflow/retrospective.md", "workflow/ledgers.md", "workflow/archive-obsidian.md",
    "references/protocol.md", "references/dispatch.md", "references/mathatlas.md",
)
LOG_MAX_LINES = {"references/pitfalls.md": 2200, "workflow/lessons.md": 800}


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
            f"SKILL.md is {n} lines, over the {SKILL_MD_MAX_LINES}-line budget. It is the "
            f"pointer: content that grows there is a second copy of the workflow, or a "
            f"rule a run must obey before it has read the contract. Put it in "
            f"WORKFLOW.md or workflow/, or raise the budget in check_docs.py deliberately")
    m = re.search(r"^description: (.*)$", text, re.M)
    if not m:
        problems.append("SKILL.md has no description")
    elif len(m.group(1)) > DESCRIPTION_MAX_CHARS:
        problems.append(
            f"the description is {len(m.group(1))} chars, over the "
            f"{DESCRIPTION_MAX_CHARS}-char budget: it is the selection surface, not a "
            f"second SKILL.md")

    w = ROOT / "WORKFLOW.md"
    if not w.is_file():
        problems.append("WORKFLOW.md is missing -- the pointer has nothing to point at")
        return
    for rel, maximum in (('workflow/runtime.md', 65), ('workflow/parallelism.md', 110)):
        doc = ROOT / rel
        if not doc.is_file():
            problems.append(f'missing runtime contract: {rel}')
        elif len(doc.read_text(encoding='utf-8').splitlines()) > maximum:
            problems.append(f'{rel} exceeds its {maximum}-line routine-read budget')
    if not (ROOT / 'references/unit-workflow.md').is_file():
        problems.append('phase router has lost its detailed unit contract')
    wn = len(w.read_text(encoding="utf-8").splitlines())
    if wn > WORKFLOW_MD_MAX_LINES:
        problems.append(
            f"WORKFLOW.md is {wn} lines, over its {WORKFLOW_MD_MAX_LINES}-line budget: "
            f"move rationale into references/ or workflow/ rather than extending the "
            f"contract")

    check_corpus_size()


def check_corpus_size() -> None:
    """Budget the documents around the contract, not only the contract.

    The failure this prevents is the one already paid for: `WORKFLOW.md` grew to 839 lines
    against an 820-line budget while the files beside it -- where its own error message
    tells an author to move rationale -- had no budget at all, and the whole corpus grew by
    more than the contract did. A single long file is a decision; a corpus that grows
    because nothing measures it is drift.
    """
    total = 0
    for rel in CONTRACT_FILES:
        p = ROOT / rel
        if not p.is_file():
            problems.append(f"{rel} is named in the contract corpus and does not exist")
            continue
        total += len(p.read_text(encoding="utf-8").splitlines())
    for rel, cap in LOG_MAX_LINES.items():
        p = ROOT / rel
        if not p.is_file():
            continue
        n = len(p.read_text(encoding="utf-8").splitlines())
        if n > cap:
            problems.append(
                f"{rel} is {n} lines, over its {cap}-line ceiling. It is a log, so growth "
                f"is expected -- but a ceiling is what stops 'it is only a log' from "
                f"becoming an exemption. Fold what has been superseded, or raise it here")
    # the two logs are ceilings of their own, and `workflow/lessons.md` is counted in both,
    # so subtract it once to keep the total about rule-bearing text
    total -= len((ROOT / "workflow/lessons.md").read_text(encoding="utf-8").splitlines()) if (ROOT / "workflow/lessons.md").is_file() else 0
    if total > CONTRACT_MAX_LINES:
        problems.append(
            f"the rule-bearing corpus is {total} lines, over the {CONTRACT_MAX_LINES}-line "
            f"budget. Fold what is superseded, or move narrative into "
            f"references/pitfalls.md, or raise the budget in check_docs.py deliberately")


#: A home directory that names one machine's user. `/Users/YOU/...` is not one: an
#: obvious placeholder is how the install docs write a path the reader must fill in, and
#: flagging it would make the check fire on its own documentation.
HOME_PATH_RE = re.compile(r"/(?:Users|home)/(?!YOU\b|USER\b|<)[A-Za-z0-9._-]+/")

#: Where the pointer is allowed to name a relative path. The optional prefix is what makes
#: this check real: the pointer writes its paths as `$WS/workflow/ledgers.md`, so a pattern
#: anchored at the backtick matched none of them -- the check passed while checking nothing,
#: which is the failure mode it exists to catch, one level up. Anything with a `<`, `*` or a
#: `$` inside the path itself is a shape rather than a path, and is skipped.
POINTER_PATH_RE = re.compile(
    r"`(?:\$WS/|\$ARL_WORKSPACE/|\$\{ARL_WORKSPACE\}/|\./)?"
    r"(WORKFLOW\.md|(?:workflow|references|scripts|agents|install|examples|mathatlas)/[\w./-]+)`")


def check_pointers() -> None:
    """The pointer must resolve, and the paths it names must exist.

    This architecture traded a 720-line loaded document for an indirection, and an
    indirection introduces a failure mode the old shape did not have: **a pointer that
    dangles**. The agent's whole contract becomes "read this file", and if the file is not
    there it has nothing -- not a stale copy, not a partial contract, nothing, and no
    error. So the workspace named in `SKILL.md` is checked for existence, and every
    relative path named by the pointer and by the workflow is checked against the tree.

    The check cannot verify a path on another machine, which is the honest limitation:
    it verifies that the pointer and the tree agree *here*, and `install/attach.sh`
    verifies the rest on the machine that matters.
    """
    skill_p = ROOT / "SKILL.md"
    if not skill_p.is_file():
        return
    skill = skill_p.read_text(encoding="utf-8")
    m = re.search(r'WS="\$\{(ARL_WORKSPACE):-\$HOME/([^}"]+)\}"', skill)
    if not m:
        problems.append('SKILL.md carries no `WS="${ARL_WORKSPACE:-$HOME/<dir>}"` pointer, '
                        'so there is nothing for the agent to resolve')
    else:
        ws = pathlib.Path.home() / m.group(2)
        if not ws.is_dir():
            problems.append(f"SKILL.md points at {ws}, which does not exist")
        elif not (ws / "WORKFLOW.md").is_file():
            problems.append(f"SKILL.md points at {ws}, which holds no WORKFLOW.md")

    for path, name in ((skill_p, "SKILL.md"), (ROOT / "WORKFLOW.md", "WORKFLOW.md")):
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        markdown_paths = re.findall(r"\]\(((?:workflow|references|scripts|agents|install|examples|mathatlas)/[\w./-]+|WORKFLOW\.md)(?:#[^)]*)?\)", text)
        for rel in sorted(set(POINTER_PATH_RE.findall(text)) | set(markdown_paths)):
            if not (ROOT / rel).exists():
                problems.append(f"{name} names `{rel}`, which does not exist")


def check_ledgers() -> None:
    """The ledger contract must exist, and the tool must agree with its own templates.

    `workflow/ledgers.md` says every run writes three files into `runs/<run-id>/` and that
    `scripts/ledger.py` writes them from `workflow/templates/`. Three things can break
    that silently: a ledger directory disappears, a template is renamed without the tool
    following, or the tool names a template that was never added. The template list is
    imported from the tool rather than copied here -- a copy of a list is a list that
    drifts, which is the defect this whole file exists to catch.
    """
    for d in ("runs", "issues", "retro"):
        if not (ROOT / d).is_dir():
            problems.append(f"the ledger directory `{d}/` is missing")
    for f in ("runs/README.md", "issues/README.md", "retro/README.md",
              "retro/CHANGELOG.md"):
        if not (ROOT / f).is_file():
            problems.append(f"`{f}` is missing")
    doc = ROOT / "workflow" / "ledgers.md"
    if not doc.is_file():
        problems.append("workflow/ledgers.md is missing -- the ledger contract has no home")
        return
    text = doc.read_text(encoding="utf-8")
    for token in ("scripts/ledger.py", "runs/", "issues/", "retro/"):
        if token not in text:
            problems.append(f"workflow/ledgers.md never names `{token}`")

    try:
        import ledger  # on sys.path via the ROOT/scripts insert above
    except Exception as exc:  # pragma: no cover - import failure is the report
        problems.append(f"could not import scripts/ledger.py: {exc}")
        return
    for name in getattr(ledger, "TEMPLATES", ()):
        p = ROOT / "workflow" / "templates" / name
        if not p.is_file() or not p.read_text(encoding="utf-8").strip():
            problems.append(f"scripts/ledger.py uses template `{name}`, which is missing "
                            f"or empty")


def check_portability(text: str) -> None:
    """No document or script may hardcode one machine's home directory.

    The repository is mirrored to other machines and follows the user's agents around; a
    path that names one user is wrong everywhere else. It is also how a documented
    instruction turns into a plausible-looking lie: the command is spelled with a real
    absolute path, so it reads as verified, and it works on exactly one machine. This is
    not hypothetical -- the anchor suite ran an inline snippet through one machine's
    interpreter, five times, and on any other checkout the suite errored out instead of
    testing the guard it exists for.

    Machine-specific values belong in `LOCAL.md`, which is gitignored, and the shipped
    documents are written in terms of `$HOME`, `$ARL_WORKSPACE` and the environment
    variables the engine already reads.
    """
    for m in HOME_PATH_RE.finditer(text):
        line = text[:m.start()].count("\n") + 1
        problems.append(f"docs hardcode a home directory `{m.group(0)}` (line {line}): use "
                        f"$HOME or $ARL_WORKSPACE, or move it to the gitignored LOCAL.md")
    for p in sorted(ROOT.glob("scripts/**/*.py")) + sorted(ROOT.glob("install/*")):
        if "__pycache__" in p.parts or not p.is_file():
            continue
        try:
            body = p.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        for m in HOME_PATH_RE.finditer(body):
            line = body[:m.start()].count("\n") + 1
            problems.append(f"{p.relative_to(ROOT)} hardcodes a home directory "
                            f"`{m.group(0)}` (line {line})")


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
    check_pointers()
    check_ledgers()
    check_portability(text)

    if problems:
        print(f"FAIL -- {len(problems)} inconsistency(ies):\n")
        for p in problems:
            print("  -", p)
        return 1
    n = len(implemented_channels())
    skill_lines = len((ROOT / "SKILL.md").read_text(encoding="utf-8").splitlines())
    flow_lines = len((ROOT / "WORKFLOW.md").read_text(encoding="utf-8").splitlines())
    print(f"OK -- {n} channels, {len(st.GATES)} gates, all subcommands, the documented "
          f"run layout, the MathAtlas bridge, the pointer and the ledger contract agree "
          f"with the implementation; budgets {skill_lines}/{SKILL_MD_MAX_LINES} (pointer) "
          f"and {flow_lines}/{WORKFLOW_MD_MAX_LINES} (workflow)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
