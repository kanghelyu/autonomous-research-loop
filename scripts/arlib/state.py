"""Run state: phases, gates, budgets, assumption ledger, failure archive.

Design invariants
-----------------
* The loop NEVER blocks on user input. Every point that would otherwise be a
  question is recorded in decisions.md as a default assumption plus its risk,
  and the loop continues.
* The loop NEVER runs unbounded. Three budgets plus a per-phase attempt cap
  guarantee termination in one of three terminal states.
* The failure archive is append-only and never rewritten. Dead ends are
  first-class data, not garbage.
* The loop is externally observable while it runs. Every phase transition and
  every long-running step emits a flushed heartbeat line to progress.log and
  stdout, so "slow" and "wedged" are distinguishable from outside the process.
"""
from __future__ import annotations

import datetime as _dt
import hashlib
import json
import pathlib
import time

PHASES = ["SCOPE", "LITERATURE", "HYPOTHESIS", "EXECUTE", "VERIFY", "REVIEW", "PAPER", "DONE"]
TERMINALS = ("SOLVED", "PARTIAL", "EXHAUSTED")

DEFAULTS = {
    "max_iterations": 12,
    "wall_clock_min": 240,
    "max_phase_attempts": 3,
    "max_roundtrip_rounds": 4,
    "max_stalled_rounds": 2,
    "hardcode_sig_digits": 6,
    "tolerance": 1e-9,
}

GATES = {
    "G0": "research question is precise and the success criterion is operational",
    "G1": "literature checked: is the result already known, or is a weaker version known",
    "G2": "the conjecture or candidate solution is falsifiable and carries a verification plan",
    "G3": "every numeric/symbolic assertion has traceable provenance from an executed artifact",
    "G4": "verification battery passed: rerun-stable, no hardcoding, probe-sensitive, "
          "plus at least one independent mathematical channel",
    "G5": "adversarial review ran a counterexample search and listed surviving gaps",
    "G6": "deliverable written, including open problems, assumption ledger and failure archive",
    "G7": "the anchored success criterion is discharged by claims that passed the battery",
}

#: G7 is derived, never set by hand: it is `anchor.state()`. Letting an agent close
#: it with `ar gate --gate G7 --ok true` would put the one check that ties the
#: verdict back to the question on the same footing as the checks it is meant to
#: audit. `Run.set_gate` refuses it for that reason.
DERIVED_GATES = ("G7",)

#: Gate -> phase whose literature pass and dispatch record it needs. VERIFY (G4) is
#: absent on purpose: it is set by the battery, a program, and it dispatches nobody.
#: Lives here rather than in `cli.py` because `Run.check_gate_prerequisites` is the
#: only reader now -- two copies of this map drift, and the copy that drifts is the
#: one that was being enforced.
#: How deep a literature pass looked. A `negative` finding -- "nothing exists" -- must
#: reach at least `body`, because the abstract of a paper can omit the very theorem a
#: novelty verdict is being built on: arXiv:1312.0624's abstract mentions only Givens
#: rotations, and its section 5.1 contains the stationary-point theorem in question.
LIT_LEVELS = ("abstract", "body", "section", "verbatim")
LIT_DEEP_ENOUGH = ("body", "section", "verbatim")

#: Why a check may have failed. The engine cannot tell them apart; the agent must, and
#: must say so before the deliverable is written. See `Run.record_triage`.
TRIAGE_CAUSES = ("mathematics", "threshold", "polarity", "helper")

