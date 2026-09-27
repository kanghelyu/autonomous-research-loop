"""The discovery tree of a run, reconstructed from what the run already recorded.

Dream-RSI leaves a *tree* behind every finished run: the root is the initial
workspace, and every non-root node is one attempt together with its **recorded**
outcome. This engine has recorded attempts and outcomes since v1 -- but only as
three flat logs, never as a tree:

    dispatch.jsonl              who was dispatched, when, for which role, per phase
    artifacts/provenance.jsonl  an executed script: argv, exit, stdout hash, out hash
    claims.jsonl                a verdict: the statement and the channel verdicts

So the tree is *already there* and only the shape is missing. This module is that
shape, and nothing else: it does not run anything, it does not re-evaluate a claim
and it does not regenerate an outcome. It reads the three logs and says which node
descends from which -- the same discipline `render.py` applies to numbers, applied
to structure.

Three things this module deliberately does **not** do:

* it does not invent a recorded dimension. `review/rounds.jsonl` is empty in 0 of
  382 runs at the time of writing, so there is **no recorded round counter**; the
  batch structure is *derived* (see :func:`derive_rounds`) and is labelled derived
  wherever it is printed.
* it does not score by a fraction. The score of a claim is the **number of channels
  whose status is PASS**, over the eleven named channels -- never the fraction of
  declared channels that passed. Ranking by ``passed/declared`` rewards a claim for
  *declaring less*: ``1/1`` would outrank ``4/5``. The fraction is carried for a
  reader and is never used to order nodes (see :func:`claim_score`).
* it does not treat `SKIP` as discharged. A channel that was skipped contributes
  nothing to the score, and the count of skipped channels is carried beside it.

The parent rule is declared here in one place, because a reconstruction whose rule
is only in the implementation cannot be checked by a reader:

    chain by `ts`; a `claim` node's parent is the last `exec` node whose
    `artifact` matches; an `exec` node's parent is the last `dispatch` node
    preceding it; a `dispatch` node's parent is the previous `dispatch` node or
    the root. Ties in `ts` are broken by file order (dispatch, then exec, then
    claim) and counted. A node for which the rule yields no candidate takes the
    root as its parent and is counted as having no deterministic parent.

Every counter this module produces is a count of a *set* it can also print; the
callers print both, because a count is a lossy digest of a set.
"""
from __future__ import annotations

import json
import os
import pathlib
from collections import Counter

#: The eleven channels a claim may be measured on. Pinned here because K3 pins the
#: score as "the number of *these* with status PASS" -- a claim that reports a
#: channel outside this set does not get credit for it, and a claim that reports
#: fewer of them cannot outscore one that reports more by declaring less.
CHANNELS = (
    "counterexample_search",
    "determinism",
    "hardcode_scan",
    "independent_recompute",
    "lean_kernel",
    "lean_obligations",
    "lean_statement_fidelity",
    "limits_special_cases",
    "probe_sensitivity",
    "prose_vs_scope",
    "symbolic_identity",
)

#: Node kinds. `root` is the workspace; the other three mirror the three logs.
KINDS = ("root", "dispatch", "exec", "claim")

#: The three recorded sources, in the order ties are broken. The order is the
#: order the engine itself writes them inside one phase, so a tie is broken
#: toward the row that was written first.
SOURCES = ("dispatch", "exec", "claim")
SOURCE_RANK = {name: i for i, name in enumerate(SOURCES)}

ROOT_ID = "r0"

#: The fields every node carries. K1 names exactly these; `frac` is carried beside
#: them as a reader's context and is never an ordering key.
NODE_FIELDS = ("id", "parent", "kind", "ref", "phase", "ts",
               "passed", "failed", "skipped", "declared", "score")


def _rows(path: pathlib.Path) -> list[dict]:
    """Parse a JSONL file, skipping blank lines. A malformed row is a hard error:
    silently dropping it is how a reconstruction loses a node without a trace."""
    if not path.is_file():
        return []
    out = []
    for n, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        if not line.strip():
            continue
        try:
            out.append(json.loads(line))
        except ValueError as exc:
            raise ValueError(f"{path}: line {n} is not JSON: {exc}") from exc
    return out


# --------------------------------------------------------------------------- score


