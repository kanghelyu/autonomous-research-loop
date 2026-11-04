"""Orchestrator -> sub-agent dispatch.

`arlib/__init__` states the engine's split of responsibility: *reasoning*
(propose, derive, formalize, write) belongs to an LLM, and *judgement* (did it
work, is it real, may it ship) belongs to this package. This module adds the
other half of that split. Reasoning is done by **several** agents with separate
context windows, and the orchestrator -- the host agent sitting in the main
conversation -- admits useful ready tasks, delegates and records actual work.
Unavailable delegation is recorded honestly rather than retried indefinitely.

Three things live here.

``ROLES``
    The role table. Which phase dispatches which role, what the role may write,
    what it must return, and what it may never touch. A role that could write a
    verdict would collapse the reasoning/judgement split, so no role can.

``plan(run)``
    The dispatch plan for the current phase: how many sub-agents, which roles,
    and the delegation message for each. Effort is scaled to the phase's actual
    size rather than fixed, because the dominant observed failure of multi-agent
    systems is not under-delegation but over-delegation (see
    ``references/dispatch.md``).

``freeze(run)`` / ``tamper_check(run)``
    The criteria freeze. A sub-agent must not relax a verification criterion to
    make a check pass, and a sub-agent's own report cannot be trusted to say
    whether it did. So the criteria are hashed at freeze time, and ``ar verify``
    refuses to produce verdicts once they have changed.

Why the freeze hashes the criteria and not the claims file
----------------------------------------------------------
``claims.jsonl`` is rewritten by every battery run, because the battery writes
verdicts back into it. Hashing the file would fire on every legitimate run and
would be ignored within a day. What must not change is the *projection* of each
claim that says what is checked -- the columns, the closed form, the declared
domain, the limits, the counterexample search, the Lean statement and its
anchors. That projection is what is hashed, together with the engine modules
that implement the criteria.
"""
from __future__ import annotations

import hashlib
import json
import math
import os
import pathlib
import re

# --------------------------------------------------------------------- roles

#: The claim fields that define *what is checked*. Everything else in a claim
#: record is a result, a comment, or a gap, and is allowed to change.
CRITERIA_FIELDS = (
    "kind", "script", "artifact",
    # `statement` and `latex` are here because a criterion is two things at once:
    # what is checked, and what it is claimed to establish. Freezing only the
    # machine-checked fields left the second half open -- a numeric claim's prose
    # could be reworded after the freeze without moving a single hashed byte, so a
    # check that established one thing could be described as establishing another.
    "statement", "latex",
    "columns", "params", "sympy", "limits",
    "counterexample_search",
    "lean",
)

#: Engine modules that implement the criteria. Changing one of these changes
#: what every check means, which is exactly what a freeze must notice.
FROZEN_ENGINE = ("verify.py", "symbolic.py", "roundtrip.py", "lean.py")