#: The heartbeat is telemetry, and its *tail* is the evidence: "is this run still working,
#: or wedged?". Writing every line made `progress.log` the largest text class in the archive
#: -- measured 2026-09-25 over 377 runs: 12.74 MB, more than the 11.51 MB of deliverables the
#: heartbeat exists to support. Past `HEARTBEAT_MAX_LINES` the middle is dropped, the opening
#: and the tail are kept, and a `log.pruned` line says exactly how much went, so a bounded log
#: can never be mistaken for a complete one.
HEARTBEAT_MAX_LINES = 240
HEARTBEAT_KEEP_HEAD = 20
HEARTBEAT_KEEP_TAIL = 160
#: Events that are mechanical churn: many per run, cheap, and already recorded elsewhere --
#: every channel verdict is in `claims.jsonl`, and every `exec` is in `artifacts/provenance.jsonl`.
#: A phase transition, a terminal state or an anchor write is never dropped.
HEARTBEAT_CHATTY = frozenset({"channel", "exec", "battery.claim", "lean.compile"})

GATE_PHASE = {
    "G0": "SCOPE", "G1": "LITERATURE", "G2": "HYPOTHESIS", "G3": "EXECUTE",
    "G5": "REVIEW", "G6": "PAPER",
}


class GateRefused(Exception):
    """A gate may not be closed as asked. Carries the reason and the remedy.

    Raised by `Run.set_gate` / `Run.check_gate_prerequisites` so that every caller --
    the CLI, a script, a sub-agent's wrapper -- gets the same refusal and the same
    instruction. `cmd_gate` catches it and exits 2.
    """

    def __init__(self, gate: str, why: str, remedy: str = ""):
        self.gate = gate
        self.why = why
        self.remedy = remedy
        super().__init__(f"gate {gate}: {why}" + (f" {remedy}" if remedy else ""))


def _now() -> str:
    return _dt.datetime.now().isoformat(timespec="seconds")