def claim_score(claim: dict) -> dict:
    """A claim's score: how many of the eleven channels report PASS.

    Returns ``passed, failed, skipped, declared, score, unscored, frac``.
    ``declared`` counts PASS and FAIL together -- a skipped channel was not
    *decided*, so it is neither a pass nor a declared channel. ``frac`` is
    ``passed/declared`` (0 when nothing was declared) and is reported for a reader;
    it is **not** an ordering key anywhere in this package. The reason is measured,
    not stylistic: ranking by the fraction makes a claim that declares one channel
    and passes it (``1/1``) beat a claim that passes four of five (``4/5``), so a
    loop that improves against the fraction is rewarded for declaring less.

    ``unscored`` is ``declared == 0``: a claim that declared **no** channel at all
    was never *scored*, which is a different thing from a claim that declared five
    and passed none. Carrying it as its own field is what stops the second being
    confused with the first: ``best`` is a max over *scored* claims only, an
    ``unscored`` claim is never a quality the policy achieved, and a run in which
    **every** claim is unscored has ``best = max ∅`` -- undefined -- and is excluded
    from the pool rather than reported as a run that scored zero. Counting
    ``declared == 0`` as a score of zero is a defect with a named false verdict:
    *"the policy avoids low-scoring work"*, when the work it selected was never
    scored. Both the node tooth (K3') and the all-unscored-run tooth (K3'') live in
    ``scripts/tests/test_replay.py``.
    """
    channels = claim.get("channels") or {}
    passed = failed = skipped = 0
    for name in CHANNELS:
        entry = channels.get(name)
        status = entry.get("status") if isinstance(entry, dict) else entry
        if status == "PASS":
            passed += 1
        elif status == "FAIL":
            failed += 1
        elif status == "SKIP":
            skipped += 1
        # any other status (a WAIVED row exists in the real corpus) counts as
        # neither: not a pass, and not a channel the claim declared.
    declared = passed + failed
    return {
        "passed": passed,
        "failed": failed,
        "skipped": skipped,
        "declared": declared,
        "score": passed,
        "unscored": declared == 0,
        "frac": (passed / declared) if declared else 0.0,
    }


# --------------------------------------------------------------------- reconstruction


def _node_id(kind: str, idx: int, row: dict) -> str:
    """A node's key. **Every** key carries its row ordinal, so keys cannot collide.

    ``dispatch`` and ``exec`` rows already key on their ordinal
    (``d0000``/``x0000``). The ``claim`` branch must too: a claim's own recorded
    ``id`` is **not unique within a run** -- measured, two corpus runs repeat claim
    ids (``ar-run-masa-independent-lean-audit`` and
    ``ar-run-masa-pair-locus-finer-axis-grid``, each 6 claim rows over 4 distinct
    ids) -- so a key of the form ``c:{id}`` would drop rows while the node *count*
    still agreed. The key therefore includes the row ordinal **and** keeps the
    recorded id visible: ``c<NNNN>:<recorded id>``. The number of rows this
    disambiguates (rows minus distinct naive keys) is printed per run as
    ``claim_key_collisions_resolved``.
    """
    if kind == "root":
        return ROOT_ID
    if kind == "dispatch":
        return f"d{idx:04d}"
    if kind == "exec":
        return f"x{idx:04d}"
    return f"c{idx:04d}:{row.get('id')}"