#: Roles. `phase` is the phase that dispatches the role; `count` is the default
#: fan-out; `writes` is the only part of the run tree the role may write;
#: `never` is what it may not touch at any price.
ROLES = {
    "arl-scoper": {
        "phase": "SCOPE",
        "count": 1,
        "purpose": "turn the user's question verbatim into a precise question with an "
                   "operational success criterion, and enumerate the failure modes that "
                   "would make a 'yes' meaningless",
        "writes": ["workstreams/", "anchor.json"],
        "returns": "the sharpened question, the success criterion, the anchor stamp, and "
                   "the assumptions taken instead of asking",
        "never": ["claims.jsonl", "artifacts/", "any verdict"],
        "max_turns": 20,
        "note": "the criterion is not a paragraph in your reply, it is an artifact: write "
                "it with `ar anchor --run <RUN> --sharpened \"...\" --criterion \"...\" "
                "--scope kernel|symbolic|finite`. The scope is what strength of evidence "
                "would count and the engine measures each claim against it: `finite` for a "
                "genuinely finite question, `symbolic` for an identity decided over a "
                "declared domain, `kernel` for anything you would quantify over. "
                "The run's verbatim question is already in that file -- do not retype it. "
                "The write is REFUSED once a claim exists, so it must happen before the "
                "claim set, or the criterion can be shaped to fit what was proved. G0 "
                "cannot be closed without it.",
    },
    "arl-literature": {
        "phase": ("LITERATURE", "EXECUTE"),
        "count": 3,
        "purpose": "establish prior art for one independent sub-question (LITERATURE) "
                   "or a targeted pass on the core non-trivial proof/computation of one "
                   "claim (EXECUTE), and decide novelty versus verification track",
        "writes": ["review/"],
        "returns": "for each source: what it proves, its exact hypotheses, and whether "
                   "it subsumes the run's target; for an EXECUTE pass, the techniques and "
                   "lemmas a proof of this claim would lean on, with citations",
        "never": ["claims.jsonl", "any verdict"],
        "max_turns": 30,
        "note": "one sub-agent per independent sub-question in LITERATURE; in EXECUTE "
                "one targeted pass per core non-trivial claim, dispatched before the "
                "builder/formalizer for that claim. The initial LITERATURE sweep is broad "
                "and has no concrete sub-questions yet, so the core proof needs its own "
                "pass once it is known. Write the pass with `ar lit --phase EXECUTE "
                "--claim <id> --file review/<f>`; the EXECUTE gate will not close without it.",
    },
    "arl-hypothesist": {
        "phase": "HYPOTHESIS",
        "count": 1,
        "purpose": "turn the scoped question into falsifiable claims, each with a "
                   "verification plan and a declared domain, and with a `kind` that "
                   "matches what the claim's own words assert",
        "writes": ["workstreams/"],
        "returns": "one claim JSON per line of work, each with its closed form or its "
                   "Lean statement, and its counterexample search specified",
        "never": ["artifacts/", "any verdict",
                  "declare a claim `numeric` or `identity` while its text claims a proof"],
        "max_turns": 30,
        "note": "`kind` is a commitment about how the claim is checked, not a label: a "
                "claim whose text says theorem / is proved / the proof / formalized / "
                "closes the obligation must be `kind: formal` with a `lean` block, or "
                "be reworded. `ar add-claim` refuses the mismatch at registration and "
                "`ar verify` refuses the battery over it, because 14 of 36 claims in "
                "one run read as theorems while declared `numeric`, all three Lean "
                "channels SKIPped, and a numerical instance was counted as a verified "
                "theorem.",
    },
    "arl-artifact-builder": {
        "phase": "EXECUTE",
        "count": "per_claim",
        "purpose": "write and run the numeric script that produces one "
                   "claim's numbers, through the provenance layer",
        "writes": ["artifacts/scripts/", "artifacts/out/"],
        "returns": "the artifact id, the script path, the output hash, and the exit "
                   "code -- never a bare number",
        "never": ["claims.jsonl", "run.json", "the engine", "any verdict"],
        "max_turns": 60,
        "note": "every number must come from `ar exec`; hardcode_scan is a heuristic "
                "fabrication diagnostic, not a provenance guarantee. A number quoted "
                "in the reply without reproducible source-bound evidence is not evidence",
    },
    "arl-formalizer": {
        "phase": "EXECUTE",
        "count": "per_formal_claim",
        "purpose": "write the Lean statement and its proof, iterating against the Lean "
                   "language server -- retrieval, compilation, parallel tactic trials "
                   "-- without weakening the statement",
        "writes": ["lean/"],
        "returns": "the file path, the theorem name, the pinned statement, the "
                   "lean_verify result, the retrieval provenance for the non-obvious "
                   "lemma names, and the failed strategies tried",
        "never": ["write Lean without a retrieval call or a compiler diagnostic behind "
                  "every lemma name",
                  "weaken the statement to make it compile", "sorry", "a custom axiom",
                  "Mathlib or third-party imports, including through wrappers",
                  "hide an unproved conclusion in hypotheses, instances or structure fields",
                  "native_decide or another compiler-trusting proof shortcut",
                  "claims.jsonl", "any verdict"],
        "max_turns": 80,
        "note": "read references/evidence-rules.md: start only from the pinned Lean "
                "toolchain's bundled libraries. Require complete end-to-end formalisation "
                "of the original target with no unproved extra premises; conditional "
                "theorems and checked fragments cannot count as completion. Prove missing dependencies, audit the "
                "complete actual import closure and per-declaration axiom sets, and retain "
                "unclosed obligations as OPEN/PARTIAL. Legacy channel PASS alone does not "
                "meet this contract. Inspect the tools actually available. Prefer a warm Lean LSP for "
                "retrieval, goal/diagnostic feedback and parallel tactic trials when "
                "supported. Local source search plus bounded `lake env lean` feedback "
                "is valid when LSP is unavailable; independent milestone compiles may "
                "run in the jointly budgeted pool. Keep failed-strategy memory. Bind "
                "the named theorem to compiler diagnostics, per-declaration axiom "
                "evidence and a prose-fidelity review; an exit code alone is not proof.",
    },
    "arl-adversary": {
        "phase": "REVIEW",
        "count": 1,
        "purpose": "build an independent counterexample search, with at least one "
                   "teeth test that must fire, and try to refute the claims",
        "writes": ["artifacts/scripts/", "artifacts/out/", "review/"],
        "returns": "the search scope, the teeth test and whether it fired, and the "
                   "first counterexample if one exists",
        "never": ["be the agent that built the artifact under attack",
                  "claims.jsonl", "any verdict"],
        "max_turns": 60,
        "independence": "MUST NOT be the same agent instance as the builder of the "
                        "artifact it attacks; a search written by the author of the "
                        "claim is not an independent search",
    },
    "arl-scope-keeper": {
        "phase": "REVIEW",
        "count": 1,
        "purpose": "ask two questions about the round that just happened: does it "
                   "advance the gate that is actually unmet, and does the claim set "
                   "still answer the question the run anchored itself to?",
        "writes": ["review/"],
        "returns": "a verdict of on-target / off-target with the evidence, a drift line "
                   "naming any claim no longer on the criterion's path, and the "
                   "contradictions found between the deliverable and the ledger",
        "never": ["claims.jsonl", "any verdict on a claim"],
        "max_turns": 25,
        "note": "this role exists because the failure it detects is invisible from "
                "inside the round: a run can pass every gate while working on the "
                "wrong lemma. It is the cheapest role and the one that has caught "
                "the most; use an independent nonproducer context. Read "
                "`anchor.json` as well as `run.json`: the mechanism the rest of the "
                "engine cannot provide is a reader who compares the claims against the "
                "criterion, and say so explicitly when the criterion looks narrowed to "
                "fit what the existing claims happen to show.",
    },
    "arl-writer": {
        "phase": "PAPER",
        "count": 1,
        "purpose": "render the deliverable from the claim ledger, with the anchored "
                   "criterion, the open problems and the assumption ledger as mandatory "
                   "sections",
        "writes": ["paper/"],
        "returns": "the deliverable paths, the terminal state they state, and the "
                   "anchored criterion copied from anchor.json",
        "never": ["claims.jsonl", "state a result more strongly than its verdict",
                  "omit the Lean coverage",
                  "write the anchor discharge (that is the orchestrator's, not the "
                  "renderer's)",
                  "any verdict"],
        "max_turns": 40,
        "note": "the deliverable must print the anchored criterion and the claims "
                "offered as its discharge, verbatim from anchor.json. No mechanism can "
                "check that those claims imply the criterion, so the only thing that "
                "makes the step auditable is that the reader can see both side by side.",
    },
}

