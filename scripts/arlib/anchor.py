#!/usr/bin/env python3
"""The question anchor: the run's own record of what it was asked.

Every other guard in this engine is *local to a claim*. The criteria freeze stops a
claim's criterion from moving, the battery stops a claim from passing unverified, and
the delegation gate stops a phase from closing silently. None of them can see the
failure this module exists for, because it is not a defect in any claim:

    the claim set can be entirely correct and still answer a different question.

A long run drifts. Each round looks productive -- a claim verified, a gap closed --
and the *set* of claims quietly becomes a neighbouring problem. `decide_terminal`
then reports SOLVED, because its condition is "no open claim, some verified, no
failed, every gate closed": the question does not appear in it at all. The evidence
for the drift is nowhere on disk, because the sharpened question and the success
criterion produced at SCOPE lived in an assumption ledger and a sub-agent's reply.

So the anchor is three things, and each one closes a distinct hole:

1. **The verbatim question is copied into `anchor.json` at `init`, not retyped.** The
   hook is `create()`, so the file exists before any phase runs and the copy cannot
   be a paraphrase. A later edit to `run.json`'s question is then *visible* --
   `state()` reports `question_moved`.
2. **The criterion is hash-frozen with the claim criteria.** `criteria_hash` folds
   `anchor.json`'s stamp into `criteria.freeze.json`, so relaxing or rewriting the
   criterion after the freeze is a tamper, exactly like editing a claim.
3. **The criterion must be discharged by verified claims.** `ar anchor --met
   --claims C1,C3 --how "..."` records which claims are supposed to carry it, and
   `state()` refuses unless every id exists and every one is `verified`. G7 is
   derived from this, so SOLVED is unreachable without it.

What this module cannot do, stated here so no reader assumes otherwise: it checks
that the cited claims passed the battery, *not* that they imply the criterion. That
last step is a judgement, and the point of writing it down -- and of printing it in
the deliverable -- is that it becomes an auditable one instead of an implicit one.

Absent for legacy trees: `anchor_required` is set by `create()`, so a run tree
written before this module existed behaves exactly as it did. Same precedent as the
criteria freeze, and for the same reason -- a new guard must not retroactively
change the verdict of an existing run.
"""
import datetime as _dt
import hashlib
import json
import pathlib

ANCHOR = "anchor.json"


def _now() -> str:
    return _dt.datetime.now().isoformat(timespec="seconds")