def reconstruct(run_dir) -> dict:
    """Rebuild the tree of one run directory from the three recorded sources.

    Returns a dict with ``nodes`` (ordered, every node carrying the K1 fields),
    ``member_set`` (the node ids as a sorted list), ``stats`` (the declared rule's
    own counters) and ``source_rows`` (how many rows each log held -- the raw
    material the tree is made of, so a reader can see nothing was dropped).
    """
    run_dir = pathlib.Path(run_dir).expanduser().resolve()
    dispatch = _rows(run_dir / "dispatch.jsonl")
    provenance = _rows(run_dir / "artifacts" / "provenance.jsonl")
    claims = _rows(run_dir / "claims.jsonl")

    meta = {}
    meta_p = run_dir / "run.json"
    if meta_p.is_file():
        try:
            meta = json.loads(meta_p.read_text(encoding="utf-8"))
        except ValueError:
            meta = {}

    # -- every row becomes a node whose id is fixed by its ordinal in its own log,
    #    so the id set is a function of the logs alone and nothing else.
    entries: list[tuple] = []          # (ts, source_rank, idx, node)
    dispatch_nodes: list[dict] = []
    exec_nodes: list[dict] = []
    claim_nodes: list[dict] = []

    for i, row in enumerate(dispatch):
        node = {
            "id": _node_id("dispatch", i, row),
            "parent": None,
            "kind": "dispatch",
            "ref": f"dispatch.jsonl:{i}",
            "phase": row.get("phase"),
            "ts": row.get("ts") or "",
            "passed": 0, "failed": 0, "skipped": 0, "declared": 0, "score": 0,
            "unscored": False,
            "frac": 0.0,
        }
        dispatch_nodes.append(node)
        entries.append((node["ts"], SOURCE_RANK["dispatch"], i, node))

    for i, row in enumerate(provenance):
        node = {
            "id": _node_id("exec", i, row),
            "parent": None,
            "kind": "exec",
            "ref": f"artifacts/provenance.jsonl:{i}",
            "phase": None,
            "ts": row.get("ts") or "",
            "passed": 0, "failed": 0, "skipped": 0, "declared": 0, "score": 0,
            "unscored": False,
            "frac": 0.0,
            "artifact": row.get("artifact"),
            "exit": row.get("exit"),
            "ephemeral": bool(row.get("ephemeral")),
        }
        exec_nodes.append(node)
        entries.append((node["ts"], SOURCE_RANK["exec"], i, node))

    # claims carry no `ts` of their own in the recorded schema, so the ordering key
    # for a claim is the ts of the last exec row whose `artifact` matches it; a claim
    # that cites no artifact takes the ts of the last exec row in the run (a verdict
    # is written after the work it judges). This is *derived* ordering and is stated
    # as such -- the alternative, sorting claims to the front on an empty key, would
    # silently put every verdict before the attempt it judged.
    last_exec_ts = provenance[-1].get("ts") if provenance else ""
    last_ts_by_artifact: dict = {}
    for row in provenance:
        last_ts_by_artifact[row.get("artifact")] = row.get("ts") or last_exec_ts
    for i, row in enumerate(claims):
        sc = claim_score(row)
        art = row.get("artifact")
        node = {
            "id": _node_id("claim", i, row),
            "parent": None,
            "kind": "claim",
            "ref": f"claims.jsonl:{i}",
            "phase": None,
            "ts": last_ts_by_artifact.get(art, last_exec_ts) if art else last_exec_ts,
            "passed": sc["passed"], "failed": sc["failed"], "skipped": sc["skipped"],
            "declared": sc["declared"], "score": sc["score"],
            "unscored": sc["unscored"],
            "frac": sc["frac"],
            "artifact": art,
            "status": row.get("status"),
        }
        claim_nodes.append(node)
        entries.append((node["ts"], SOURCE_RANK["claim"], i, node))

    # -- K7: the keys are collision-free by construction (the ordinal is in every
    #    key). The number of rows a naive `c:{id}` key would have collided on is
    #    counted here, per run, and the colliding ids are carried as a member set --
    #    a count that agrees is not agreement, and a dropped row leaves the node
    #    *count* unchanged, so only the member set shows it.
    naive_counter = Counter(row.get("id") for row in claims)
    claim_collisions_resolved = sum(c - 1 for c in naive_counter.values() if c > 1)
    claim_colliding_ids = sorted(str(k) for k, c in naive_counter.items() if c > 1)

    entries.sort(key=lambda e: (e[0], e[1], e[2]))
    ordered = [e[3] for e in entries]

    # -- declared parent rule, applied in that order.
    no_det: list[str] = []
    last_dispatch: dict | None = None
    last_exec: dict | None = None
    for node in ordered:
        kind = node["kind"]
        if kind == "dispatch":
            node["parent"] = last_dispatch["id"] if last_dispatch is not None else ROOT_ID
            last_dispatch = node
        elif kind == "exec":
            if last_dispatch is None:
                node["parent"] = ROOT_ID
                no_det.append(node["id"])
            else:
                node["parent"] = last_dispatch["id"]
            last_exec = node
        else:  # claim
            ref = node.get("artifact")
            match = None
            if ref:
                for other in ordered:
                    if other is node:
                        break
                    if other["kind"] == "exec" and other.get("artifact") == ref:
                        match = other
            if match is None:
                node["parent"] = ROOT_ID
                no_det.append(node["id"])
            else:
                node["parent"] = match["id"]

    # -- ties: nodes that share a `ts` with at least one other node.

    ts_counts = Counter(n["ts"] for n in ordered if n["ts"])
    tie_groups = sum(1 for _, c in ts_counts.items() if c > 1)
    tied_nodes = sum(c for _, c in ts_counts.items() if c > 1)

    root = {
        "id": ROOT_ID,
        "parent": None,
        "kind": "root",
        "ref": "run.json",
        "phase": meta.get("phase"),
        "ts": meta.get("created") or "",
        "passed": 0, "failed": 0, "skipped": 0, "declared": 0, "score": 0,
        "unscored": False,
        "frac": 0.0,
    }
    nodes = [root] + ordered

    by_kind = Counter(n["kind"] for n in nodes)
    member_set = sorted(n["id"] for n in nodes)
    return {
        "run": str(run_dir),
        "nodes": nodes,
        "member_set": member_set,
        "stats": {
            "nodes": len(nodes),
            "non_root": len(nodes) - 1,
            "by_kind": dict(by_kind),
            "tie_groups": tie_groups,
            "tied_nodes": tied_nodes,
            "no_deterministic_parent": sorted(no_det),
            "no_deterministic_parent_count": len(no_det),
            "claim_key_naive_form": "c:{id}",
            "claim_key_collisions_resolved": claim_collisions_resolved,
            "claim_key_colliding_ids": claim_colliding_ids,
            "unscored_claims": sorted(n["id"] for n in claim_nodes if n["unscored"]),
            "scored_claim_count": sum(1 for n in claim_nodes if not n["unscored"]),
            "parent_rule": (
                "chain by ts (ties broken by file order dispatch<exec<claim, counted); "
                "claim parent = last exec whose artifact matches; exec parent = last "
                "dispatch preceding it; dispatch parent = previous dispatch or root"),
        },
        "source_rows": {
            "dispatch": len(dispatch),
            "exec": len(provenance),
            "claim": len(claims),
        },
    }


