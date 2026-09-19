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
#: audit. `cli.cmd_gate` refuses it for that reason.
DERIVED_GATES = ("G7",)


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
                  "dispatch.jsonl", "literature.jsonl", "progress.log"):
            (run.root / f).write_text("", encoding="utf-8")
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
    def set_gate(self, gate: str, ok: bool, note: str = "", evidence: str | None = None):
        if gate in DERIVED_GATES:
            raise ValueError(
                f"{gate} is derived from anchor.json and cannot be set by hand: "
                "record the discharge with `ar anchor --met --claims ... --how ...` "
                "and let the engine re-read it. A gate whose value is a judgement "
                "about the run's own relevance must not be closable by the part of "
                "the run it audits.")
        self.meta["gates"][gate] = bool(ok)
        if ok:
            self.meta.setdefault("gate_evidence", {})[gate] = evidence or ""
        if note and not ok:
            self.log_failure(phase=self.meta["phase"], kind="GATE", what=gate, why=note)
        self._save()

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
        suffix = " ".join(f"{k}={v}" for k, v in fields.items())
        print(f"[ar {rec['elapsed_min']:>7.2f}m {rec['phase']:<10s}] {event}"
              + (f"  {suffix}" if suffix else ""), flush=True)
        return rec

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
    def record_lit(self, phase, scope, question, file, claim=None, decision=None):
        """Append a literature pass to ``literature.jsonl`` and emit a heartbeat.

        A pass is the recorded fact that, before a phase began, the loop did a
        literature sweep and wrote an artifact under ``review/``. The artifact
        file must already exist on disk: a report is a claim about the
        literature, not evidence of having read it.
        """
        rec = {"ts": _now(), "phase": phase, "scope": scope,
               "question": question, "file": file, "claim": claim,
               "decision": decision}
        with (self.root / "literature.jsonl").open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
        self.heartbeat("literature", phase=phase, scope=scope,
                       claim=claim or "-", file=file)
        return rec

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
