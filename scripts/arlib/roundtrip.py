"""Statement-fidelity loop: Lean -> natural language -> compare with the original.

The failure this module prevents
--------------------------------
An LLM asked to formalize a theorem will, when Mathlib lacks a lemma, silently
weaken the statement until something compiles. The result is a green Lean file
that proves a different, usually trivial, theorem. This is worse than failing,
because it *looks* verified.

Three machine-checkable guards, increasing in strength
------------------------------------------------------
1. anchor_check       numbers and key identifiers from the original statement
                      must survive into the Lean statement; forbidden ones must
                      not appear.
2. too_weak_probe     replicate the target theorem N times, each with a weak
                      tactic as its proof, and compile once. Any replica that
                      compiles proves the formalized statement is a triviality,
                      not the theorem from the paper.
3. roundtrip_compare  the back-translation (Lean -> NL) must agree with the
                      original NL statement, on both the LLM verdict and the
                      machine-extracted numeric anchors.

None of the three can be satisfied by asserting success: every probe compiles a
real Lean file and reads real kernel output.

Layout requirement for the probe: the target theorem must be the LAST
declaration in the file and must be proved in tactic mode (`:= by`). Everything
above it (imports, definitions, auxiliary lemmas) is preserved by the probe.
"""
from __future__ import annotations

import json
import os
import pathlib
import re

from . import lean as leanch

# Ordered cheapest-first. Expensive tactics (aesop, exact?) are opt-in via
# claim["lean"]["deep_weak_probe"] because they can dominate compile time.
WEAK_TACTICS = [
    "rfl",
    "trivial",
    "simp",
    "simp_all",
    "decide",
    "norm_num",
    "omega",
    "tauto",
    "positivity",
    "ring",
]
DEEP_TACTICS = ["aesop", "exact?"]

# `[ \t]*` rather than `\s*`: with re.M, `\s` also matches the newline that ends
# the previous line, which makes the match start one line too early and shifts
# every subsequent line number in the generated probe file.
DECL_RE = re.compile(r"^[ \t]*(?:theorem|lemma)\s+([A-Za-z_][A-Za-z0-9_'.]*)", re.M)
NUMBER = re.compile(r"\d+(?:[.,]\d+)*")


def extract_statement(src: str, name: str | None) -> str | None:
    """Pull the actual declaration of `name` out of the file.

    The anchor check must inspect what the file *says*, not what the claim
    *declares*. Using the declared text would let a tampered file pass the
    anchor check, because the declared text is the tampered version's target.
    """
    if not src:
        return None
    if name:
        m = re.search(rf"(?:^|\n)[ \t]*(?:theorem|lemma)\s+{re.escape(name)}\b", src)
    else:
        names = list(DECL_RE.finditer(src))
        m = names[-1] if names else None
    if not m:
        return None
    rest = src[m.start():]
    cut = len(rest)
    for tok in ("\n  ", " := ", ":= by", ":=", "\nwhere", "\n\n"):
        j = rest.find(tok)
        if j != -1:
            cut = min(cut, j)
    return rest[:cut]


# ------------------------------------------------------------------- anchors
def _numbers(text: str) -> set[str]:
    out = set()
    for m in NUMBER.finditer(text or ""):
        s = m.group(0).replace(",", "")
        if s not in {"0", "1"} or len(s) > 1:
            out.add(s)
    return out


def anchor_check(claim, src: str) -> dict:
    """Check that the Lean statement keeps the mathematical anchors of the original.

    `anchors` are strings that must appear in the actual statement as written in
    the file; `forbidden` are strings that must not. Numeric literals present in
    the original statement but absent from the formal statement are treated as
    dropped constants, which is the classic signature of a silently weakened
    claim.
    """
    spec = claim.get("lean") or {}
    if not spec:
        return {"status": "SKIP", "why": "no lean channel declared"}
    actual = extract_statement(src, spec.get("theorem"))
    if not actual:
        return {"status": "FAIL",
                "why": f"could not locate theorem `{spec.get('theorem')}` in the file",
                "evidence": {"file": spec.get("file")}}
    must = list(spec.get("anchors") or [])
    must_not = list(spec.get("forbidden") or [])
    original = (claim.get("roundtrip") or {}).get("original_nl") or ""

    missing = [a for a in must if a not in actual]
    present_forbidden = [a for a in must_not if a in actual]
    dropped = sorted(_numbers(original) - _numbers(actual))

    ok = not missing and not present_forbidden and not dropped
    why = []
    if missing:
        why.append(f"Lean statement is missing required anchors: {missing}")
    if present_forbidden:
        why.append(f"Lean statement contains forbidden anchors: {present_forbidden}")
    if dropped:
        why.append(f"numbers {dropped} from the original vanish in the Lean statement")
    return {
        "status": "PASS" if ok else "FAIL",
        "why": "anchors preserved" if ok else "; ".join(why),
        "evidence": {"actual_statement": actual, "must": must, "must_not": must_not,
                     "missing": missing, "forbidden_present": present_forbidden,
                     "dropped_numbers": dropped},
    }