# ------------------------------------------------------------------ branch view

def branches(tree: dict) -> dict:
    """Read a reconstructed tree as the paper's **branch x attempt grid**.

    Dream-RSI's replay world is not an arbitrary tree: the policy *"opens a root or
    refines the next cell of an already-open branch"* (Appendix B.2), so a world has
    the shape ``branch_count`` roots hanging off ``r`` and, along each, a chain of
    ``refine_count`` refinements. That grid is what ``plan_grid`` plans and what the
    replay out-of-support rule is measured against, so the engine's logs have to be
    readable in the same coordinates.

    A **branch** is therefore a maximal chain starting at a child of the root, and an
    **attempt** is an ``exec`` node on that chain -- the paper's
    *generation-evaluation request*. The engine does not build a pure grid (a run's
    parent chain is derived from timestamps and can fork), so two things are *not*
    assumed and are returned instead of being hidden:

    * ``splits`` -- nodes with more than one child. The paper's grid has ``r`` as the
      only branching node; a fork is where the engine's tree is **richer** than the
      grid, and the branch count is then a lower bound, printed as such.
    * ``branch_attempts`` -- attempt counts per branch, so a plan's ``refine_count``
      can be compared with the branch that actually exists (max and member set, never
      a mean: a mean over branches would let one deep branch certify a plan that is
      out of support on the others).

    Calibrated on a hand-built chain before use: a 3-root x 4-attempt grid must give
    ``branch_count == 3``, ``max_attempts == 4`` and ``splits == []``.
    """
    children: dict = {}
    nodes = {n["id"]: n for n in tree["nodes"]}
    for n in tree["nodes"]:
        if n.get("parent") is not None:
            children.setdefault(n["parent"], []).append(n["id"])
    for k in children:
        children[k].sort()
    # A fork **below the root** is a deviation from the grid. The root branching many
    # ways is the grid itself -- that is what ``branch_count`` counts -- so it is not
    # reported as a split, and omitting that exception would have called every
    # correctly-shaped world "inexact" (it did, in the first version of this function).
    splits = sorted(nid for nid, kids in children.items()
                    if len(kids) > 1 and nid != ROOT_ID)

    found = []
    # An explicit stack, so a fork raises the branch count rather than being lost.
    stack = [(c, [c]) for c in children.get(ROOT_ID, [])]
    while stack:
        nid, path = stack.pop()
        kids = [c for c in children.get(nid, [])]
        if len(kids) > 1:
            for extra in kids:
                stack.append((extra, [extra]))
        elif len(kids) == 1:
            stack.append((kids[0], path + [kids[0]]))
        else:
            found.append(path)
    found.sort()
    out = []
    for i, path in enumerate(found):
        attempts = [n for n in path if nodes[n]["kind"] == "exec"]
        scored = [nodes[n]["score"] for n in path
                  if nodes[n]["kind"] == "claim" and not nodes[n].get("unscored")]
        out.append({"branch": i, "cells": path, "attempts": attempts,
                    "attempt_count": len(attempts),
                    "best": max(scored) if scored else None})
    counts = [b["attempt_count"] for b in out]
    return {
        "run": tree.get("run"),
        "grid": {"branch_count": len(out),
                 "refine_count": max(counts) if counts else 0},
        "branches": out,
        "branch_attempts": counts,
        "splits": splits,
        "branch_count_is_exact": not splits,
        "note": ("branch_count is a lower bound when `splits` is non-empty: the engine's "
                 "parent chain can fork, which the paper's grid cannot"),
    }


