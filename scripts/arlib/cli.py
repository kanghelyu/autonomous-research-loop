"""Command line interface: ``ar <command>``.

Every command is non-interactive. There is no prompt, no confirmation and no
question anywhere in this CLI, by design: the loop must never block on input.
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import sys

from . import anchor as an
from . import dispatch as dp
from . import driver as drv
from . import exec as ex
from . import mathatlas_bridge as mb
from . import render as rd
from . import roundtrip as rt
from . import state as st
from . import verify as vf


def _run(path) -> st.Run:
    return st.Run(path).load()


def _record_tree(run) -> None:
    """Append discovery-tree nodes for whatever the last step just recorded.

    Called after `exec`, `dispatch --record` and `add-claim`, so `tree.jsonl` is the
    tree the engine wrote *as it ran* -- not a reconstruction. Best-effort by design:
    a node is a view of the logs, so a failure here must never abort a step that has
    already done its real work; but it is printed rather than swallowed, because a
    silently missing node is exactly what `ar replay tree --check` exists to find.
    """
    from . import tree as _tree
    try:
        _tree.record_tree(run.root)
    except Exception as exc:  # noqa: BLE001
        print(f"tree: could not record a node ({exc})", file=sys.stderr)


def cmd_init(a) -> int:
    run = st.Run.create(a.run, a.question, subject=a.subject,
                        budgets={"max_iterations": a.max_iterations,
                                 "wall_clock_min": a.budget_min})
    print(f"run created: {run.root}")
    print(run.summary())
    return 0


def cmd_status(a) -> int:
    run = _run(a.run)
    print(run.summary())
    ev = run.meta.get("gate_evidence") or {}
    if any(ev.values()):
        print("gate evidence:")
        for g, e in ev.items():
            if e:
                print(f"  {g}: {e}")
    hb = run.heartbeats()
    if hb:
        last = hb[-1]
        print(f"last beat     : {last['ts']} ({last['elapsed_min']}m) "
              f"{last['event']} {last.get('result', '')}".rstrip())
        print(f"beats written : {len(hb)}   (full log: progress.log, or `ar progress`)")
    else:
        print("last beat     : none recorded yet")
    print()
    print(vf.claims_report(run))
    return 0


def cmd_progress(a) -> int:
    """Print the heartbeat log -- the answer to 'is it working or wedged?'."""
    run = _run(a.run)
    hb = run.heartbeats()
    if not hb:
        print("no heartbeats recorded")
        return 1
    if a.json:
        print(json.dumps(hb, indent=2, ensure_ascii=False))
        return 0
    shown = hb[-a.tail:] if a.tail else hb
    if a.tail and len(hb) > a.tail:
        print(f"... {len(hb) - a.tail} earlier beat(s) omitted ...")
    for r in shown:
        extra = " ".join(f"{k}={v}" for k, v in r.items()
                         if k not in ("ts", "elapsed_min", "phase", "iteration", "event"))
        print(f"{r['ts']}  {r['elapsed_min']:>7.2f}m  {r['phase']:<10s} "
              f"{r['event']:<16s} {extra}".rstrip())
    return 0


def cmd_next(a) -> int:
    run = _run(a.run)
    p = drv.agent_next(run)
    print(p.read_text(encoding="utf-8"))
    return 0


def cmd_exec(a) -> int:
    run = _run(a.run)
    rec = ex.run_script(run, pathlib.Path(a.script), a.artifact, probe=a.probe)
    _record_tree(run)
    print(json.dumps({k: rec[k] for k in ("artifact", "exit", "out", "out_sha", "duration_s")}, indent=2))
    if rec["exit"] != 0:
        print("stderr tail:\n" + rec["stderr_tail"], file=sys.stderr)
        return 1
    return 0


def cmd_add_claim(a) -> int:
    """Register a claim.

    Refuses a claim whose own text asserts a proof while its declared kind is not
    `formal`. The refusal is here as well as in `ar verify` because this is where the
    decision is actually made: the author picks the kind, and a proof obligation
    routed to `numeric` gets verified on channels that cannot tell a theorem from a
    numerical instance of it. It happened for real -- 14 of 36 claims in one run,
    including the ones carrying the note's headline theorem, all `verified`, with all
    three Lean channels `SKIP`.
    """
    run = _run(a.run)
    claim = json.loads(pathlib.Path(a.json).read_text(encoding="utf-8"))
    if "script" in claim and not claim.get("artifact"):
        print("claim declares a script but no artifact id", file=sys.stderr)
        return 2
    from . import verify as _vf
    if claim.get("kind") not in ("formal", "context"):
        text = " ".join(str(claim.get(k) or "")
                        for k in ("statement", "comment", "latex"))
        m = _vf.PROOF_WORDS.search(text)
        if m:
            print(f"claim {claim.get('id')} reads as a proof assertion "
                  f"({m.group(0).strip()!r}) but is declared kind "
                  f"{claim.get('kind')!r}. Either register it as `kind: formal` with a "
                  f"`lean` block and let the formalizer write the proof, or reword the "
                  f"claim so it does not claim one -- a numerical instance of a "
                  f"theorem is not the theorem, and the numeric channels cannot tell "
                  f"the difference.", file=sys.stderr)
            return 2
    run.add_claim(claim)
    _record_tree(run)
    print(f"claim {claim.get('id')} registered")
    return 0


def cmd_roundtrip(a) -> int:
    run = _run(a.run)
    res = rt.record_roundtrip(run, a.claim, a.informal, a.verdict, a.differences)
    print(json.dumps(res, indent=2))
    return 0


def cmd_phase(a) -> int:
    """Advance the phase machine, in agent mode.

    The scripted fixtures walk the machine through `mark_phase` / `set_gate`, and
    there was no CLI for those, so every real run had to write its own wrapper --
    one such wrapper was found living in a *project* directory, with the comment
    "In agent mode there is no CLI for those, so this thin wrapper calls the same
    API". A wrapper in a project directory is lost to the next run, which is why
    this is now a subcommand.
    """
    run = _run(a.run)
    print(run.mark_phase(a.to, note=a.note or ""))
    return 0


def cmd_gate(a) -> int:
    """Close or mark a gate. Without this a manual run can never satisfy G0..G7.

    This command *reports* the prerequisites; it does not implement them. They live
    in `Run.check_gate_prerequisites`, because they used to live here and a real run
    then bypassed every one of them with a 23-line wrapper calling `set_gate`
    directly -- G0..G6 all true, no evidence, and no `literature.jsonl`,
    `dispatch.jsonl`, `criteria.freeze.json` or `anchor.json` on disk. A guard a
    caller can step around by importing the library is not a guard. Now the CLI is a
    thin caller: it catches `GateRefused` and prints the same refusal a script gets.

    The prerequisites, for reference, are that `--ok true` needs `--evidence` naming
    the file or claim that closes the gate; that the phase's literature pass is
    recorded (`ar lit`, and for G3 a *targeted* one with `--claim`); that every role
    the plan asks for in that phase is recorded as dispatched or explicitly declared
    inline (`ar dispatch --record`); and, for G0 alone, a written anchor. VERIFY (G4)
    needs none of the phase prerequisites: it is the battery, a program, and it
    dispatches nobody.

    G7 is derived from `anchor.json` and is refused outright. Closing by hand the one
    gate that ties the certified claims back to the question would put it on the same
    footing as the gates it exists to audit.
    """
    run = _run(a.run)
    try:
        run.set_gate(a.gate, a.ok, note=a.note or "", evidence=a.evidence or "")
    except st.GateRefused as exc:
        print(str(exc), file=sys.stderr)
        return 2
    print(json.dumps(run.meta["gates"], indent=2))
    print(f"unmet: {run.unmet_gates() or 'none'}")
    return 0


def cmd_anchor(a) -> int:
    """Write, discharge or inspect the run's anchor to its own question.

    Three modes, and the mode is inferred from the flags rather than named, because
    a mistyped mode on this command is a mistyped answer about what the run was for:

    * `--sharpened ... --criterion ...` fixes what the question was narrowed to and
      what would count as answering it. Refused once a claim exists: a criterion
      written after the claim set is a criterion fitted to what was proved.
    * `--met --claims C1[,C2] --how "..."` records which claims carry the criterion.
      This is a judgement, and it is written down so that it can be audited; the
      engine checks the part that is checkable, namely that every cited claim exists
      and passed the battery.
    * neither flag prints the anchor and its state.
    """
    run = _run(a.run)
    if getattr(a, "met", False):
        try:
            met = an.discharge(run, a.claims.split(",") if a.claims else [], a.how or "")
        except ValueError as exc:
            print(str(exc), file=sys.stderr)
            return 2
        run.heartbeat("anchor.discharge", result="done", claims=len(met["claims"]))
        print(json.dumps(met, indent=2, ensure_ascii=False))
        state_ = run.anchor_state()
        print(f"\nanchor: {state_['why']}")
        print(f"gates unmet: {run.unmet_gates() or 'none'}")
        if not state_["ok"]:
            # The record stands -- it is what the run is claiming -- but it does not
            # satisfy the criterion, and saying so with an exit code is the difference
            # between recording a discharge and certifying one.
            print("\nthe discharge is recorded, but it does not satisfy the criterion "
                  "above; G7 stays unmet and the run cannot reach SOLVED.",
                  file=sys.stderr)
            return 3
        return 0

    if a.sharpened or a.criterion or a.scope:
        try:
            rec = an.write(run, a.sharpened or "", a.criterion or "", a.scope or "")
        except ValueError as exc:
            print(str(exc), file=sys.stderr)
            return 2
        run.heartbeat("anchor.write", result="done",
                      sharpened_sha=an._sha16(rec["sharpened"]),
                      criterion_scope=rec["criterion_scope"])
        print(json.dumps(an.frozen_projection(rec), indent=2, ensure_ascii=False))
        print(f"\nstamp: {rec['sha16']}  (this is what the criteria freeze hashes)")
        print(f"the run is now held to {rec['criterion_scope']}-strength evidence: every "
              f"claim offered at discharge must reach that level, measured from the "
              f"channel verdicts rather than declared.")
        return 0

    cur = an.load(run)
    print(json.dumps(cur, indent=2, ensure_ascii=False))
    print(f"\nanchor: {run.anchor_state()['why']}")
    return 0


def cmd_lit(a) -> int:
    """Record a literature pass: a broad survey, or a targeted pass on one claim.

    The pass is the recorded fact that the loop did a literature sweep before a
    phase began. ``--file`` must already exist under the run directory, because a
    report is a claim about the literature, not evidence of having read it -- the
    same rule as the evidence gate. Without this ledger the "literature before
    every phase" rule is unenforceable; with it, `ar gate` refuses to close a
    phase gate that has no matching pass.

    The EXECUTE phase requires a *targeted* pass (``--claim <id>``): the initial
    LITERATURE sweep was broad and had no concrete sub-questions yet, so the core
    non-trivial proof or computation needs its own pass once it is known.
    """
    run = _run(a.run)
    fp = run.root / a.file
    if not fp.is_file():
        print(f"literature pass requires an artifact file that exists: "
              f"{a.file} not found under {run.root}", file=sys.stderr)
        return 2
    try:
        rec = run.record_lit(a.phase, a.scope, a.question, a.file,
                             claim=a.claim, decision=a.decision,
                             finding=a.finding, level=a.level)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    print(json.dumps(rec, indent=2, ensure_ascii=False))
    return 0


def cmd_decision(a) -> int:
    """Record an assumption instead of asking the user.

    This is the CLI face of the loop's first hard guarantee. A sub-agent cannot
    ask -- the harness removes the question tool -- so the ledger is the only
    outlet, and it needs to be one command rather than a hand-edited markdown file
    whose numbering is then wrong.
    """
    run = _run(a.run)
    entry = run.log_decision(a.question, a.assumption, a.risk)
    print(entry.strip())
    return 0


def cmd_dispatch(a) -> int:
    """Plan sub-agent dispatches, record one, or audit the criteria freeze.

    Nothing here executes a sub-agent: this CLI runs inside the orchestrator's
    turn, and the host agent is the thing that spawns. What the command does is
    make the delegation explicit and auditable -- the plan states how many
    sub-agents the phase deserves and hands over the delegation message, the
    ledger records who was dispatched, and the freeze check refuses a battery
    whose criteria moved after the fact.
    """
    run = _run(a.run)
    if a.freeze:
        print(json.dumps(dp.freeze(run), indent=2, ensure_ascii=False))
        return 0
    if a.check:
        t = dp.tamper_check(run)
        print(json.dumps(t, indent=2, ensure_ascii=False))
        return 0 if t["ok"] else 1
    if a.record:
        if not a.role:
            print("--record needs --role", file=sys.stderr)
            return 2
        print(json.dumps(dp.record(run, a.role, a.agent, a.result, a.note),
                         indent=2, ensure_ascii=False))
        return 0
    p = dp.plan(run)
    # The ledger summary goes INSIDE the JSON rather than after it. Appending it as
    # prose made the command's output unparseable the moment a ledger existed, so
    # every consumer that piped `ar dispatch` into a JSON reader broke on the first
    # run that had recorded a dispatch -- which is every run that has done anything.
    led = dp.ledger(run)
    p["ledger"] = {"entries": len(led),
                   "roles": sorted({r["role"] for r in led if r.get("role")}),
                   "blocked": dp.blocked_roles(run)}
    print(json.dumps(p, indent=2, ensure_ascii=False))
    return 0


def cmd_verify(a) -> int:
    run = _run(a.run)
    n = vf.run_battery(run, require_freeze=not a.no_require_freeze)
    print(json.dumps(n, indent=2))
    if n.get("refused"):
        print("\nREFUSED: " + n["refused"], file=sys.stderr)
        return 3
    print()
    print(vf.claims_report(run))
    return 0 if n.get("open", 0) == 0 else 1


def cmd_triage(a) -> int:
    """Classify why a claim failed: mathematics | threshold | polarity | helper.

    Required before `ar render` for every `failed` claim. The engine can produce the FAIL
    and cannot tell you which of the four it is -- the distinction is the whole difference
    between "the construction is wrong" and "the test that rejected it was wrong", and one
    real incident had a correct construction thrown away because a polarity error was read
    as mathematics.
    """
    run = _run(a.run)
    try:
        rec = run.record_triage(a.claim, a.cause, a.note or "")
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    print(json.dumps(rec, indent=2, ensure_ascii=False))
    left = run.untriaged_failures()
    print(f"untriaged failures remaining: {left or 'none'}")
    return 0


def cmd_render(a) -> int:
    run = _run(a.run)
    # The deliverable has to explain its own refutations. Refusing here rather than
    # warning is the same rule the rest of the engine uses: an obligation that is only
    # printed is an obligation that is skipped.
    untriaged = run.untriaged_failures()
    if untriaged:
        print(f"refusing to render: {len(untriaged)} failed claim(s) have no recorded "
              f"cause: {', '.join(untriaged)}. A report that says a claim was refuted "
              f"without saying whether the refutation was the mathematics, the "
              f"criterion's threshold, its polarity, or a helper is not reporting the "
              f"result. Record it with `ar triage --run DIR --claim <id> --cause "
              f"mathematics|threshold|polarity|helper --note \"...\"`.",
              file=sys.stderr)
        return 3
    written = []
    if run.meta.get("terminal") == "EXHAUSTED":
        written.append(rd.render_negative(run))
    written += [rd.render_html(run), rd.render_tex(run)]
    for p in written:
        print(p)

    # Same post-condition the fixtures enforce: the deliverable must state the
    # run's real outcome. Rendering a finished run before its terminal state was
    # set once produced a report announcing `Terminal state None`.
    term = run.meta.get("terminal")
    bad = []
    for p in written:
        c = drv.deliverable_check(run, p, term)
        if c["status"] == "FAIL":
            bad.append(c)
            print(f"POST-CONDITION FAILED: {c['file']}: {c['why']}", file=sys.stderr)
    return 1 if bad else 0


def cmd_run(a) -> int:
    """Run a canned fixture plan end to end, without any user interaction."""
    run = _run(a.run)
    out = drv.run_fixture(run, a.fixture)
    for line in out["log"]:
        print("  " + line)
    print()
    for c in out.get("deliverable_checks", []):
        print(f"  deliverable {c['status']:4s} {c['file']}: {c['why']}")
    print()
    print(run.summary())
    return 0 if all(c["status"] == "PASS" for c in out.get("deliverable_checks", [])) else 1


def _write_cycle_sidecars(run) -> None:
    """Leave the two files the next cycle's beta default and grid plan read.

    A finished cycle is the paper's *live cycle*, and its sidecars are what role 3 of the
    beta rule and `plan_grid` read out of history. Best-effort by the same discipline as
    `_record_tree`: the run has already reached its terminal state, so a failure here must
    not undo that -- but it is **printed** rather than swallowed, because a cycle that
    silently leaves no sidecar is a cycle the loop can never learn from, which is exactly
    the state this wiring exists to leave behind.
    """
    from . import replay as _replay
    try:
        out = _replay.write_cycle_sidecars(run.root)
        man = out["manifest"]
        print(f"cycle sidecars: {os.path.basename(out['sweep_path'])} + "
              f"{os.path.basename(out['manifest_path'])}")
        print(f"  cycle: best={man['live_best']} cells={man['cells']} "
              f"attempts={man['attempts']} opened=({man['opened_width']},"
              f"{man['opened_depth']}) sweep_non_degenerate="
              f"{man.get('sweep_non_degenerate')}")
        if man.get("evidence_absent"):
            print(f"  evidence absent (not guessed): {', '.join(man['evidence_absent'])}")
        nxt = _replay.next_cycle_plan(_replay.T.corpus_root_for(run.root))
        db, plan = nxt["default_beta"], nxt["plan"]
        print(f"  next cycle: beta={db['beta']} (rule {db['rule']}: {db['action']}) -- "
              f"{db['reason']}")
        print(f"  next cycle: grid branch_count={plan['branch_count']} "
              f"refine_count={plan['refine_count']} rule={plan['rule']} "
              f"in_support={plan['in_support']} -- {plan['reason']}")
        print(f"  cycles recorded so far: {nxt['cycles_recorded']}")
    except Exception as exc:  # noqa: BLE001
        import traceback
        # The traceback goes out with the message. A one-line "could not write them (X)"
        # forces whoever reads it to guess where X came from -- which is exactly what
        # happened the first time this branch fired, and the guess was wrong.
        print(f"cycle sidecars: could not write them ({type(exc).__name__}: {exc})",
              file=sys.stderr)
        print("  " + "".join(traceback.format_exc(limit=6)).replace("\n", "\n  ").rstrip(),
              file=sys.stderr)


def cmd_finish(a) -> int:
    run = _run(a.run)
    term = run.decide_terminal()
    if not term:
        print("no terminal condition reached yet", file=sys.stderr)
        return 1
    run.finish(*term)
    print(run.summary())
    # A finished cycle leaves the two sidecars the NEXT cycle's beta default and grid plan
    # read. Written after the terminal state is durable, never before it.
    _write_cycle_sidecars(run)
    return 0


def build() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="ar", description="autonomous research loop")
    sub = p.add_subparsers(dest="cmd", required=True)

    q = sub.add_parser("init", help="create a run")
    q.add_argument("--run", required=True)
    q.add_argument("--question", required=True)
    q.add_argument("--subject", default="mathematical physics")
    q.add_argument("--max-iterations", type=int, default=st.DEFAULTS["max_iterations"])
    q.add_argument("--budget-min", type=float, default=st.DEFAULTS["wall_clock_min"])
    q.set_defaults(fn=cmd_init)

    q = sub.add_parser("status", help="show run state")
    q.add_argument("--run", required=True)
    q.set_defaults(fn=cmd_status)

    q = sub.add_parser("progress", help="print the heartbeat log")
    q.add_argument("--run", required=True)
    q.add_argument("--tail", type=int, default=0,
                   help="show only the last N beats (0 = all)")
    q.add_argument("--json", action="store_true")
    q.set_defaults(fn=cmd_progress)

    q = sub.add_parser("next", help="emit the instruction for the current phase")
    q.add_argument("--run", required=True)
    q.set_defaults(fn=cmd_next)

    q = sub.add_parser("exec", help="run a script and record provenance")
    q.add_argument("--run", required=True)
    q.add_argument("--script", required=True)
    q.add_argument("--artifact", required=True)
    q.add_argument("--probe", action="store_true")
    q.set_defaults(fn=cmd_exec)

    q = sub.add_parser("add-claim", help="register a claim from a JSON file")
    q.add_argument("--run", required=True)
    q.add_argument("--json", required=True)
    q.set_defaults(fn=cmd_add_claim)

    q = sub.add_parser("roundtrip", help="record a back-translation verdict")
    q.add_argument("--run", required=True)
    q.add_argument("--claim", required=True)
    q.add_argument("--informal", required=True)
    q.add_argument("--verdict", required=True, choices=["match", "mismatch"])
    q.add_argument("--differences", nargs="*", default=[])
    q.set_defaults(fn=cmd_roundtrip)

    q = sub.add_parser("phase", help="advance the phase machine (agent mode)")
    q.add_argument("--run", required=True)
    q.add_argument("--to", required=True, choices=list(st.PHASES))
    q.add_argument("--note", default="")
    q.set_defaults(fn=cmd_phase)

    q = sub.add_parser("gate", help="set a gate flag (agent mode)")
    q.add_argument("--run", required=True)
    q.add_argument("--gate", required=True, choices=list(st.GATES))
    q.add_argument("--ok", type=lambda v: v.lower() in ("1", "true", "yes"),
                   required=True, metavar="BOOL")
    q.add_argument("--evidence", default="",
                   help="file or claim id that closes the gate; required with --ok true")
    q.add_argument("--note", default="")
    q.set_defaults(fn=cmd_gate)

    q = sub.add_parser("decision", help="record an assumption instead of asking")
    q.add_argument("--run", required=True)
    q.add_argument("--question", required=True)
    q.add_argument("--assumption", required=True)
    q.add_argument("--risk", required=True)
    q.set_defaults(fn=cmd_decision)

    q = sub.add_parser("triage", help="classify why a claim failed (required before render)")
    q.add_argument("--run", required=True)
    q.add_argument("--claim", required=True)
    q.add_argument("--cause", required=True,
                   choices=list(st.TRIAGE_CAUSES),
                   help="mathematics | threshold | polarity | helper")
    q.add_argument("--note", default="")
    q.set_defaults(fn=cmd_triage)

    q = sub.add_parser("anchor",
                       help="what the run was asked: sharpen it, discharge it, or read it")
    q.add_argument("--run", required=True)
    q.add_argument("--sharpened", default="",
                   help="the precise restatement of the question (SCOPE; before any claim)")
    q.add_argument("--criterion", default="",
                   help="what must be exhibited for the run to claim success")
    q.add_argument("--scope", default="",
                   choices=[""] + [s for s in vf.SCOPE_ORDER if s != "none"],
                   help="strength of evidence the criterion demands; required with "
                        "--criterion. kernel = all three Lean channels pass on the "
                        "statement | symbolic = an identity or limit decided over the "
                        "declared domain | finite = a finite grid was computed. The "
                        "engine measures each claim's scope from the channel verdicts "
                        "and refuses a discharge that does not reach this level.")
    q.add_argument("--met", action="store_true",
                   help="record which claims discharge the criterion (closes G7)")
    q.add_argument("--claims", default="",
                   help="comma-separated claim ids that carry the criterion, with --met")
    q.add_argument("--how", default="",
                   help="one sentence on how those claims discharge it, with --met")
    q.set_defaults(fn=cmd_anchor)

    q = sub.add_parser("lit", help="record a literature pass (broad survey or targeted)")
    q.add_argument("--run", required=True)
    q.add_argument("--phase", required=True, choices=list(st.PHASES),
                   help="phase this pass serves (SCOPE/LITERATURE/HYPOTHESIS/EXECUTE/REVIEW/PAPER)")
    q.add_argument("--scope", required=True,
                   help="broad survey, or 'core proof of <id>' for a targeted EXECUTE pass")
    q.add_argument("--question", required=True,
                   help="the specific sub-question this pass answers")
    q.add_argument("--file", required=True,
                   help="artifact under review/ the pass wrote (must exist on disk)")
    q.add_argument("--claim", default=None,
                   help="claim id this targeted pass covers (required for the EXECUTE gate)")
    q.add_argument("--decision", default=None,
                   help="novelty vs verification track decision (LITERATURE pass)")
    q.add_argument("--finding", default="positive",
                   choices=["positive", "negative", "inconclusive"],
                   help="what the pass concluded. A `negative` finding ('nothing "
                        "exists' / 'no precedent') requires --level body or deeper: "
                        "an abstract can omit the very theorem a novelty verdict "
                        "rests on (arXiv:1312.0624)")
    q.add_argument("--level", default="",
                   choices=[""] + list(st.LIT_LEVELS),
                   help="how deep the pass actually read: abstract | body | section | "
                        "verbatim. Required at body or deeper when --finding negative")
    q.set_defaults(fn=cmd_lit)

    q = sub.add_parser("dispatch", help="plan, record or audit sub-agent dispatches")
    q.add_argument("--run", required=True)
    q.add_argument("--freeze", action="store_true",
                   help="hash the verification criteria; after this a change refuses the battery")
    q.add_argument("--check", action="store_true",
                   help="report whether any criterion moved since the freeze")
    q.add_argument("--record", action="store_true", help="append one dispatch to the ledger")
    q.add_argument("--role", default="", help="role name, required with --record")
    q.add_argument("--agent", default=None, help="the sub-agent instance name, if it has one")
    q.add_argument("--result", default="dispatched")
    q.add_argument("--note", default=None)
    q.set_defaults(fn=cmd_dispatch)

    q = sub.add_parser("verify", help="run the verification battery")
    q.add_argument("--run", required=True)
    q.add_argument("--no-require-freeze", action="store_true",
                   help="allow verifying without a criteria freeze (fixtures only)")
    q.set_defaults(fn=cmd_verify)

    q = sub.add_parser("render", help="write the deliverable")
    q.add_argument("--run", required=True)
    q.set_defaults(fn=cmd_render)

    q = sub.add_parser("run", help="execute a canned fixture plan")
    q.add_argument("--run", required=True)
    q.add_argument("--fixture", default="solved", choices=sorted(drv.FIXTURES))
    q.set_defaults(fn=cmd_run)

    q = sub.add_parser("finish", help="close the run at its terminal state")
    q.add_argument("--run", required=True)
    q.set_defaults(fn=cmd_finish)

    # The MathAtlas bridge is deliberately a sibling of the run commands rather
    # than a phase inside one: it is offline, read-only, and contributes to no
    # claim verdict, so it must not be reachable from the battery.
    mb.add_parser(sub)

    # `replay` scores a candidate exploration policy on a run's *recorded* tree --
    # no execution, no re-evaluation. It is the decision the Dream-RSI port changes:
    # which outstanding obligations to execute next, how many at once, when to stop.
    # Everything it prints is exact arithmetic; the pool-bias line is printed with
    # every comparison, because a replay score cannot see a branch nobody recorded.
    q = sub.add_parser("replay", add_help=False,
                       help="score an exploration policy on recorded history")
    q.add_argument("rest", nargs=argparse.REMAINDER)
    q.set_defaults(fn=cmd_replay)
    return p


def cmd_replay(a) -> int:
    """Delegate to `scripts/replay.py`, the one source of the replay CLI.

    Loaded by path rather than imported: `scripts/replay.py` is a script beside the
    package, not a module inside it, and importing it by name would collide with
    `arlib.replay`. Loading it from its file keeps one implementation.
    """
    import importlib.util
    p = pathlib.Path(__file__).resolve().parent.parent / "replay.py"
    spec = importlib.util.spec_from_file_location("ar_replay_cli", p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.main(list(getattr(a, "rest", []) or []))


def main(argv=None) -> int:
    args = build().parse_args(argv)
    return args.fn(args)


if __name__ == "__main__":
    raise SystemExit(main())