#: Phases that dispatch nobody. VERIFY is a CLI run, deliberately: an LLM that
#: could judge would be an LLM that could be persuaded.
NO_DISPATCH = {
    "VERIFY": "the battery is `ar verify`, a deterministic program; no sub-agent may "
              "produce a verdict",
    "DONE": "terminal",
}

#: Compatibility ceiling on each role's requested inventory, NOT live host capacity.
DEFAULT_MAX_SUBAGENTS = 6


def max_subagents() -> int:
    try:
        return max(1, int(os.environ.get("AR_MAX_SUBAGENTS", DEFAULT_MAX_SUBAGENTS)))
    except ValueError:
        return DEFAULT_MAX_SUBAGENTS


def roles_for_phase(phase: str) -> list:
    """The role names ``plan()`` dispatches for this phase.

    Empty for a phase in ``NO_DISPATCH``. This exists as a function rather than a
    literal at each call site so that the delegation gate requires *exactly* what
    the plan asks for: two hand-maintained copies of the same list drift, and the
    one that drifts is always the one the gate reads.

    ``arl-literature`` is intentionally included here (it really is planned for
    both LITERATURE and EXECUTE); it is excluded by the gate instead, in
    ``unrecorded_roles``, because its work is already certified by the stronger
    literature ledger.
    """
    if phase in NO_DISPATCH:
        return []
    out = []
    for name, r in ROLES.items():
        rp = r["phase"]
        if isinstance(rp, (list, tuple)):
            if phase in rp:
                out.append(name)
        elif rp == phase:
            out.append(name)
    return sorted(out)


# ---------------------------------------------------------------------- plan

def _claim_count(run) -> int:
    try:
        return len(run.claims())
    except Exception:
        return 0