# --------------------------------------------------------------------- live record

#: Version of the recorded-tree line format. Bumped when a node's meaning changes,
#: so a reader can tell an old line from a new one without guessing. v2 adds the
#: `unscored` field (K3): a node written by an older build has no such key.
TREE_SCHEMA = "ar.discovery-tree.v2"


def tree_path(run_dir) -> pathlib.Path:
    return pathlib.Path(run_dir).expanduser().resolve() / "tree.jsonl"


def load_recorded(run_dir) -> list[dict]:
    """Read `tree.jsonl` -- the tree the engine itself wrote as the run went."""
    return _rows(tree_path(run_dir))


def record_tree(run_dir) -> dict:
    """Append to `tree.jsonl` every node derivable from the logs that is not there yet.

    This is the recorded tree: it is written **as the run runs** (the CLI calls it
    after each `exec`, `dispatch --record` and `add-claim`), and it is append-only
    and idempotent, so a second call adds nothing.

    **Its agreement with the reconstruction is tautological, and carries nothing.**
    This function serialises what :func:`reconstruct` returns, so the recorded and
    the reconstructed node-id member sets agree *by construction* -- a check between
    them cannot fail and is therefore not evidence. The engine's own events are what
    a genuinely independent route would have to read; here the only independent
    construction is the row-count route in
    ``scripts/tests/test_replay.py``, which builds the key set from the raw logs
    without calling this module. This is said here rather than presented as
    agreement because a check that cannot fail, presented as evidence, is the defect
    K2 names.
    """
    run_dir = pathlib.Path(run_dir).expanduser().resolve()
    rec = reconstruct(run_dir)
    p = tree_path(run_dir)
    have = {n["id"] for n in load_recorded(run_dir)}
    added = []
    with p.open("a", encoding="utf-8") as fh:
        for node in rec["nodes"]:
            if node["id"] in have:
                continue
            line = {"schema": TREE_SCHEMA}
            line.update({k: node[k] for k in NODE_FIELDS})
            line["unscored"] = node["unscored"]
            line["frac"] = node["frac"]
            fh.write(json.dumps(line, ensure_ascii=False) + "\n")
            added.append(node["id"])
    return {"path": str(p), "added": added, "added_count": len(added),
            "recorded_ids": sorted(n["id"] for n in load_recorded(run_dir))}


# ------------------------------------------------------------------------- rounds