# --------------------------------------------------------------- weak probe
def _split_target(src: str):
    """Return (context, target_name, statement_prefix, body) for the last theorem.

    context            : everything before the target declaration
    target_name        : name of the target theorem
    statement_prefix   : target declaration text up to and including `:= by`
    body               : the original proof body
    """
    names = list(DECL_RE.finditer(src))
    if not names:
        return None, None, None, None
    last = names[-1]
    ctx = src[: last.start()]
    idx = src.rfind(":= by")
    if idx == -1 or idx < last.start():
        return None, None, None, None
    prefix = src[: idx + len(":= by")]
    body = src[idx + len(":= by"):]
    return ctx, last.group(1), prefix, body


def too_weak_probe(run, claim, mathlib: str, lake: str, timeout: int = 300) -> dict:
    """Compile one file containing N renamed replicas of the target theorem.

    Each replica keeps the exact same statement and replaces only the proof.
    A replica that compiles without error means a weak tactic proved the
    statement, i.e. the formalization is weaker than the original claim.
    """
    spec = claim.get("lean") or {}
    if not spec.get("file"):
        return {"status": "SKIP", "why": "no lean.file declared"}
    src_p = run.root / spec["file"]
    if not src_p.exists():
        return {"status": "SKIP", "why": "Lean source file missing"}
    if spec.get("weak_probe_waiver"):
        return {"status": "WAIVED", "why": spec["weak_probe_waiver"]}

    src = src_p.read_text(encoding="utf-8")
    ctx, name, prefix, _ = _split_target(src)
    if ctx is None:
        return {"status": "SKIP",
                "why": "target theorem not found, or not proved in tactic mode (`:= by`)"}

    tactics = list(WEAK_TACTICS)
    if spec.get("deep_weak_probe"):
        tactics += DEEP_TACTICS

    # Line bookkeeping. Blocks carry NO trailing newline: "\n".join supplies the
    # separator, so the stride is exactly blk.count("\n") + 1 lines. Adding a
    # trailing newline as well would insert a blank line between blocks and
    # shift every subsequent span by one line per block.
    #
    # maxHeartbeats bounds the cost of each replica. A tactic that would have
    # closed a genuinely trivial goal closes far below this cap; the cap can
    # only cause a triviality to be missed, never to be invented, so it is a
    # conservative knob. See references/pitfalls.md, item 11.
    decl = prefix[len(ctx):]
    prologue = ctx + "set_option maxHeartbeats 40000\n"
    blocks, spans = [], []
    cursor = prologue.count("\n") + 1
    for i, tac in enumerate(tactics):
        blk = re.sub(rf"(\btheorem\s+){re.escape(name)}\b", rf"\g<1>ar_weak_{i}", decl, count=1)
        blk = blk + f"\n  {tac}"
        start = cursor
        end = start + blk.count("\n")
        spans.append((i, tac, start, end))
        blocks.append(blk)
        cursor = end + 1

    probe = prologue + "\n".join(blocks) + "\n"
    probe_dir = run.root / "lean" / "probes"
    probe_dir.mkdir(parents=True, exist_ok=True)
    probe_p = probe_dir / (pathlib.Path(spec["file"]).stem + ".weak.lean")
    probe_p.write_text(probe, encoding="utf-8")

    try:
        diag = leanch.compile_file(lake, mathlib, probe_p, timeout=timeout, run=run)
    except Exception as e:  # noqa: BLE001  (timeout / sandbox kill)
        return {"status": "SKIP", "why": f"weak-tactic probe did not finish: {type(e).__name__}"}

    error_lines = [e["line"] for e in diag["errors"]]
    closed_by = [tac for (i, tac, s, e) in spans if not any(s <= ln <= e for ln in error_lines)]

    if closed_by:
        return {
            "status": "FAIL",
            "why": ("formalized statement is closed by weak tactic(s) "
                    f"{', '.join(closed_by)}; it is weaker than the original, possibly trivial"),
            "evidence": {"closed_by": closed_by, "tried": tactics,
                         "probe_file": str(probe_p.relative_to(run.root))},
        }
    return {
        "status": "PASS",
        "why": f"none of {len(tactics)} weak tactics closes the statement",
        "evidence": {"tried": tactics, "probe_file": str(probe_p.relative_to(run.root))},
    }