def plan(run) -> dict:
    """The dispatch plan for the current phase.

    Effort is scaled, not fixed. The rule of thumb is the one in
    ``references/dispatch.md``: one agent for a single fact, a handful for
    independent sub-questions, more only when the work genuinely divides.

    The plan reads the ledger, because a plan that does not is a plan that gets
    re-issued forever. Spawning can fail for reasons that have nothing to do with
    the work -- a rate limit, a missing runner, a sandbox that forbids it -- and a
    role whose last dispatch came back ``blocked`` must be reported as blocked with
    the inline fallback spelled out, rather than handed back as though nothing had
    happened. The observed failure: a rate-limited runner plus a ledger-blind plan
    is an infinite loop that burns the wall-clock budget without producing a line.
    """
    phase = (run.meta or {}).get("phase", "SCOPE")
    if phase in NO_DISPATCH:
        return {"phase": phase, "dispatch": [], "why": NO_DISPATCH[phase]}

    try:
        claim_rows = run.claims()
    except Exception:
        claim_rows = []
    claims = len(claim_rows)
    cap = max_subagents()

    # The most recent ledger entry per role decides whether that role is blocked.
    last = last_by_role(run)

    out = []
    for name, r in ROLES.items():
        rp = r["phase"]
        if isinstance(rp, (list, tuple)):
            if phase not in rp:
                continue
        elif rp != phase:
            continue
        count = r["count"]
        if count == "per_claim":
            count = min(cap, sum(c.get("kind") != "formal" for c in claim_rows))
        elif count == "per_formal_claim":
            count = min(cap, sum(c.get("kind") == "formal" for c in claim_rows))
        else:
            count = min(cap, int(count))
        prev = last.get(name) or {}
        blocked = prev.get("result") == "blocked"
        entry = {
            "role": name,
            "count": count,
            "purpose": r["purpose"],
            "writes": r["writes"],
            "returns": r["returns"],
            "never": r["never"],
            "max_turns": r["max_turns"],
            "independence": r.get("independence"),
            "note": r.get("note"),
            "delegation": delegation_message(run, name, count),
        }
        if blocked:
            entry["blocked"] = True
            entry["blocked_note"] = prev.get("note")
            entry["fallback"] = (
                "Do the role's work inline, in this context, and record it with "
                f"`--record --role {name} --result inline --note <why>`. Do not "
                "re-issue the same dispatch: a plan that ignores a blocked dispatch "
                "loops until the wall-clock budget is gone.")
        out.append(entry)
    return {
        "phase": phase,
        "dispatch": out,
        "claims_registered": claims,
        "cap": cap,
        "cap_scope": "per-role request ceiling, not aggregate live-agent capacity",
        "total_requested": sum(entry["count"] for entry in out),
        "host_capacity": "unknown until the coordinator observes the active host",
        "launches": [],
        "results_vocabulary": ["dispatched", "blocked", "inline", "done"],
        "why": ("requested role inventory for this run's phase; this command launches "
                "nothing. Bind concrete ready tasks and admit their aggregate against "
                "actual host capacity and joint local budgets. Refill on completion; "
                "a role ledger records decisions, not measured concurrency. Record "
                "zero-task roles honestly without launching dummy workers."),
    }


def _wrap(text: str, width: int) -> list:
    """Wrap a role note to ``width`` columns, preserving its paragraph breaks.

    A note that only ever reached `ar dispatch --json` was a note no delegate ever
    read: the delegation message is the whole brief, and a constraint that is absent
    from it is a constraint the delegate does not have.
    """
    import textwrap
    out: list = []
    for para in text.splitlines():
        if not para.strip():
            out.append("")
        else:
            out.extend(textwrap.wrap(para, width=width) or [""])
    return out