def sha16(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def sha16_file(path) -> str:
    return sha16(pathlib.Path(path).read_bytes().decode("utf-8", "replace"))


class Run:
    """A single autonomous research run, persisted on disk."""

    def __init__(self, root):
        self.root = pathlib.Path(root).expanduser().resolve()
        self.meta_p = self.root / "run.json"
        self.meta = json.loads(self.meta_p.read_text(encoding="utf-8")) if self.meta_p.exists() else None

    # ---------------------------------------------------------------- lifecycle
    @classmethod
    def create(cls, root, question, subject="mathematical physics", budgets=None):
        run = cls(root)
        run.root.mkdir(parents=True, exist_ok=True)
        for d in ("archive", "artifacts/scripts", "artifacts/out", "workstreams",
                  "review", "paper", "lean", "roundtrip"):
            (run.root / d).mkdir(parents=True, exist_ok=True)
        # Run layout (WORKFLOW.md) promises these in every run dir; create
        # them empty at init, appended to at runtime (provenance by `ar exec`,
        # failures by the failure archive).
        (run.root / "archive" / "failures.jsonl").touch()
        (run.root / "artifacts" / "provenance.jsonl").touch()
        run.meta = {
            "question": question,
            "subject": subject,
            "created": _now(),
            "phase": "SCOPE",
            "iteration": 0,
            # `iteration` counts phase-machine advances, which scripted fixture
            # plans bypass. A report that says "0 iteration(s)" about a run that
            # walked eight phases is the same defect class as announcing its own
            # terminal state as None: the artifact misdescribing its own
            # process. Both counters are therefore tracked and both are shown.
            "phases_visited": 0,
            "phase_attempts": {p: 0 for p in PHASES},
            "terminal": None,
            "terminal_reason": None,
            "budgets": {**DEFAULTS, **(budgets or {})},
            "started_epoch": time.time(),
            "gates": {k: False for k in GATES},
            "gate_evidence": {},
            "blocked_reentries": [],
            "stalled_rounds": 0,
            # Set by `create`, read by `anchor.state`. A tree written before the
            # anchor guard existed carries no such key and is therefore not held to
            # it -- the same precedent as the criteria freeze, so that adding a
            # guard never retroactively changes the verdict of an existing run.
            "anchor_required": True,
        }
        run._save()
        # After `_save`, so the copy is taken from the persisted question rather
        # than from the argument: `anchor.json` must record what the run was
        # actually created with, not what this function was handed.
        from . import anchor as _anchor
        _anchor.seed(run)
        (run.root / "decisions.md").write_text(
            "# Assumption ledger\n\n"
            "Every point where the loop would otherwise have asked the user is recorded here as a\n"
            "decision with a default assumption and its risk. The loop continues on that assumption\n"
            "and never blocks waiting for input.\n\n",
            encoding="utf-8",
        )
        for f in ("claims.jsonl", "archive/failures.jsonl",
                  "artifacts/provenance.jsonl", "review/rounds.jsonl",
                  "dispatch.jsonl", "literature.jsonl", "progress.log",
                  "tree.jsonl"):
            (run.root / f).write_text("", encoding="utf-8")
        # The discovery tree is written *by the engine*, not reconstructed later: the
        # root node now, one node appended per `exec` / `dispatch --record` /
        # `add-claim`. `tree.jsonl` is in the run layout (WORKFLOW.md) and therefore
        # has to exist from `init` -- `check_docs.py` refuses a documented run file
        # that `init` does not create, and it is right to.
        from . import tree as _tree
        _tree.record_tree(run.root)
        # The cycle manifest is in the run layout too, so it exists from `init` as an
        # explicit bootstrap (every measurement absent AND named) and `ar finish`
        # replaces it with the measured cycle. Same rule as `tree.jsonl`, different
        # lifecycle: that one is append-only, this one is one file per cycle.
        from . import replay as _replay
        _replay.bootstrap_manifest(run.root)
        return run

    def _save(self):
        self.meta_p.write_text(json.dumps(self.meta, ensure_ascii=False, indent=2), encoding="utf-8")

    def load(self):
        if self.meta is None:
            raise SystemExit(f"not a run directory: {self.root}")
        return self

    # ------------------------------------------------------------------ budget
    def elapsed_min(self) -> float:
        return (time.time() - self.meta["started_epoch"]) / 60.0

    def budget_left(self) -> dict:
        b = self.meta["budgets"]
        return {
            "iterations": b["max_iterations"] - self.meta["iteration"],
            "minutes": round(b["wall_clock_min"] - self.elapsed_min(), 2),
        }

    def budget_exhausted(self) -> str | None:
        left = self.budget_left()
        if left["iterations"] <= 0:
            return "iteration budget exhausted"
        if left["minutes"] <= 0:
            return "wall-clock budget exhausted"
        return None

    # ------------------------------------------------------------------- gates
    def set_gate(self, gate: str, ok: bool, note: str = "", evidence: str | None = None,
                 scripted_reason: str | None = None):
        """Close or mark a gate. Every prerequisite lives here, not in the CLI.

        Why here: the prerequisites were implemented in `cli.cmd_gate`, and a real run
        then bypassed all of them by writing a 23-line wrapper that called this method
        directly -- its docstring even said "in agent mode there is no CLI for those",
        which was false, because `ar gate` has existed since the first release. The
        result was a run with `G0`..`G6` all true, `gate_evidence` empty, and no
        `literature.jsonl`, no `dispatch.jsonl`, no `criteria.freeze.json`, no
        `anchor.json` on disk: every guard added between v1.3.0 and v1.6.0, absent,
        because they were attached to the interface instead of to the object.

        A guard that a caller can step around by importing the library is not a guard.
        So the checks live on the object and `cmd_gate` catches `GateRefused` and
        prints it -- one implementation, two callers, and the message a script author
        sees now names the command that exists.

        `scripted_reason` is the one deliberate way past them, for the scripted
        fixtures: it must be a non-empty string saying why, and it is recorded in the
        failure archive and the heartbeat. Silence is still the one thing that does
        not pass.
        """
        if gate in DERIVED_GATES:
            raise GateRefused(
                gate, "it is derived from anchor.json and cannot be set by hand",
                "Record the discharge with `ar anchor --run DIR --met --claims C1[,C2] "
                "--how \"...\"`; the engine re-reads it, and it is satisfied only when "
                "every claim it cites passed the battery.")
        if ok and not evidence and not scripted_reason:
            raise GateRefused(
                gate, "closing a gate requires --evidence naming the file or claim that "
                      "closes it",
                f"`ar gate --run DIR --gate {gate} --ok true --evidence "
                "<file-or-claim-id>`")
        if ok and scripted_reason:
            # One archive entry per run, not one per gate: thirteen identical lines
            # would bury the failures the fixture is actually about. The heartbeat is
            # per gate, so `ar progress` still shows which ones were skipped.
            self.heartbeat("gate.scripted", gate=gate, why=scripted_reason)
            already = any(f.get("kind") == "GATE" and "scripted plan" in str(f.get("why"))
                          for f in self.failures())
            if not already:
                self.log_failure(phase=self.meta["phase"], kind="GATE", what="all gates",
                                 why=f"gate prerequisites bypassed by a scripted plan: "
                                     f"{scripted_reason}")
        elif ok:
            self.check_gate_prerequisites(gate)

        self.meta["gates"][gate] = bool(ok)
        if ok:
            self.meta.setdefault("gate_evidence", {})[gate] = evidence or ""
        if note and not ok:
            self.log_failure(phase=self.meta["phase"], kind="GATE", what=gate, why=note)
        self._save()

    def check_gate_prerequisites(self, gate: str):
        """Raise `GateRefused` unless `gate` may be closed on this run.

        Split out from `set_gate` so a caller can ask the question without setting
        anything -- `ar gate --ok false` should be able to report what is missing
        without having to attempt the close.
        """
        from . import anchor as _anchor
        from . import dispatch as _dp

        if gate == "G0":
            # G0 says "the research question is precise and the success criterion is
            # operational". That is a claim about a written object, and until v1.6.0
            # there was no written object, so the gate was satisfied by asserting it.
            ast = _anchor.state(self)
            if not ast["filled"]:
                raise GateRefused(
                    gate, "G0 asserts that a success criterion exists and none is "
                          "written",
                    'write it with `ar anchor --run DIR --sharpened "..." --criterion '
                    '"..."`; the write is refused once a claim exists, so it has to '
                    "happen in SCOPE.")
            if ast["question_moved"]:
                raise GateRefused(
                    gate, "the anchored question no longer matches run.json's question "
                          "-- the run is no longer answering what it was created with",
                    "restore the question in run.json, or start a run for the new one.")

        need = GATE_PHASE.get(gate)
        if not need:
            return
        require_claim = (gate == "G3")
        if not self.lit_for_phase(need, require_claim=require_claim):
            if require_claim:
                raise GateRefused(
                    gate, "no TARGETED literature pass for the core non-trivial "
                          "proof/computation of a claim is recorded",
                    "record one with `ar lit --phase EXECUTE --claim <id> --file "
                    "review/<artifact>`; the artifact must already exist.")
            raise GateRefused(
                gate, f"no literature pass for the {need} phase is recorded",
                f"record one with `ar lit --phase {need} --scope <broad survey> "
                f"--question <sub-question> --file review/<artifact>`.")
        missing = _dp.unrecorded_roles(self, need)
        if missing:
            raise GateRefused(
                gate, "the roles the plan asks for in the " + need
                      + " phase were neither dispatched nor declared inline: "
                      + ", ".join(missing),
                "record each with `ar dispatch --record --role <r>`; if you did the "
                "work inline instead, say so with `--result inline --note <why>`. A "
                "phase whose roles were neither dispatched nor declared inline is a "
                "phase that skipped its delegation.")

    def unmet_gates(self):
        """Gates that are not closed. G7 is computed, not read.

        Every other gate is a flag the orchestrator sets with cited evidence, which
        is the right shape for a judgement about work that was done. G7 is different
        in kind: it asserts that the certified claims still answer the question the
        run was created with, and an assertion of that form is worth exactly as much
        as the check behind it. So the flag in `run.json` is ignored and the value is
        recomputed from `anchor.json` on every read.
        """
        gates = dict(self.meta["gates"])
        from . import anchor as _anchor
        st = _anchor.state(self)
        for g in DERIVED_GATES:
            if g in gates:
                gates[g] = st["ok"] if st["required"] else True
        return [g for g, ok in gates.items() if not ok]

    def anchor_state(self) -> dict:
        from . import anchor as _anchor
        return _anchor.state(self)

    # ---------------------------------------------------------------- ledger
    def log_decision(self, question: str, assumption: str, risk: str, phase: str | None = None):
        n = len([ln for ln in (self.root / "decisions.md").read_text(encoding="utf-8").splitlines()
                 if ln.startswith("## D")]) + 1
        entry = (
            f"\n## D{n} -- {_now()} -- {phase or self.meta['phase']}\n\n"
            f"- **Question that would have gone to the user**: {question}\n"
            f"- **Default assumption taken**: {assumption}\n"
            f"- **Risk if the assumption is wrong**: {risk}\n"
        )
        with (self.root / "decisions.md").open("a", encoding="utf-8") as fh:
            fh.write(entry)
        return entry

    def decisions_count(self) -> int:
        return len([ln for ln in (self.root / "decisions.md").read_text(encoding="utf-8").splitlines()
                    if ln.startswith("## D")])

    def log_failure(self, phase: str, kind: str, what: str, why: str, detail: str = ""):
        rec = {"ts": _now(), "phase": phase, "kind": kind, "what": what, "why": why, "detail": detail}
        with (self.root / "archive/failures.jsonl").open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
        return rec

    def failures(self):
        p = self.root / "archive/failures.jsonl"
        return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]

    # -------------------------------------------------------------- heartbeat
    def heartbeat(self, event: str, **fields):
        """Append one timestamped progress line, and echo it to stdout.

        Why this exists. A `lake env lean` compile that imports Mathlib writes
        nothing to disk for minutes. Observed failure: a fixture run sat with
        zero file writes for 7m24s while still in SCOPE, and there was no way
        to tell a slow compile from a deadlock -- the only available response
        was to kill a run that might have been making progress. Every
        long-running step now announces itself before and after, so an external
        observer can distinguish "still working" from "wedged" without
        attaching a debugger.

        The heartbeat is deliberately write-and-flush per line rather than
        buffered: a buffered heartbeat would be lost exactly when the process
        is killed, which is when it is needed most.
        """
        rec = {
            "ts": _now(),
            "elapsed_min": round(self.elapsed_min(), 2),
            "phase": self.meta["phase"],
            "iteration": self.meta["iteration"],
            "event": event,
            **fields,
        }
        try:
            with (self.root / "progress.log").open("a", encoding="utf-8") as fh:
                fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
                fh.flush()
        except OSError:
            pass  # a run must never die because its heartbeat could not be written
        self._prune_heartbeat()
        suffix = " ".join(f"{k}={v}" for k, v in fields.items())
        print(f"[ar {rec['elapsed_min']:>7.2f}m {rec['phase']:<10s}] {event}"
              + (f"  {suffix}" if suffix else ""), flush=True)
        return rec

    def _prune_heartbeat(self):
        """Bound `progress.log`, keeping the opening and the tail.

        Drops the *middle*, and only churn: a phase transition, a terminal state, an anchor
        write or a failure stays. A `log.pruned` line records what went, so the file is
        bounded without ever reading as complete. Never raises -- a run must not die because
        its telemetry could not be trimmed.
        """
        p = self.root / "progress.log"
        try:
            lines = p.read_text(encoding="utf-8").splitlines()
            if len(lines) <= HEARTBEAT_MAX_LINES:
                return
            head = lines[:HEARTBEAT_KEEP_HEAD]
            tail = lines[-HEARTBEAT_KEEP_TAIL:]
            kept, churn = [], 0
            for line in lines[HEARTBEAT_KEEP_HEAD:len(lines) - HEARTBEAT_KEEP_TAIL]:
                try:
                    event = json.loads(line).get("event")
                except (ValueError, AttributeError):
                    event = None
                if event in HEARTBEAT_CHATTY:
                    churn += 1
                else:
                    kept.append(line)
            room = HEARTBEAT_MAX_LINES - HEARTBEAT_KEEP_HEAD - HEARTBEAT_KEEP_TAIL - 1
            hard = max(0, len(kept) - room)
            if hard:
                kept = kept[hard:] if room > 0 else []
            marker = json.dumps({
                "ts": _now(),
                "elapsed_min": round(self.elapsed_min(), 2),
                "phase": self.meta["phase"],
                "iteration": self.meta["iteration"],
                "event": "log.pruned",
                "dropped_churn": churn,
                "dropped": hard,
                "why": "progress.log is bounded; the opening and the tail are kept",
            }, ensure_ascii=False)
            p.write_text("\n".join(head + [marker] + kept + tail) + "\n", encoding="utf-8")
        except OSError:
            pass

    def heartbeats(self):
        p = self.root / "progress.log"
        if not p.exists():
            return []
        return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]

    # ------------------------------------------------------------------ claims
    def add_claim(self, claim: dict):
        claim.setdefault("status", "open")
        with (self.root / "claims.jsonl").open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(claim, ensure_ascii=False) + "\n")
        return claim

    def claims(self):
        p = self.root / "claims.jsonl"
        return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]

    def rewrite_claims(self, claims):
        with (self.root / "claims.jsonl").open("w", encoding="utf-8") as fh:
            for c in claims:
                fh.write(json.dumps(c, ensure_ascii=False) + "\n")

    # ------------------------------------------------------------- literature
    def record_lit(self, phase, scope, question, file, claim=None, decision=None,
                   finding=None, level=None):
        """Append a literature pass to ``literature.jsonl`` and emit a heartbeat.

        A pass is the recorded fact that, before a phase began, the loop did a
        literature sweep and wrote an artifact under ``review/``. The artifact
        file must already exist on disk: a report is a claim about the
        literature, not evidence of having read it.

        `finding` and `level` record *how deep* the pass looked, because a negative
        verdict is as unverified as a positive one and is more dangerous in a novelty
        judgement: "no precedent exists" silently raises the novelty claim while looking
        like diligence. Measured on one real paper (arXiv:1312.0624), three sessions
        reached three different conclusions -- "the closest precedent is its Theorem 3"
        (report level), "no such theorem exists" (abstract page only), and "it exists,
        section 5.1" (verbatim). The abstract mentions none of it. So a pass whose
        `finding` is `negative` must state a `level` of `body` or deeper and is refused
        otherwise. A `positive` pass may stay at `abstract`: citing something you found
        is a claim the reader can open and check.
        """
        finding = (finding or "positive").lower()
        if finding not in ("positive", "negative", "inconclusive"):
            raise ValueError("finding must be positive | negative | inconclusive")
        level = (level or "").lower() or None
        if level is not None and level not in LIT_LEVELS:
            raise ValueError("level must be one of " + " | ".join(LIT_LEVELS))
        if finding == "negative" and level not in LIT_DEEP_ENOUGH:
            raise ValueError(
                "a negative literature finding ('nothing exists' / 'no precedent') "
                "requires --level body|section|verbatim; got "
                f"{level or '(none)'}. A search that stopped at the abstract cannot "
                "support the claim that something does not exist -- measured on "
                "arXiv:1312.0624, whose abstract mentions only Givens rotations while "
                "its section 5.1 contains the theorem a novelty verdict had already "
                "been built on. Re-read at the level the claim needs, then record it.")
        rec = {"ts": _now(), "phase": phase, "scope": scope,
               "question": question, "file": file, "claim": claim,
               "decision": decision, "finding": finding, "level": level}
        with (self.root / "literature.jsonl").open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
        self.heartbeat("literature", phase=phase, scope=scope,
                       claim=claim or "-", file=file,
                       finding=finding, level=level or "-")
        return rec

    # ------------------------------------------------------- failure triage
    def record_triage(self, claim_id: str, cause: str, note: str = "") -> dict:
        """Classify why a claim failed. Appends to ``triage.jsonl``.

        A failing check has four suspects, not two. The mathematics may be wrong, the
        criterion's *threshold* may be wrong, its *polarity* may be wrong, or one of the
        helpers the check was built on may be wrong. A real incident from the run this
        engine was written against: claim E2 asserted that a false claim "fails", but the
        condition tested for the false claim *holding*, so the test reported FAIL exactly
        when the machinery was working -- a polarity error, not a mathematical one. Had it
        been misread as mathematics, a correct construction would have been discarded.

        So a `failed` claim has to say which it was before the deliverable is written. The
        classification is the agent's; the requirement is the engine's.
        """
        cause = (cause or "").lower()
        if cause not in TRIAGE_CAUSES:
            raise ValueError("cause must be one of " + " | ".join(TRIAGE_CAUSES))
        ids = {c.get("id") for c in self.claims()}
        if claim_id not in ids:
            raise ValueError(f"no such claim: {claim_id}")
        rec = {"ts": _now(), "claim": claim_id, "cause": cause, "note": note}
        with (self.root / "triage.jsonl").open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
        self.heartbeat("triage", claim=claim_id, cause=cause)
        return rec

    def triage_entries(self) -> list:
        p = self.root / "triage.jsonl"
        if not p.exists():
            return []
        return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]

    def untriaged_failures(self) -> list:
        """Failed claims with no recorded cause. The deliverable may not be written while
        this is non-empty: a report that says a claim was refuted without saying whether
        the refutation was the mathematics, a threshold, a polarity or a helper is not
        reporting the result."""
        done = {e.get("claim") for e in self.triage_entries()}
        return [c.get("id") for c in self.claims()
                if c.get("status") == "failed" and c.get("id") not in done]

    def lit_entries(self) -> list:
        p = self.root / "literature.jsonl"
        if not p.exists():
            return []
        return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]

    def lit_for_phase(self, phase, require_claim=False) -> list:
        out = []
        for e in self.lit_entries():
            if e.get("phase") != phase:
                continue
            if require_claim and not e.get("claim"):
                continue
            out.append(e)
        return out

    # ------------------------------------------------------------------ phases
    def advance(self, to: str | None = None, reason: str = ""):
        cur = self.meta["phase"]
        if to is None:
            to = PHASES[min(PHASES.index(cur) + 1, len(PHASES) - 1)]
        self.meta["iteration"] += 1
        self.meta["phases_visited"] = self.meta.get("phases_visited", 0) + 1
        self.meta["phase"] = to
        self.meta["phase_attempts"][to] = self.meta["phase_attempts"].get(to, 0) + 1
        if reason:
            self.log_failure(phase=cur, kind="TRANSITION", what=f"{cur} -> {to}", why=reason)
        self._save()
        self.heartbeat("phase", transition=f"{cur}->{to}",
                       attempt=self.meta["phase_attempts"][to],
                       reason=reason or "-")
        return to

    def mark_phase(self, phase: str, note: str = ""):
        """Set the current phase WITHOUT touching iteration, attempts or budgets.

        Fixtures script a fixed plan instead of driving the phase machine, so
        without this the persisted phase keeps its initial value for the whole
        run and `run.json` misreports where the run actually is. That
        misreporting is not cosmetic: it is what made a live run look wedged in
        SCOPE while it was in fact several phases further along. See
        references/pitfalls.md, item 12.
        """
        assert phase in PHASES, phase
        self.meta["phase"] = phase
        self.meta["phases_visited"] = self.meta.get("phases_visited", 0) + 1
        self._save()
        self.heartbeat("phase", phase=phase, note=note or "-")
        return phase

    def reenter(self, phase: str, reason: str) -> bool:
        """Loop back to an earlier phase. Returns False when that phase is capped.

        The cap is the answer to the "non-termination / death spiral" failure
        mode of iterative-review architectures: the loop may not revisit the
        same phase forever.
        """
        cap = self.meta["budgets"]["max_phase_attempts"]
        used = self.meta["phase_attempts"].get(phase, 0)
        if used >= cap:
            self.meta["blocked_reentries"].append(
                {"ts": _now(), "blocked": phase, "attempts": used, "reason": reason})
            self._save()
            return False
        self.advance(to=phase, reason=reason)
        return True

    # ----------------------------------------------------------------- terminal
    def finish(self, state: str, reason: str):
        assert state in TERMINALS, state
        self.meta["terminal"] = state
        self.meta["terminal_reason"] = reason
        self.meta["phase"] = "DONE"
        self.meta["finished"] = _now()
        self._save()
        self.heartbeat("terminal", state=state, reason=reason,
                       elapsed_min=round(self.elapsed_min(), 2))
        return state

    def decide_terminal(self) -> tuple[str, str] | None:
        """Decide whether the loop must stop now, and in which state."""
        ex = self.budget_exhausted()
        if ex:
            return "EXHAUSTED", ex
        claims = [c for c in self.claims() if c.get("kind") != "context"]
        if not claims:
            return None
        verified = [c for c in claims if c.get("status") == "verified"]
        failed = [c for c in claims if c.get("status") == "failed"]
        open_ = [c for c in claims if c.get("status") == "open"]
        if open_:
            return None
        if verified and not failed and not self.unmet_gates():
            return "SOLVED", f"{len(verified)} assertion(s) passed every verification channel"
        if verified and not failed:
            # Everything the battery can check has passed, and the only thing
            # standing between this run and SOLVED is the link back to the question.
            # That is a terminal condition worth naming rather than a reason to keep
            # looping: burning the budget to report EXHAUSTED would be less
            # informative than saying plainly what is missing. It is also not an
            # early degradation -- the claims are not being written down as weaker
            # than they are; the run is refusing to claim it answered a question it
            # never connected its claims to.
            st = self.anchor_state()
            if set(self.unmet_gates()) <= {"G7"}:
                return "PARTIAL", (
                    f"{len(verified)} assertion(s) passed every verification channel, but "
                    f"the anchored success criterion was not discharged: {st['why']}")
        if verified and failed:
            return "PARTIAL", f"{len(verified)} passed, {len(failed)} refuted by counterexample"
        if failed and not verified:
            return "EXHAUSTED", "every candidate assertion was refuted; negative result report produced"
        return None

    # ---------------------------------------------------------------- reporting
    def summary(self) -> str:
        m = self.meta
        by = {}
        for c in self.claims():
            by[c.get("status", "open")] = by.get(c.get("status", "open"), 0) + 1
        return "\n".join([
            f"question      : {m['question']}",
            f"phase         : {m['phase']}   iteration {m['iteration']}   "
            f"phases visited {m.get('phases_visited', 0)}",
            f"terminal      : {m['terminal'] or '-'} {m['terminal_reason'] or ''}",
            f"budget left   : {self.budget_left()}",
            f"gates unmet   : {self.unmet_gates() or 'none'}",
            f"anchor        : {self.anchor_state()['why']}",
            f"claims        : {by or 'none'}",
            f"failures      : {len(self.failures())}",
            f"decisions     : {self.decisions_count()}",
        ])