def _sha16(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def path(run) -> pathlib.Path:
    return run.root / ANCHOR


def load(run):
    """The anchor record, or ``None`` if this tree has none."""
    p = path(run)
    if not p.is_file():
        return None
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def frozen_projection(a: dict) -> dict:
    """The part of the anchor the freeze hashes.

    `met` is deliberately outside the projection: the discharge is a claim about the
    criterion, not part of it, and it has to remain writable after the freeze --
    otherwise the only way to close G7 would be to break the freeze.

    `criterion_scope` is inside it, for the same reason the criterion is: it says how
    strong an answer the run committed to, and lowering it afterwards would be the
    criterion-relaxation defect in a different field.
    """
    return {
        "question": a.get("question", ""),
        "sharpened": a.get("sharpened", ""),
        "criterion": a.get("criterion", ""),
        "criterion_scope": a.get("criterion_scope", "finite"),
    }


def stamp(a: dict) -> str:
    return _sha16(json.dumps(frozen_projection(a), sort_keys=True,
                             ensure_ascii=False))


def _save(run, a: dict) -> dict:
    a["sha16"] = stamp(a)
    path(run).write_text(json.dumps(a, indent=2, ensure_ascii=False) + "\n",
                         encoding="utf-8")
    return a


def seed(run) -> dict:
    """Create the anchor at ``init`` with the verbatim question and no criterion.

    Called by ``Run.create``. The question is read from ``run.meta`` after it is
    written, so this is a copy and not a second source of truth -- if the two ever
    disagree, `state()` says so rather than picking a winner.
    """
    a = {
        "question": run.meta["question"],
        "question_sha16": _sha16(run.meta["question"]),
        "sharpened": "",
        "criterion": "",
        "criterion_scope": "",
        "seeded": _now(),
        "written": None,
        "sha16": None,
        "met": None,
    }
    return _save(run, a)


def write(run, sharpened: str, criterion: str, criterion_scope: str = "") -> dict:
    """Fix the sharpened question, the operational criterion, and how strong an answer counts.

    Refused once a claim exists. The ordering is the whole point: a criterion written
    after the claim set is a criterion fitted to what was proved, which is the failure
    mode the freeze exists to make impossible and would otherwise walk straight through.

    The same ordering argument is what makes `criterion_scope` a real constraint: it is
    chosen here, before any claim exists, so it cannot be fitted to whatever evidence
    later turns up. Choosing the weakest level is allowed -- a question can genuinely be
    a finite question -- but it goes into a hash-frozen record that the deliverable
    prints, so it is a decision the reader can see rather than a default nobody noticed.
    """
    from . import verify as _vf

    sharpened = " ".join((sharpened or "").split())
    criterion = " ".join((criterion or "").split())
    if not sharpened or not criterion:
        raise ValueError("both --sharpened and --criterion are required and may not "
                         "be empty: an unwritten criterion is what G0 was supposed "
                         "to rule out and never could")
    if criterion_scope not in _vf.SCOPE_ORDER or criterion_scope == "none":
        raise ValueError(
            "--scope is required and must be one of "
            + " | ".join(s for s in _vf.SCOPE_ORDER if s != "none")
            + ". It says what strength of evidence the criterion demands, and the "
              "engine holds the discharge to it: kernel = all three Lean channels "
              "passed on the statement (a proof assistant checked it); symbolic = a "
              "symbolic identity or limit was decided over the declared domain; "
              "finite = a finite grid was computed. Choose it NOW, before any claim "
              "exists: it is hash-frozen with the criterion and printed in the "
              "deliverable, so it cannot be lowered later to fit whatever evidence "
              "turns up. `finite` is a legitimate choice for a question that is "
              "genuinely a finite question.")
    registered = [c for c in run.claims() if c.get("kind") != "context"]
    if registered:
        raise ValueError(
            f"{len(registered)} claim(s) are already registered ({', '.join(c['id'] for c in registered)}); "
            "the anchor must be written before the claim set exists, or the criterion "
            "can be shaped to fit what was already proved")
    prior = load(run) or {}
    a = {
        "question": run.meta["question"],
        "question_sha16": _sha16(run.meta["question"]),
        "sharpened": sharpened,
        "criterion": criterion,
        "criterion_scope": criterion_scope,
        "seeded": prior.get("seeded") or _now(),
        "written": _now(),
        "sha16": None,
        "met": prior.get("met"),
    }
    return _save(run, a)


def discharge(run, claims, how: str) -> dict:
    """Record which claims are supposed to carry the criterion.

    Free text is mandatory for the same reason the gate's `--evidence` is: the
    sentence is the part a reader audits, and a record that says nothing is
    indistinguishable from a record that was not thought about.
    """
    ids = [c.strip() for c in (claims or []) if c and c.strip()]
    how = " ".join((how or "").split())
    if not ids:
        raise ValueError("--claims is required: name the claim id(s) that carry the criterion")
    if not how:
        raise ValueError("--how is required: one sentence on how those claims discharge "
                         "the criterion, in words a reader can disagree with")
    a = load(run)
    if a is None:
        raise ValueError("anchor.json is absent; this tree has no anchor to discharge")
    if not a.get("criterion"):
        raise ValueError("the anchor has no criterion yet; write it with "
                         "`ar anchor --sharpened ... --criterion ...` first")
    known = {c.get("id") for c in run.claims()}
    unknown = [i for i in ids if i not in known]
    if unknown:
        raise ValueError(f"unknown claim id(s): {', '.join(unknown)}")
    a["met"] = {"claims": ids, "how": how, "at": _now()}
    _save(run, a)
    return a["met"]


def state(run) -> dict:
    """Everything the engine can check about the anchor, and why it fails."""
    required = bool((run.meta or {}).get("anchor_required"))
    a = load(run)
    out = {
        "required": required, "present": a is not None,
        "filled": False, "question_ok": False, "question_moved": False,
        "frozen_ok": True, "discharged": False,
        "claims": [], "unknown": [], "unverified": [], "claims_ok": False,
        "reasons": [], "ok": False, "why": "",
        # Echoed so a caller can print the criterion without loading the file a
        # second time -- the deliverable has to state it, and a renderer that
        # re-reads `anchor.json` itself is a second place that can disagree.
        "question": "", "sharpened": "", "criterion": "", "met": None,
        "criterion_scope": "finite", "scopes": {}, "too_weak": [], "reaching": [],
    }
    if a is None:
        out["ok"] = not required
        out["why"] = ("anchor.json is absent: the run never wrote down what it was "
                      "asked" if required else
                      "no anchor (tree predates the anchor guard)")
        out["reasons"] = ["anchor.json is absent"] if required else []
        return out

    out["filled"] = bool(a.get("sharpened")) and bool(a.get("criterion"))
    out["question"] = a.get("question", "")
    out["sharpened"] = a.get("sharpened", "")
    out["criterion"] = a.get("criterion", "")
    # An anchor that predates the scope field is held to `finite`, the weakest level,
    # so the guard cannot retroactively fail an existing run. Same precedent as
    # `anchor_required` and the criteria freeze.
    out["criterion_scope"] = a.get("criterion_scope") or "finite"
    out["question_ok"] = a.get("question") == (run.meta or {}).get("question")
    out["question_moved"] = not out["question_ok"]

    fp = run.root / "criteria.freeze.json"
    if fp.is_file():
        was = None
        try:
            was = json.loads(fp.read_text(encoding="utf-8")).get("anchor")
        except (OSError, ValueError):
            was = None
        # A freeze taken *before* the anchor existed cannot certify it.
        out["frozen_ok"] = was == a.get("sha16")

    met = a.get("met") or {}
    out["met"] = met or None
    out["claims"] = list(met.get("claims") or [])
    out["discharged"] = bool(met and out["claims"])
    by = {c.get("id"): c for c in run.claims()}
    out["unknown"] = [i for i in out["claims"] if i not in by]
    out["unverified"] = [i for i in out["claims"]
                         if i in by and by[i].get("status") != "verified"]
    out["claims_ok"] = out["discharged"] and not out["unknown"] and not out["unverified"]

    # Strength, not just existence. The run declared at SCOPE what strength of evidence
    # its criterion demands; here the engine compares that with the strength the battery
    # *measured* for each claim offered as the answer. This is the check whose absence
    # let a criterion demanding a proof be discharged by claims whose strongest evidence
    # was a finite table.
    from . import verify as _vf
    by_scope = {}
    for cid in out["claims"]:
        c = by.get(cid)
        if c is not None:
            by_scope[cid] = c.get("scope") or _vf.scope_of(c)
    out["scopes"] = by_scope
    want = out["criterion_scope"]
    # The requirement is that the discharge *contains* evidence of the demanded
    # strength, not that every cited claim has it. A discharge may name a symbolic
    # claim for context alongside the kernel-checked one that actually settles the
    # criterion, and failing that would be the check punishing a stronger answer for
    # being honest about its parts. `too_weak` is kept as information -- it is printed
    # in the deliverable -- but only `reaching` empty is a refusal.
    out["too_weak"] = sorted(
        cid for cid, got in by_scope.items() if _vf.scope_below(got, want))
    out["reaching"] = sorted(
        cid for cid, got in by_scope.items() if not _vf.scope_below(got, want))

    if not out["filled"]:
        out["reasons"].append("no criterion written "
                              "(ar anchor --sharpened ... --criterion ... --scope ...)")
    if out["question_moved"]:
        out["reasons"].append("the anchored question no longer matches run.json")
    if not out["frozen_ok"]:
        out["reasons"].append("the criterion moved after the criteria freeze")
    if not out["discharged"]:
        out["reasons"].append("no discharge recorded "
                              "(ar anchor --met --claims C1[,C2] --how ...)")
    elif out["unknown"]:
        out["reasons"].append("the discharge cites unknown claim id(s): "
                              + ", ".join(out["unknown"]))
    elif out["unverified"]:
        out["reasons"].append("the discharge cites claim(s) that did not pass the "
                              "battery: " + ", ".join(out["unverified"]))
    elif not out["reaching"]:
        out["reasons"].append(
            "the criterion demands " + want + " evidence and no claim in the discharge "
            "reaches it: " + ", ".join(f"{cid} ({by_scope[cid]})" for cid in out["too_weak"])
            + ". Offer a claim that reaches " + want + ", or write a run whose criterion "
              "says " + (min(by_scope.values()) if by_scope else "finite")
            + " -- the criterion is hash-frozen, so it cannot be lowered here")
    out["ok"] = not out["reasons"]
    out["why"] = ("the anchored criterion is discharged by claims that passed the "
                  "battery" if out["ok"] else "; ".join(out["reasons"]))
    return out