def _task_envelope(run, role: str, task: dict | None) -> list[str]:
    """Render a host-bound brief or an explicitly unbound template.

    Validation checks scheduling fields, not mathematical acceptance or actual
    host leases. Those remain the coordinator's source-bound responsibility.
    This function never launches work, reserves resources or changes run state.
    """
    if task is None:
        return [
            "UNBOUND TASK TEMPLATE -- NOT A LAUNCH RECEIPT",
            "  Before spawning, call delegation_message(..., task=<bound envelope>) "
            "or complete and validate this envelope in the active host.",
            "  Required: goal_id, node_id, task_id, claim_ids, agent_instance, return_to;",
            "  readiness READY|CONDITIONAL; prerequisites with status/receipt_id/sha256;",
            "  input_pins with path/sha256; owned_paths; timeout_s;",
            "  host_capacity with observed limit/source/tools; resources with "
            "cpu_threads/memory_gib/agent_slots. GPU work also needs compute_route "
            "GPU_PILOT|GPU_READY and resources.gpu with device_uuid, lease_id, "
            "vram_gib, headroom_gib, backend, dtype and batch_size.",
            "  Trae capacity is unknown until observed in Trae. Another client's cap "
            "and this engine's per-role request ceiling are not Trae capacity.",
        ]
    if not isinstance(task, dict):
        raise ValueError("task envelope must be an object")
    required = ("goal_id", "node_id", "task_id", "claim_ids", "agent_instance",
                "return_to", "readiness", "prerequisites", "input_pins",
                "owned_paths", "host_capacity", "resources", "timeout_s")
    missing = [key for key in required if key not in task]
    if missing:
        raise ValueError("unbound task envelope: missing " + ", ".join(missing))
    for key in ("goal_id", "node_id", "task_id", "agent_instance", "return_to"):
        if not isinstance(task[key], str) or not task[key].strip():
            raise ValueError(f"task envelope requires a concrete {key}")
    if task["readiness"] not in ("READY", "CONDITIONAL"):
        raise ValueError("only READY or explicitly CONDITIONAL tasks may be bound")
    for key in ("claim_ids", "prerequisites", "input_pins", "owned_paths"):
        if not isinstance(task[key], list):
            raise ValueError(f"task envelope {key} must be a list")
    if any(not isinstance(cid, str) or not cid.strip() for cid in task["claim_ids"]):
        raise ValueError("claim_ids must contain concrete identifiers")
    if role in ("arl-artifact-builder", "arl-formalizer"):
        if len(task["claim_ids"]) != 1:
            raise ValueError("a producer envelope must bind exactly one claim")
        claims = {claim.get("id"): claim for claim in run.claims()}
        claim = claims.get(task["claim_ids"][0])
        if claim is None:
            raise ValueError("producer claim is not registered in this run")
        if (claim.get("kind") == "formal") != (role == "arl-formalizer"):
            raise ValueError("producer role does not match the registered claim kind")
    def sha(value):
        return (isinstance(value, str) and len(value) == 64
                and all(char in "0123456789abcdef" for char in value.lower()))
    def concrete_string(value):
        return isinstance(value, str) and bool(value.strip())
    for pin in task["input_pins"]:
        if (not isinstance(pin, dict) or not concrete_string(pin.get("path"))
                or not sha(pin.get("sha256"))):
            raise ValueError("each consumed input needs path and sha256")
    for dep in task["prerequisites"]:
        if (not isinstance(dep, dict) or not concrete_string(dep.get("receipt_id"))
                or not sha(dep.get("sha256"))):
            raise ValueError("each prerequisite needs receipt_id and sha256")
        if dep.get("status") not in ("ACCEPTED", "CANDIDATE", "REVIEW_PENDING"):
            raise ValueError("a prerequisite must be accepted or an explicit candidate")
        if dep["status"] != "ACCEPTED" and task["readiness"] != "CONDITIONAL":
            raise ValueError("candidate dependencies require CONDITIONAL readiness")
    root = pathlib.Path(run.root).resolve()
    allowed = [(root / path, path.endswith("/")) for path in ROLES[role]["writes"]]
    if role in ("arl-artifact-builder", "arl-formalizer") and not task["owned_paths"]:
        raise ValueError("a producer envelope must own at least one concrete output path")
    for raw in task["owned_paths"]:
        if not isinstance(raw, str) or not raw.strip():
            raise ValueError("owned_paths must name concrete paths")
        path = pathlib.Path(raw)
        path = (path if path.is_absolute() else root / path).resolve()
        if not any((not directory and path == base.resolve())
                   or (directory and base.resolve() in path.parents)
                   for base, directory in allowed):
            raise ValueError(f"owned path outside role write boundary: {raw}")
    capacity = task["host_capacity"]
    if (not isinstance(capacity, dict) or not isinstance(capacity.get("limit"), int)
            or isinstance(capacity.get("limit"), bool) or capacity["limit"] < 1
            or not concrete_string(capacity.get("source"))
            or not isinstance(capacity.get("tools"), list)
            or any(not concrete_string(tool) for tool in capacity["tools"])):
        raise ValueError("host capacity needs an observed positive limit, source and tools")
    resources = task["resources"]
    if not isinstance(resources, dict):
        raise ValueError("resources must state the coordinator's joint reservation")
    for key in ("cpu_threads", "memory_gib", "agent_slots"):
        value = resources.get(key)
        if (not isinstance(value, (int, float)) or isinstance(value, bool)
                or not math.isfinite(value) or value < 0):
            raise ValueError(f"invalid resource reservation: {key}")
    gpu = resources.get("gpu")
    route = task.get("compute_route", "CPU_ONLY")
    if route not in ("CPU_ONLY", "GPU_PILOT", "GPU_READY"):
        raise ValueError("compute_route must be an executable CPU/GPU route")
    if (gpu is not None) != (route in ("GPU_PILOT", "GPU_READY")):
        raise ValueError("GPU routes require resources.gpu; CPU_ONLY cannot reserve a GPU")
    if gpu is not None:
        if not isinstance(gpu, dict):
            raise ValueError("GPU reservation must be an object")
        for key in ("device_uuid", "lease_id", "backend", "dtype"):
            if not concrete_string(gpu.get(key)):
                raise ValueError(f"GPU reservation requires concrete {key}")
        if not re.fullmatch('GPU-[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}', gpu["device_uuid"]):
            raise ValueError("GPU reservation requires a full NVIDIA device UUID")
        for key in ("vram_gib", "headroom_gib"):
            value = gpu.get(key)
            if (not isinstance(value, (int, float)) or isinstance(value, bool)
                    or not math.isfinite(value) or value < 0
                    or (key == "vram_gib" and value == 0)):
                raise ValueError(f"invalid GPU reservation: {key}")
        batch = gpu.get("batch_size")
        if not isinstance(batch, int) or isinstance(batch, bool) or batch < 1:
            raise ValueError("GPU batch_size must be a positive integer")
    if resources["agent_slots"] != 1:
        raise ValueError("one envelope binds one agent; nested agents require new admission")
    if (not isinstance(task["timeout_s"], (int, float))
            or isinstance(task["timeout_s"], bool) or task["timeout_s"] <= 0):
        raise ValueError("task timeout_s must be a positive bound")
    if not math.isfinite(task["timeout_s"]):
        raise ValueError("task timeout_s must be finite")
    return ["BOUND TASK ENVELOPE (coordinator must verify current pins and leases)",
            *["  " + line for line in json.dumps(task, indent=2, ensure_ascii=False).splitlines()]]