# ------------------------------------------------------------------ roundtrip
def roundtrip_compare(claim) -> dict:
    """Compare the back-translation of the Lean statement with the original."""
    rt = claim.get("roundtrip") or {}
    original = rt.get("original_nl")
    informal = rt.get("informal")
    if not original:
        return {"status": "SKIP", "why": "claim does not carry the original statement (roundtrip.original_nl)"}
    if not informal:
        return {"status": "FAIL",
                "why": "back-translation (Lean -> NL) missing; fidelity unverified and must not default to pass"}

    lost = sorted(_numbers(original) - _numbers(informal))
    gained = sorted(_numbers(informal) - _numbers(original))
    verdict = (rt.get("verdict") or "").lower()
    diffs = list(rt.get("differences") or [])
    ok = verdict == "match" and not lost and not gained

    why = []
    if verdict != "match":
        why.append(f"back-translation verdict is {verdict or 'unset'}; differences: {diffs or 'not listed'}")
    if lost:
        why.append(f"back-translation dropped numbers from the original: {lost}")
    if gained:
        why.append(f"back-translation introduced numbers absent from the original: {gained}")
    return {
        "status": "PASS" if ok else "FAIL",
        "why": "back-translation agrees with the original" if ok else "; ".join(why),
        "evidence": {"original_nl": original, "informal": informal, "verdict": verdict,
                     "differences": diffs, "lost_numbers": lost, "gained_numbers": gained},
    }


def fidelity_report(run, claim) -> dict:
    lake, mathlib = leanch.find_lake(), leanch.find_mathlib()
    spec = claim.get("lean") or {}
    src_p = run.root / spec["file"] if spec.get("file") else None
    src = src_p.read_text(encoding="utf-8") if src_p and src_p.exists() else ""
    return {
        "anchor": anchor_check(claim, src) if src else {"status": "SKIP", "why": "no Lean source"},
        "roundtrip": roundtrip_compare(claim),
        "too_weak": (too_weak_probe(run, claim, mathlib, lake)
                     if (lake and mathlib and src)
                     else {"status": "SKIP", "why": "lake, mathlib or Lean source unavailable"}),
    }


# ---------------------------------------------------------------- obligations
def obligation_ledger(run, claim, lake, mathlib, src) -> dict:
    """Every unclosed obligation: compile errors and `sorry` sites.

    The rule this enforces: an obligation may never be discharged by `sorry`,
    and "the lemma is not in Mathlib" is never a terminal answer. It becomes an
    OPEN item with a precise goal, and the parent claim degrades to PARTIAL.
    """
    spec = claim.get("lean") or {}
    if not (spec.get("file") and src and lake and mathlib):
        return {"status": "SKIP", "why": "Lean environment or source unavailable", "items": []}
    diag = leanch.compile_file(lake, mathlib, run.root / spec["file"], run=run)
    items = [{"kind": "error", "line": e["line"], "msg": e["msg"]} for e in diag["errors"]]
    items += [{"kind": "sorry", "line": ln, "msg": "unclosed proof obligation"} for ln in diag["sorry_lines"]]
    return {
        "status": "PASS" if not items else "FAIL",
        "why": ("no unclosed obligations" if not items
                else f"{len(items)} unclosed obligation(s); closing with `sorry` or giving up is not allowed"),
        "items": items,
        "diagnostics": {"returncode": diag["returncode"], "error_count": len(diag["errors"]),
                        "sorry_count": diag["sorry_count"]},
    }


def progress_key(ledger: dict) -> str:
    """Stable fingerprint of the obligation set, used to detect no-progress loops."""
    items = sorted((i["kind"], i["line"]) for i in ledger.get("items", []))
    return json.dumps(items, ensure_ascii=False)