def derive_rounds(run_dir_or_tree) -> dict:
    """Derive the batch structure, because it was never recorded.

    `review/rounds.jsonl` is empty in 0 of 382 runs (measured; see the unit's
    R.md), so there is **no recorded round counter** and the batch dimension must
    be *reconstructed*. The declared rule is:

        a round is the maximal group of nodes sharing a `phase` value, taken in
        `ts` order.

    The ambiguity the rule carries is counted rather than hidden: a `phase` value
    that appears in more than one maximal group (the phase machine may re-enter a
    phase, so `EXEC` can legitimately come round twice) makes the boundary between
    those groups ambiguous, and the count of such phases is reported as
    ``ambiguous_phases``. `SKIP` in the source is not a pass: the fact that the
    rounds file is empty is reported here as ``rounds_recorded = False``, in words,
    rather than as a zero.
    """
    rec = run_dir_or_tree if isinstance(run_dir_or_tree, dict) else reconstruct(run_dir_or_tree)
    ordered = [n for n in rec["nodes"] if n["kind"] != "root"]
    ordered.sort(key=lambda n: (n.get("ts") or "", n["id"]))
    rounds: list[list[str]] = []
    phases: list[str] = []
    for node in ordered:
        ph = node.get("phase") or ""
        if rounds and phases and ph == phases[-1]:
            rounds[-1].append(node["id"])
        else:
            rounds.append([node["id"]])
            phases.append(ph)

    phase_groups = Counter(phases)
    ambiguous = sorted((p if p else "(no-phase)") for p, c in phase_groups.items() if c > 1)
    return {
        "rule": "a round is the maximal group of nodes sharing a phase value, in ts order",
        "rounds_recorded": False,
        "rounds": rounds,
        "round_count": len(rounds),
        "round_sizes": [len(r) for r in rounds],
        "ambiguous_phases": ambiguous,
        "ambiguous_count": len(ambiguous),
        "node_count": len(ordered),
    }


# -------------------------------------------------------------------------- corpus


def corpus_root_for(run_dir) -> pathlib.Path:
    """The corpus root a run directory sits in: ``.../workspace-*/ar-run-*``.

    Walks up looking for the ancestor whose layout actually matches
    :func:`corpus_dirs`, so a cycle manifest can measure its own pool without being told
    where the bundle is. If no ancestor matches, the run's **parent** is returned: a
    self-contained caller then has a one-run pool rather than a silent ``FileNotFound``,
    and :func:`corpus_dirs` on it returns exactly the runs beside it. ``ARL_WORKSPACE``
    is consulted last, because a run's own position is better evidence than an
    environment variable.
    """
    p = pathlib.Path(run_dir).expanduser().resolve()
    for anc in [p, *p.parents]:
        if any(anc.glob("workspace-*/ar-run-*")):
            return anc
    env = os.environ.get("ARL_WORKSPACE")
    if env and any(pathlib.Path(env).expanduser().glob("workspace-*/ar-run-*")):
        return pathlib.Path(env).expanduser().resolve()
    return p.parent


def corpus_dirs(root) -> list[pathlib.Path]:
    """Every engine run directory under `root`, sorted.

    The class the criterion quantifies over is spelled out here as a glob so a
    reader can reproduce the member set: ``workspace-*/ar-run-*``.
    """
    root = pathlib.Path(root).expanduser().resolve()
    return sorted(p for p in root.glob("workspace-*/ar-run-*") if p.is_dir())


def corpus_report(root) -> dict:
    """Reconstruct every run's tree and report the class, with its member sets.

    Prints the member set, not only the size: the runs that yield an empty tree are
    named, because a count that agrees is not agreement and a reader has to be able
    to check which runs were dropped.
    """
    dirs = corpus_dirs(root)
    per_run = []
    empty: list[str] = []
    collision_runs: list[str] = []
    collision_total = 0
    total_nodes = 0
    for d in dirs:
        rec = reconstruct(d)
        total_nodes += len(rec["nodes"])
        per_run.append({
            "run": str(d),
            "name": d.name,
            "nodes": len(rec["nodes"]),
            "non_root": rec["stats"]["non_root"],
            "source_rows": rec["source_rows"],
            "claim_key_collisions_resolved": rec["stats"]["claim_key_collisions_resolved"],
            "scored_claim_count": rec["stats"]["scored_claim_count"],
        })
        if rec["stats"]["claim_key_collisions_resolved"]:
            collision_runs.append(d.name)
            collision_total += rec["stats"]["claim_key_collisions_resolved"]
        if rec["stats"]["non_root"] == 0:
            empty.append(str(d))
    return {
        "root": str(pathlib.Path(root).expanduser().resolve()),
        "class": "workspace-*/ar-run-*",
        "run_count": len(dirs),
        "non_empty_count": len(dirs) - len(empty),
        "empty_member_set": empty,
        "empty_count": len(empty),
        "collision_runs": collision_runs,
        "collision_run_count": len(collision_runs),
        "collision_total": collision_total,
        "total_nodes": total_nodes,
        "per_run": per_run,
    }