def delegation_message(run, role: str, count: int = 1, *, task: dict | None = None) -> str:
    """The required parts of a delegation, plus this engine's two hard rules.

    A delegate cannot rely on having inherited the conversation or earlier
    phases. The bound message must therefore carry the objective, the
    output format, the tools and sources, the boundaries, and the role note --
    vague delegation is the documented cause of duplicated work and of gaps that
    nobody notices. The role note is included because it used to live only in the
    JSON plan: a per-role constraint the delegate never reads is a constraint the
    delegate does not have.
    """
    r = ROLES[role]
    q = (run.meta or {}).get("question", "")
    root = pathlib.Path(run.root).resolve()
    ar_cmd = (pathlib.Path(__file__).resolve().parent.parent / "ar")
    try:
        n_claims = len(run.claims())
    except Exception:
        n_claims = 0
    return "\n".join([
        f"ROLE: {role}   (phase {(run.meta or {}).get('phase', '?')}; "
        f"requested inventory: {count}; no launches performed by this command)",
        "",
        *_task_envelope(run, role, task),
        "",
        "COMMON EXECUTION CONTRACT",
        f"  Read current {ar_cmd.parent.parent / 'SKILL.md'}, workflow/runtime.md, "
        "workflow/parallelism.md, your actual role and the pinned task/plan slice.",
        "  Record a current worker acknowledgment via scripts/task_guard.py; bind its "
        "additional runtime fields using references/task-guard.md before heavy commands. "
        "Use only admitted joint agent/CPU/RAM reservations and bounded foreground jobs.",
        "  For numerical work read references/gpu-compute.md; bind compute_route, "
        "resources.gpu and a shared device lease. GPU smoke success is not validated speedup.",
        "  Verify consumed pins and prerequisites; candidate inputs stay conditional. "
        "Write only exclusive owned paths; return receipts to the sole integrator.",
        "  All documents must be in English. Return actual launches, output paths, hashes, "
        "diagnostics, tested scope, failures and residual gaps to return_to.",
        "  Independent acceptance frees dependency edges; worker return frees a slot. "
        "No wave barrier. Scope/stop authority stays in references/autonomous-execution.md.",
        "",
        "RUN",
        f"  run directory: {root}",
        f"  command:       {ar_cmd if ar_cmd.is_file() else 'ar'}   "
        "(if that path does not exist, `ar` is on PATH)",
        f"  claims registered so far: {n_claims}",
        "  Do not assume conversation inheritance or unseen prior-phase evidence. "
        "Read the bound task inputs and current receipts before writing; an inherited "
        "context does not replace source pins or independent reviewer identity.",
        "",
        "OBJECTIVE",
        f"  {r['purpose']}",
        f"  Run question (verbatim): {q}",
        "",
        "OUTPUT FORMAT",
        f"  Return: {r['returns']}",
        "  Write files, not prose. Every number you report must be reproducible by "
        "re-running the script that produced it.",
        "",
        "TOOLS AND SOURCES",
        f"  Read the role specification: {ar_cmd.parent.parent / 'agents' / (role + '.md')}",
        f"  You may write only under: {', '.join(r['writes'])}",
        "  Produce numbers only through `ar exec`, which records provenance; a number "
        "that did not go through it does not exist.",
        *(["",
           "ROLE NOTE",
           *[f"  {line}" if line else "" for line in _wrap(r["note"], 92)]]
          if r.get("note") else []),
        "",
        "BOUNDARIES",
        "  Do not touch: " + "; ".join(r["never"]) + ".",
        f"  Worker turn budget: {r['max_turns']}. If you hit it, return a partial "
        "receipt to the coordinator, with the next missing implication and resumable "
        "evidence. This is not a campaign closeout.",
        "",
        "TWO RULES OF THIS ENGINE",
        "  1. Return ambiguities and explicit assumptions with their risks to the "
        "coordinator in an owned receipt. Do not silently weaken the goal or append "
        "to shared decisions.md without the integrator's lease.",
        "  2. Never relax a verification criterion to make a check pass. If a check "
        "fails, say whether the mathematics or the criterion is wrong. The criteria "
        "are frozen by hash; changing one is detected and refuses the battery.",
        (f"  INDEPENDENCE: {r['independence']}" if r.get("independence") else ""),
    ]).rstrip()