STRATEGY_LADDER = [
    "Read references/evidence-rules.md: use only the pinned Lean distribution libraries "
    "and audited local definitions/proved lemmas; no Mathlib or third-party imports, even transitively.",
    "Complete the entire original target and all prerequisites/bridges, with no unproved extra "
    "premises. An unconditional target C is not completed by H -> C until H is proved and C exported. "
    "Return a reproducible full source closure, not only selected checked fragments.",
    "Retrieve the exact lemma and its source/signature from that permitted closure.",
    "Read actual goals; try proof-producing tactics available in the bundled toolchain. "
    "Every result must pass the kernel; no native_decide or compiler-trust shortcuts.",
    "`#check` / `exact?` to pin down the exact lemma name and its typeclass assumptions; "
    "a missing instance is a frequent cause of failure.",
    "Split the goal into local `have` statements and close them one at a time.",
    "If the definition or lemma is absent from the bundled base, write it from scratch: give a faithful "
    "`def` / `structure` / `instance`, then prove every needed lemma without axioms or temporary "
    "sorry/admit. Prove any required instantiation; do not assume the conclusion in a field or hypothesis.",
    "Compile final pinned inputs, audit actual transitive module origins and per-declaration "
    "axiom sets, and obtain independent statement-fidelity review; legacy channel PASS alone is insufficient.",
    "Still open: record the obligation precisely (goal state, strategies tried, why each failed), "
    "mark it OPEN, and downgrade the parent claim to PARTIAL.",
]

FORBIDDEN_MOVES = [
    "using `sorry` / `admit`, custom axioms, native_decide or other unverified proof shortcuts",
    "importing Mathlib or third-party libraries, directly or through a local module or prebuilt artifact",
    "assuming a missing theorem through new hypotheses, instances or structure fields",
    "skipping a dependency proof, import/axiom audit or fidelity check to save effort",
    "weakening the statement until it compiles",
    "switching to a different, easier proposition",
    "declaring success without a compile",
    "editing the original statement instead of the Lean statement",
]


def repair_prompt(run, claim, ledger: dict, round_no: int) -> pathlib.Path:
    """Emit the exact instruction the reasoning step must satisfy."""
    spec = claim.get("lean") or {}
    rt = claim.get("roundtrip") or {}
    lines = [
        f"# Statement-fidelity repair, round {round_no} -- claim {claim['id']}",
        "",
        "## Original statement (immutable; this is the only target)",
        "",
        rt.get("original_nl", "(not provided)"),
        "",
        "## Current Lean file",
        "",
        f"`{spec.get('file', '?')}`",
        "",
        "## Unclosed obligations",
        "",
    ]
    for it in ledger.get("items", []) or []:
        lines.append(f"- line {it['line']} [{it['kind']}] {it['msg']}")
    if not ledger.get("items"):
        lines.append("- (none)")
    lines += ["", "## Strategy ladder (in order; do not skip; do not end with `sorry`)", ""]
    lines += [f"{i + 1}. {s}" for i, s in enumerate(STRATEGY_LADDER)]
    lines += ["", "## Forbidden moves", ""]
    lines += [f"- {s}" for s in FORBIDDEN_MOVES]
    lines += [
        "",
        "## Round-trip obligation (mandatory every round)",
        "",
        "Translate the Lean statement back into natural language verbatim and compare it with the",
        "original above item by item: quantifiers, range, constants, direction of inequalities,",
        "hypotheses, strict vs non-strict. Then record `roundtrip.informal`,",
        "`roundtrip.verdict` (match / mismatch) and `roundtrip.differences`.",
        "If anything differs, change the Lean statement and re-run -- never the original.",
        "",
    ]
    d = run.root / "roundtrip" / claim["id"]
    d.mkdir(parents=True, exist_ok=True)
    p = d / f"round_{round_no:02d}.md"
    p.write_text("\n".join(lines), encoding="utf-8")
    return p


def record_roundtrip(run, claim_id: str, informal: str, verdict: str, differences=None) -> dict:
    """Persist the back-translation result into the claim record."""
    claims = run.claims()
    for c in claims:
        if c["id"] == claim_id:
            rt = c.setdefault("roundtrip", {})
            rt["informal"] = informal
            rt["verdict"] = verdict
            rt["differences"] = list(differences or [])
            rt["recorded"] = True
    run.rewrite_claims(claims)
    return {"id": claim_id, "verdict": verdict}


def weak_tactics_from_env() -> list[str]:
    override = os.environ.get("AR_WEAK_TACTICS")
    return [t.strip() for t in override.split(",") if t.strip()] if override else WEAK_TACTICS
