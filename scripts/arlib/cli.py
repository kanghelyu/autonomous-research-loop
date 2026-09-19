"""Command line interface: ``ar <command>``.

Every command is non-interactive. There is no prompt, no confirmation and no
question anywhere in this CLI, by design: the loop must never block on input.
"""
from __future__ import annotations

import argparse
import json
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
    print(json.dumps({k: rec[k] for k in ("artifact", "exit", "out", "out_sha", "duration_s")}, indent=2))
    if rec["exit"] != 0:
        print("stderr tail:\n" + rec["stderr_tail"], file=sys.stderr)
        return 1
    return 0


def cmd_add_claim(a) -> int:
    run = _run(a.run)
    claim = json.loads(pathlib.Path(a.json).read_text(encoding="utf-8"))
    if "script" in claim and not claim.get("artifact"):
        print("claim declares a script but no artifact id", file=sys.stderr)
        return 2
    run.add_claim(claim)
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
    """Set a gate flag. Without this a manual run can never satisfy G0..G6.

    Marking a gate true without evidence is the laziest move in the whole loop:
    it is how a run reaches SOLVED with nothing behind it. So `--ok true` requires
    `--evidence` naming the file or claim id that closes the gate. The evidence is
    stored and shown by `ar status`, so a gate that was waved through is visible.

    It also requires a recorded literature pass for the phase the gate closes. A
    phase gate closed with no prior literature sweep is a gate closed on
    assumption: the loop may have skipped the survey that would have shown the
    result was already known. VERIFY (G4) is the only gate with no literature
    pre-requisite, because it is a deterministic program, not a research phase.

    And it requires that the roles the plan asks for in that phase were actually
    recorded as dispatched (or explicitly declared inline/blocked). The engine can
    plan a fan-out but it cannot spawn, so the one shortcut it can still catch is a
    phase whose delegation was silently skipped -- the work done inline with no
    trace, and no gate the wiser. A dispatch entry of any result satisfies this;
    silence does not.

    G0 carries a fourth prerequisite: a written anchor. G0's own text is "the
    research question is precise and the success criterion is operational", which is
    a claim about a written object -- and there was no written object, so the gate was
    satisfied by asserting the gate. It now requires `anchor.json` to hold a
    non-empty sharpened question and criterion.

    G7 is derived from `anchor.json` and is refused here outright. Closing by hand
    the one gate that ties the certified claims back to the question would put it on
    the same footing as the gates it exists to audit.
    """
    run = _run(a.run)
    if a.gate in st.DERIVED_GATES:
        print(f"gate {a.gate} is derived from anchor.json and cannot be set by hand. "
              "Record the discharge with `ar anchor --run <DIR> --met --claims C1[,C2] "
              "--how \"...\"`; the engine re-reads it, and it is satisfied only when "
              "every claim it cites passed the battery.", file=sys.stderr)
        return 2
    if a.ok and not a.evidence:
        print("gate --ok true requires --evidence <file-or-claim-id that closes the gate>",
              file=sys.stderr)
        return 2
    if a.ok and a.gate == "G0":
        # G0 says "the research question is precise and the success criterion is
        # operational". That is a claim about a written object, and until v1.6.0
        # there was no written object: the criterion lived in the assumption ledger
        # and a sub-agent's reply, so G0 was satisfied by asserting G0.
        st_anchor = run.anchor_state()
        if not st_anchor["filled"]:
            print("gate G0 requires a written anchor: the sharpened question and the "
                  "operational success criterion. Record them with `ar anchor --run "
                  "<DIR> --sharpened \"...\" --criterion \"...\"`. G0 asserts that a "
                  "criterion exists; it cannot be closed on the strength of one that "
                  "was never written down.", file=sys.stderr)
            return 2
        if st_anchor["question_moved"]:
            print("gate G0: the anchored question no longer matches run.json's "
                  "question. The run is no longer answering the question it was "
                  "created with.", file=sys.stderr)
            return 2
    if a.ok:
        need = GATE_PHASE.get(a.gate)
        if need:
            require_claim = (a.gate == "G3")
            passes = run.lit_for_phase(need, require_claim=require_claim)
            if not passes:
                if require_claim:
                    msg = (f"gate {a.gate} requires a TARGETED literature pass for the core "
                           f"non-trivial proof/computation (EXECUTE phase, with --claim); "
                           f"record one first with `ar lit --phase EXECUTE --claim <id> "
                           f"--file review/<artifact>`")
                else:
                    msg = (f"gate {a.gate} requires a literature pass for the {need} phase; "
                           f"record one first with `ar lit --phase {need} "
                           f"--file review/<artifact>`")
                print(msg, file=sys.stderr)
                return 2
            missing = dp.unrecorded_roles(run, need)
            if missing:
                print(f"gate {a.gate} requires a recorded dispatch for the {need} "
                      f"role(s) the plan asks for: " + ", ".join(missing)
                      + ". Record each with `ar dispatch --run <DIR> --record --role <r>`; "
                        "if you did the work inline instead, say so with `--result inline "
                        "--note <why>`. A phase whose roles were neither dispatched nor "
                        "declared inline is a phase that skipped its delegation.",
                      file=sys.stderr)
                return 2
    run.set_gate(a.gate, a.ok, note=a.note or "", evidence=a.evidence or "")
    print(json.dumps(run.meta["gates"], indent=2))
    print(f"unmet: {run.unmet_gates() or 'none'}")
    return 0


#: Gate -> phase it closes. VERIFY (G4) has no literature pre-requisite: it is a
#: program, not a research phase. Every other phase gate requires a recorded
#: literature pass for that phase before it may be closed.
GATE_PHASE = {
    "G0": "SCOPE", "G1": "LITERATURE", "G2": "HYPOTHESIS", "G3": "EXECUTE",
    "G5": "REVIEW", "G6": "PAPER",
}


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
        print(f"\nanchor: {run.anchor_state()['why']}")
        print(f"gates unmet: {run.unmet_gates() or 'none'}")
        return 0

    if a.sharpened or a.criterion:
        try:
            rec = an.write(run, a.sharpened or "", a.criterion or "")
        except ValueError as exc:
            print(str(exc), file=sys.stderr)
            return 2
        run.heartbeat("anchor.write", result="done",
                      sharpened_sha=an._sha16(rec["sharpened"]))
        print(json.dumps(an.frozen_projection(rec), indent=2, ensure_ascii=False))
        print(f"\nstamp: {rec['sha16']}  (this is what the criteria freeze hashes)")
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
    rec = run.record_lit(a.phase, a.scope, a.question, a.file,
                         claim=a.claim, decision=a.decision)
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


def cmd_render(a) -> int:
    run = _run(a.run)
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


def cmd_finish(a) -> int:
    run = _run(a.run)
    term = run.decide_terminal()
    if not term:
        print("no terminal condition reached yet", file=sys.stderr)
        return 1
    run.finish(*term)
    print(run.summary())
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

    q = sub.add_parser("anchor",
                       help="what the run was asked: sharpen it, discharge it, or read it")
    q.add_argument("--run", required=True)
    q.add_argument("--sharpened", default="",
                   help="the precise restatement of the question (SCOPE; before any claim)")
    q.add_argument("--criterion", default="",
                   help="what must be exhibited for the run to claim success")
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
    return p


def main(argv=None) -> int:
    args = build().parse_args(argv)
    return args.fn(args)


if __name__ == "__main__":
    raise SystemExit(main())