# --------------------------------------------------------------------- freeze

def _criteria_projection(claim: dict) -> dict:
    return {k: claim.get(k) for k in CRITERIA_FIELDS if k in claim}


def criteria_hash(run) -> dict:
    """Hash the criteria, and only the criteria.

    Includes the anchor's stamp. The claim criteria stop a builder from relaxing what
    is checked; the anchor's stop the *question* from being relaxed, which is the
    same move one level up and had no guard at all: a run could narrow, widen or
    replace its success criterion after the fact and every claim hash would still
    match.
    """
    claims = {}
    try:
        for c in run.claims():
            cid = c.get("id")
            if cid:
                claims[cid] = hashlib.sha256(
                    json.dumps(_criteria_projection(c), sort_keys=True,
                               ensure_ascii=False).encode("utf-8")).hexdigest()
    except Exception:
        pass
    engine = {}
    base = pathlib.Path(__file__).resolve().parent
    for name in FROZEN_ENGINE:
        p = base / name
        if p.is_file():
            engine[name] = hashlib.sha256(p.read_bytes()).hexdigest()
    anchor = None
    ap = run.root / "anchor.json"
    if ap.is_file():
        try:
            anchor = json.loads(ap.read_text(encoding="utf-8")).get("sha16")
        except (OSError, ValueError):
            anchor = None
    return {"claims": claims, "engine": engine, "anchor": anchor}


def freeze(run) -> dict:
    """Record the criteria. After this, a change to a criterion is a defect."""
    h = criteria_hash(run)
    rec = {"ts": None, "claims": h["claims"], "engine": h["engine"],
           "anchor": h["anchor"]}
    try:
        from .state import _now
        rec["ts"] = _now()
    except Exception:
        pass
    (run.root / "criteria.freeze.json").write_text(
        json.dumps(rec, indent=2, ensure_ascii=False), encoding="utf-8")
    run.heartbeat("dispatch.freeze", result="done",
                  claims=len(h["claims"]), engine=len(h["engine"]),
                  anchor=h["anchor"] or "-")
    return rec


def tamper_check(run) -> dict:
    """Has any criterion changed since the freeze?

    Returns ``{"frozen": False}`` when no freeze exists, so a run that never
    freezes behaves exactly as before -- the guard is opt-in and cannot change
    the verdict of an existing run.
    """
    fp = run.root / "criteria.freeze.json"
    if not fp.is_file():
        return {"frozen": False, "ok": True}
    try:
        was = json.loads(fp.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return {"frozen": True, "ok": False,
                "reason": f"criteria.freeze.json is unreadable: {exc}"}
    now = criteria_hash(run)

    changed, added, removed = [], [], []
    for cid, h in now["claims"].items():
        if cid not in was.get("claims", {}):
            added.append(cid)
        elif was["claims"][cid] != h:
            changed.append(cid)
    for cid in was.get("claims", {}):
        if cid not in now["claims"]:
            removed.append(cid)
    eng = [k for k, v in now["engine"].items() if was.get("engine", {}).get(k) != v]
    anchor_moved = was.get("anchor") != now.get("anchor")

    ok = not (changed or added or removed or eng or anchor_moved)
    why = ("criteria unchanged since the freeze" if ok else
           "criteria changed after the freeze: "
           + "; ".join(x for x in (
               f"modified {sorted(changed)}" if changed else "",
               f"added {sorted(added)}" if added else "",
               f"removed {sorted(removed)}" if removed else "",
               ("the anchored criterion was rewritten after the freeze"
                if anchor_moved else ""),
               f"engine modules changed {sorted(eng)}" if eng else "",
           ) if x))
    return {"frozen": True, "ok": ok, "reason": why,
            "changed": changed, "added": added, "removed": removed,
            "engine_changed": eng, "anchor_moved": anchor_moved}


# --------------------------------------------------------------------- ledger

def record(run, role: str, agent: str | None = None, result: str = "dispatched",
           note: str | None = None) -> dict:
    """Append a dispatch to ``dispatch.jsonl`` and emit a heartbeat.

    The ledger answers, after the fact, *who produced which file*. Without it a
    run that used six sub-agents and a run that used none are indistinguishable
    from the artefacts alone.
    """
    rec = {"role": role, "agent": agent, "result": result, "note": note,
           "phase": (run.meta or {}).get("phase")}
    try:
        from .state import _now
        rec["ts"] = _now()
    except Exception:
        pass
    p = run.root / "dispatch.jsonl"
    with p.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
    run.heartbeat("dispatch.record", result=result, role=role, agent=agent)
    return rec


def ledger(run) -> list:
    p = run.root / "dispatch.jsonl"
    if not p.is_file():
        return []
    out = []
    for line in p.read_text(encoding="utf-8").splitlines():
        if line.strip():
            try:
                out.append(json.loads(line))
            except ValueError:
                pass
    return out


def last_by_role(run) -> dict:
    """The most recent ledger entry per role.

    One function, because two places need this and the first version had them
    computed differently: ``plan()`` looked at the last entry per role and cleared
    a role once it had been re-recorded as ``inline``, while the CLI summary asked
    whether *any* entry for the role said ``blocked`` and so kept reporting it. Two
    readers of the same ledger disagreeing about the same role, in the same output,
    is worse than either answer alone.
    """
    last = {}
    for rec in ledger(run):
        if rec.get("role"):
            last[rec["role"]] = rec
    return last


def blocked_roles(run) -> list:
    """Roles whose most recent dispatch came back blocked."""
    return sorted(r for r, rec in last_by_role(run).items()
                  if rec.get("result") == "blocked")


#: Roles whose work is certified by a *different* ledger, so the delegation gate
#: must not also demand a dispatch record for them. ``arl-literature`` writes a
#: pass into ``literature.jsonl`` (via ``ar lit``), which ``ar gate`` requires
#: separately and more strictly than a dispatch line would. Asking for both is the
#: kind of redundant bookkeeping that trains a user to look for a way around it.
GATE_EXEMPT_ROLES = ("arl-literature",)


def unrecorded_roles(run, phase: str) -> list:
    """Planned roles for ``phase`` that have no dispatch record in that phase.

    This is the delegation gate's predicate. The engine can *plan* a fan-out but it
    cannot *spawn* -- the host agent spawns -- so the failure it can catch is the
    silent one: an orchestrator that skipped the delegation and did the work inline
    without saying so. A ledger entry of any result ("dispatched", "blocked",
    "inline", "done") satisfies this; silence does not. Doing the work inline is
    allowed; leaving no trace of the decision is not.

    Only entries recorded *in this phase* count, so a role dispatched in an earlier
    phase does not satisfy the gate for a later one. ``GATE_EXEMPT_ROLES`` are
    dropped before the check.
    """
    planned = [r for r in roles_for_phase(phase) if r not in GATE_EXEMPT_ROLES]
    if not planned:
        return []
    seen = {rec.get("role") for rec in ledger(run) if rec.get("phase") == phase}
    return [r for r in planned if r not in seen]
