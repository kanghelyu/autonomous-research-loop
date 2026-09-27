"""Replay: score a candidate policy on a discovery tree that was already recorded.

Dream-RSI scores a policy by *walking it over a finished tree*: on selecting a node
the walk returns that node's **recorded** children and outcomes -- no regeneration,
no re-evaluation, zero execution cost. That is the whole trick, and it is why the
loop can be scored on history rather than on judgement. This module is that walk,
over the trees :mod:`arlib.tree` reconstructs from the engine's own logs.

Four properties are load-bearing, and each has a tooth in
``scripts/tests/test_replay.py`` that fires when the property is removed:

* **prefix-only** (:func:`evaluate`). A policy sees only the nodes revealed so far,
  and may select only from the extensible set ``{root} ∪ leaves``. An id it names
  that was never recorded -- or that was recorded but not yet revealed -- is
  **ignored, not fetched**. A policy that names an unrecorded id therefore scores
  *exactly* the same objective as one that does not (:func:`score_pair`).
* **the score is a count, not a fraction** (``arlib.tree.claim_score``). The
  objective's ``best`` is a node's *number* of PASS channels; ranking by
  ``passed/declared`` is refused here as it is in the tree.
* **an unscored claim is not a zero** (:func:`run_excluded`). ``best`` is a max
  over *scored* claims only: a claim that declared no channel (``unscored``) is
  excluded from ``best`` and is never counted as a quality the policy achieved, and
  a run in which **every** claim is unscored has ``best = max ∅`` -- undefined --
  so it is **excluded from the pool**, named as a member set and counted, and the
  tool prints once, with the pool-bias line, that a policy is evaluated over the
  runs that have a scored claim (:func:`pool_exclusion`). A run whose every claim is
  unscored and a run with **no claim at all** are the **same** predicate and are
  handled one way — both are dropped, neither gets an invented ``best = 0``.
* **the incumbent is protected** (:func:`compare`). The candidate set always
  contains the incumbent, a challenger is adopted only on *no worse* mean replay
  score, and a strictly worse challenger is refused.
* **the boundary is printed, not documented** (:data:`POOL_BIAS_LINE`). Every
  comparison prints the line that says what the pool cannot see.

The objective is implemented exactly as the criterion states it::

    V = best - b1*N + b2*N / max(1, kbar)

where ``best`` is the best *scored claim* revealed (an unscored claim does not count),
``N`` the number of recorded *attempts* (``exec`` nodes) revealed, and ``kbar`` the
mean number of attempts per round. Its dependence on ``N`` at fixed ``best`` and fixed ``kbar`` is
governed by the coefficient ``b2/max(1,kbar) - b1``, and the objective prefers
*more* attempts exactly when that coefficient is positive. See :func:`crossover`
for the arithmetic and ``references/replay.md`` for the naming discrepancy the
criterion carries on this point (K4 names a different coefficient than its own
formula yields; both are printed, and the one that governs is used).
"""
from __future__ import annotations

import json
import pathlib
from fractions import Fraction

from . import tree as T

#: Printed on **every** comparison. The pool holds only what the incumbent's own
#: trajectories reached, so a challenger is never credited for a branch the
#: incumbent never visited -- which means "no worse on the recorded pool" is not
#: and can never be "no worse in the future".
POOL_BIAS_LINE = (
    "POOL BIAS: the pool contains only outcomes the incumbent's trajectories reached; "
    "a challenger is never credited for a branch the incumbent never visited, and "
    "'no worse on the recorded pool' is NOT 'no worse in the future'."
)

#: Printed once per comparison, beside :data:`POOL_BIAS_LINE`. A run whose every
#: claim is ``unscored`` has ``best = max ∅`` -- undefined -- so it is dropped from
#: the pool rather than entered with an empty ``best``, and both the rule and the
#: runs it dropped are named.
POOL_RULE_LINE = (
    "POOL RULE: a run with no scored claim -- whether every claim is unscored "
    "(declared == 0) OR the run has no claim at all -- has an undefined `best` and is "
    "excluded from the pool, named as a member set and counted, so a policy is "
    "evaluated over the runs that have a scored claim. An unscored run is not a quality "
    "of zero (K3)."
)


class ReplayError(Exception):
    """A replay-comparison refusal. Raised where the CLI is asked to adopt."""


def run_excluded(tree: dict) -> bool:
    """The K3 pool rule, as **one** predicate: a run with no scored claim is out.

    ``best = max`` over scored claims is undefined when there is no scored claim at
    all — which is true both of a run whose every claim declared nothing
    (``declared == 0``) and of a run with **no claim at all**. The two are the *same*
    predicate and are handled one way: the run is dropped from the pool rather than
    entered with an invented ``best = 0``. K3's ground applies to both — *"counting
    ``declared == 0`` as a score of zero is a defect ... when the work it selected was
    never scored"* — and a claim-less run was never scored either. Handling the two
    cases two ways (``best = None`` for one, ``best = 0`` for the other) would be a
    defect the criterion does not permit.

    Measured: **10** corpus runs have no scored claim — the 3 all-unscored
    (``ar-run-masa-math-klocal-per-term-charge``,
    ``ar-run-masa-pair-locus-finer-axis-grid``,
    ``ar-run-masa-region-certificate-reimplementation-exact``) and the 7 claim-less
    (``ar-run-masa-cubic-half-field-canonical``,
    ``ar-run-masa-formal-pilot-small-inequalities``, ``ar-run-masa-gap-algebra``,
    ``ar-run-masa-monotonicity-not-claimed``, ``ar-run-masa-onebond-all-axes``,
    ``ar-run-masa-per-site-domination``, ``ar-run-masa-twosite-general-coupling``).
    """
    return not any(n["kind"] == "claim" and not n.get("unscored") for n in tree["nodes"])


def run_scoreable(tree: dict) -> bool:
    """Complement of :func:`run_excluded`: the run has at least one scored claim."""
    return not run_excluded(tree)


def pool_exclusion(trees: list) -> tuple[list, list]:
    """Split a candidate pool into ``(kept, excluded)`` by the K3 pool rule.

    ``excluded`` is the set of runs with no scored claim; its member set is named by
    the callers, never reduced to its size.
    """
    kept, excluded = [], []
    for t in trees:
        (excluded if run_excluded(t) else kept).append(t)
    return kept, excluded


def excluded_member_set(trees: list) -> list:
    """The run **names** of an excluded set, so the member set is printable."""
    return sorted(pathlib.Path(t.get("run", "")).name for t in trees)


# --------------------------------------------------------------- reference policies
#
# These are *reference* policies, the "named reference policies" S3 quantifies over.
# Each observes only the revealed frontier -- none of them can see an unrevealed node,
# by construction, because the observation they are handed contains nothing else.


def policy_stop(_obs):
    """The null policy: reveal nothing, stop at once. ``V = 0``."""
    return ([], True)


def policy_serial(obs):
    """One node per round: the smallest-id frontier node that is not the root."""
    cands = [i for i in obs["frontier"] if i != T.ROOT_ID] or obs["frontier"]
    return ([cands[0]] if cands else [], False)


def policy_fanout(obs):
    """Every frontier node at once, capped by ``W`` inside :func:`evaluate`."""
    return (list(obs["frontier"]), False)


def policy_after(rounds: int):
    """Fan out for ``rounds`` rounds, then stop. A family, for the sweep."""
    def p(obs):
        if obs["round"] >= rounds:
            return ([], True)
        return (list(obs["frontier"]), False)
    return p


def with_ghost(inner, ghost_id: str):
    """Wrap a policy so it *also* names ``ghost_id`` every round.

    The K5 tooth's input: the named id is never recorded, so the walk must ignore it
    and the objective must come out identical.
    """
    def p(obs):
        selected, stop = inner(obs)
        return (list(selected) + [ghost_id], stop)
    return p


def policy_open_one(obs):
    """Open **one** branch per round, then stop: the paper's root transition, isolated.

    Under ``root_open="one"`` this reveals exactly one root child per round, so a run
    with ``m`` root children needs ``m`` rounds -- which is what makes the branch count
    a decision. Under ``root_open="all"`` the same policy drains every root child in
    its first round, so the pair ``(policy, root_open)`` is the thing being tested, not
    the policy alone.
    """
    if T.ROOT_ID in obs["frontier"]:
        return ([T.ROOT_ID], False)
    return ([], True)


def policy_root_then_refine(obs):
    """Open a branch while any remains, then refine the smallest frontier node.

    The paper's "opens a root or refines the next cell of an already-open branch",
    written as the simplest policy that does both.
    """
    if T.ROOT_ID in obs["frontier"]:
        return ([T.ROOT_ID], False)
    cands = [i for i in obs["frontier"] if i != T.ROOT_ID]
    return (cands[:1], False)


def policy_batched(inner, W: int):
    """Take up to ``W`` cells per round from ``inner``'s selection.

    Used to make the parallelism term bite: with ``inner`` fanning out, this fills
    batches and drives ``parallel_penalty`` toward ``1/W``.
    """
    def p(obs):
        selected, stop = inner(obs)
        if T.ROOT_ID in selected and T.ROOT_ID in obs["frontier"]:
            selected = [i for i in selected if i != T.ROOT_ID][:max(0, W - 1)] + [T.ROOT_ID]
        return (list(selected)[:W], stop)
    return p


REFERENCE_POLICIES = {
    "stop": policy_stop,
    "serial": policy_serial,
    "fanout": policy_fanout,
    "fanout_after_1": policy_after(1),
    "fanout_after_2": policy_after(2),
    "open_one": policy_open_one,
    "root_then_refine": policy_root_then_refine,
}


# ------------------------------------------------------------------ the walk


def _indexes(tree: dict) -> tuple[dict, dict]:
    nodes = {n["id"]: n for n in tree["nodes"]}
    children: dict[str, list[str]] = {}
    for n in tree["nodes"]:
        if n.get("parent") is not None:
            children.setdefault(n["parent"], []).append(n["id"])
    for k in children:
        children[k].sort()
    return nodes, children


def frontier(revealed: set, children: dict) -> set:
    """The extensible set ``{root} ∪ leaves`` of the revealed subtree.

    "Leaf" here means a node that has been *selected but not yet expanded* -- a
    revealed node with at least one recorded child still unrevealed. That is the
    only reading under which the walk makes progress: a node whose children are all
    revealed has nothing left to return, so offering it again would stall the walk
    (and did, in the first version of this function, which read "leaf" as "no
    revealed children"). The root is offered unconditionally -- the paper's
    ``{root} ∪ leaves`` -- but selecting it once it is expanded reveals nothing and
    is dropped by :func:`evaluate`'s progress guard rather than stalling.
    """
    out = {T.ROOT_ID}
    for nid in revealed:
        if any(c not in revealed for c in children.get(nid, [])):
            out.add(nid)
    return out


def evaluate(policy, tree: dict, *, b1, b2, W: int = 4, max_rounds: int = 10_000,
             root_open: str = "one") -> dict:
    """Walk ``policy`` over ``tree`` and return the objective and its ledger.

    ``policy`` is called with an observation ``{"round", "frontier", "revealed",
    "nodes"}`` that holds **only revealed nodes**, and returns ``(selected_ids,
    stop)``. ``selected_ids`` is intersected with the frontier before anything is
    revealed, so an unrecorded or out-of-order id costs the policy nothing and is
    recorded as ``ignored`` in the trace.

    ``root_open`` is the paper's root transition, and its default is the paper's rule.
    Section 3 states it exactly: *"For ``v = r``, replay returns the earliest-created
    child of ``r`` outside :math:`\\mathcal{T}^{m,k}`, opening one previously
    unrevealed branch"*, whereas for ``v \\neq r`` it returns *"``v``'s unique
    recorded child, if one exists"*. So selecting the root **opens one branch**, not
    all of them -- which is what makes "how many directions to open" a decision a
    policy can get right or wrong. ``root_open="all"`` restores the earlier behaviour
    (every unrevealed root child at once, i.e. branch count is not a decision); it is
    kept because results scored under it are on record, and the mode in force is
    printed by every caller and returned as ``root_open`` here, so a change of rule
    cannot pass unnoticed.

    ``best`` is the best score among the **scored claims** revealed; a revealed
    unscored claim is listed in ``unscored_revealed`` and never contributes to
    ``best``. If the whole tree has no scored claim the run is unscoreable and
    ``best``/``V`` are ``None`` -- the run belongs out of the pool, not in it with a
    fabricated zero (see :func:`pool_exclusion`).
    """
    if root_open not in ("one", "all"):
        raise ReplayError(f"root_open must be 'one' or 'all', not {root_open!r}")
    nodes, children = _indexes(tree)
    b1 = Fraction(b1)
    b2 = Fraction(b2)
    revealed = {T.ROOT_ID}
    rounds = 0
    trace: list[dict] = []
    best_so_far = None
    while rounds < max_rounds:
        front = frontier(revealed, children)
        obs = {
            "round": rounds,
            "frontier": sorted(front),
            "revealed": sorted(revealed),
            "nodes": {i: nodes[i] for i in sorted(revealed)},
        }
        selected, stop = policy(obs)
        if stop:
            break
        honoured = [i for i in selected if i in front][:W]
        ignored = [i for i in selected if i not in front]
        if not honoured:
            break
        newly: list[str] = []
        for i in honoured:
            kids = [c for c in children.get(i, []) if c not in revealed]
            if i == T.ROOT_ID and root_open == "one":
                # The paper's rule: the *earliest-created* unrevealed child, so one
                # round at the root opens exactly one branch.
                kids = kids[:1]
            for c in kids:
                revealed.add(c)
                newly.append(c)
        if not newly:
            # A round that revealed nothing is a round spent on an already-expanded
            # node; it is not counted, because counting it would deflate kbar and
            # change the objective for a reason that has nothing to do with the
            # policy. Without this guard the walk also never terminates: the root is
            # offered unconditionally and re-selecting it would loop forever.
            break
        rounds += 1
        scored_now = [nodes[i]["score"] for i in revealed
                      if nodes[i]["kind"] == "claim" and not nodes[i].get("unscored")]
        if scored_now:
            m = max(scored_now)
            best_so_far = m if best_so_far is None else max(best_so_far, m)
        trace.append({"round": rounds, "selected": honoured, "ignored": ignored,
                      "revealed": sorted(newly), "batch": len(honoured),
                      # `probes_after` is the count of revealed **cells** (every revealed
                      # non-root node), which is the paper's probe: "Each revealed cell
                      # costs one probe." It is deliberately the same quantity
                      # `parallel_penalty` divides by -- using attempts here instead made
                      # the auc's x-axis and the penalty's denominator two different
                      # things, which is how a normalised area came out 0 on a tree that
                      # had obviously attained something.
                      "probes_after": sum(1 for i in revealed if i != T.ROOT_ID),
                      "attempts_after": sum(1 for i in revealed
                                            if nodes[i]["kind"] == "exec"),
                      "best_after": best_so_far})
    N = sum(1 for i in revealed if nodes[i]["kind"] == "exec")
    # `best` is a max over *scored claims* only. An unscored claim (declared == 0)
    # is excluded, so a run whose every claim is unscored has no `best` at all --
    # `max ∅` is undefined -- and is dropped from the pool instead of being entered
    # as a run that scored zero. That is the whole point of carrying `unscored`.
    scored_revealed = [nodes[i]["score"] for i in revealed
                       if nodes[i]["kind"] == "claim" and not nodes[i].get("unscored")]
    unscored_revealed = sorted(i for i in revealed
                               if nodes[i]["kind"] == "claim" and nodes[i].get("unscored"))
    scoreable = run_scoreable(tree)
    if scoreable:
        best = max(scored_revealed, default=0)
        kbar = Fraction(N, rounds) if rounds else Fraction(0)
        vmax = max(Fraction(1), kbar)
        V = Fraction(best) - b1 * N + b2 * N / vmax
    else:
        best = None
        kbar = None
        vmax = None
        V = None
    return {
        "best": best,
        "N": N,
        # `cells` is the paper's *probe* count -- every revealed non-root node, the
        # quantity B.2 charges one probe each. It is carried beside `N` (the revealed
        # exec nodes, i.e. attempts) because in this engine the two differ, and
        # `parallel_penalty` must divide by the paper's quantity, not the ledger's.
        "cells": len(revealed) - 1,
        "rounds": rounds,
        "kbar": kbar,
        "max_1_kbar": vmax,
        "V": V,
        "root_open": root_open,
        "run_scoreable": scoreable,
        "unscored_revealed": unscored_revealed,
        "revealed": sorted(revealed),
        "ignored": sorted({i for t in trace for i in t["ignored"]}),
        "trace": trace,
    }


def score_pair(policy_a, policy_b, tree: dict, *, b1, b2, W: int = 4,
               root_open: str = "one") -> dict:
    """Score two policies and assert the prefix-only property on the pair.

    Used for the K5 tooth: policy B is policy A plus one extra id that was never
    recorded. Their ``V`` must be *equal* and their revealed node sets must be
    *equal*; both are returned so the equality is printed, not asserted silently.
    """
    a = evaluate(policy_a, tree, b1=b1, b2=b2, W=W, root_open=root_open)
    b = evaluate(policy_b, tree, b1=b1, b2=b2, W=W, root_open=root_open)
    return {
        "A": a, "B": b,
        "same_V": a["V"] == b["V"],
        "same_revealed": a["revealed"] == b["revealed"],
        "reported_ignored": b["ignored"],
        "root_open": root_open,
    }


# --------------------------------------------------------------- the objective


def volume_coefficient(kbar, b1, b2) -> dict:
    """The coefficient of ``N`` in ``V``, in both the criterion's form and the true one.

    With ``k = max(1, kbar)``::

        V = best - b1*N + b2*N/k  =  best + N * (b2/k - b1)

    so the coefficient that actually decides whether the objective prefers more
    attempts is ``b2/k - b1``. K4 names the coefficient ``b2 - b1/kbar`` instead.
    The two are equal only at ``k = 1``, and **they disagree in sign** for every
    ``k > 1`` -- so a sweep that prints the criterion's form and reads its sign
    would report "more attempts is better" while the objective it implements
    prefers fewer. Both are returned here, and :func:`crossover` reports which one
    governs. This is a defect of the criterion, reported as such in the unit's R.md;
    it is not silently repaired by dropping the criterion's form.
    """
    b1 = Fraction(b1)
    b2 = Fraction(b2)
    kbar = Fraction(kbar)
    k = max(Fraction(1), kbar)
    true_coeff = b2 / k - b1
    named_coeff = b2 - b1 / k if kbar > 0 else None
    return {
        "kbar": kbar, "max_1_kbar": k,
        "coefficient_true": true_coeff,
        "coefficient_criterion_named": named_coeff,
        "prefers_more_attempts": true_coeff > 0,
        "agrees_at": "k=1 only",
    }


def crossover(b1, b2=None, kbar_grid=None) -> dict:
    """The value of ``kbar`` (or of ``b2``) at which the objective flips preference.

    At equal ``best`` and fixed ``k = max(1, kbar)`` the objective prefers more
    attempts iff ``b2/k - b1 > 0``, i.e. iff ``b2 > b1*k``. Inverted, at fixed
    ``b1, b2`` the flip is at ``k = b2/b1`` (so nothing flips once ``kbar >= b2/b1``).
    The criterion's named coefficient would put the flip at ``kbar = b1/b2`` -- the
    reciprocal -- which is the false verdict this reports.
    """
    b1 = Fraction(b1)
    out = {"b1": b1, "governing": "coefficient_true = b2/max(1,kbar) - b1",
           "flip": "objective prefers more attempts iff b2 > b1*max(1,kbar)",
           "governing_flip_kbar": None, "criterion_flip_kbar": None}
    if b2 is not None:
        b2 = Fraction(b2)
        out["b2"] = b2
        if b1 != 0:
            out["governing_flip_kbar"] = b2 / b1
        if b2 != 0:
            out["criterion_flip_kbar"] = b1 / b2
    if kbar_grid is not None:
        rows = []
        for kb in kbar_grid:
            rows.append(volume_coefficient(kb, b1, b2 if b2 is not None else 0))
        out["grid"] = rows
    return out


# ------------------------------------------------- the objective the paper runs
#
# Eq. (1) of the paper (``V = best - b1*N + b2*N/max(1,kbar)``) is the objective the
# *text* states. The objective the *implementation* ranks with is stated in
# Appendix B.2, in the prompt given to the policy-development agent, and it is a
# different function:
#
#     pareto.reward = pareto.auc - lambda * parallel_penalty
#
# where ``pareto.auc`` "rewards reaching high per-trace attainment with few total
# probes" and ``parallel_penalty`` "is the mean of effective_sequential_rounds /
# total_probes over the sweep. For a batch of size k with W = max_parallelism
# workers, it costs one decision round and ceil(k/W) effective sequential rounds. A
# serial policy has penalty near 1; useful full batches approach 1/W."
#
# Both are kept and both are printed. Neither replaces the other: Eq. (1) is what the
# paper's prose promises, ``pareto.reward`` is what its code ranks by, and a sweep
# that reports an optimum under one while the other governs is reporting the
# objective's bias rather than the policies' quality.
#
# WHAT IS THE PAPER'S AND WHAT IS MINE, stated here so it is not discovered later:
#   * ``effective_sequential_rounds`` and ``parallel_penalty`` are the paper's, verbatim
#     (ceil(k/W); ratio to total probes; 1 for serial, 1/W for full batches).
#   * ``attainment_curve`` and the normalisation in :func:`pareto_auc` are **mine**.
#     The paper names ``pareto.auc`` and its intent but does not define the quadrature;
#     this one is chosen so the ideal is exactly 1 (final attainment reached at the
#     first probe) and so every verdict-dependent number stays in ``Fraction``.
#   * ``lam`` is a caller's parameter: the paper does not fix it.


def effective_sequential_rounds(trace: list, W: int) -> int:
    """``sum over rounds of ceil(batch / W)`` -- the paper's cost in *sequential* rounds.

    A batch of ``k`` cells on ``W`` workers costs one **decision** round but
    ``ceil(k/W)`` **effective sequential** rounds, which is what makes parallelism
    visible to the objective. Calibrated on hand cases before use: a trace of five
    single-cell rounds at ``W=4`` gives 5, and two full batches of four gives 2.

    **A consequence worth stating, because it bounds how much this term can do:** the
    paper's feasible batch set is ``|C| <= W``, and under that cap ``ceil(k/W) == 1``
    for every legal batch. So on any trajectory this engine can produce,
    ``effective_sequential_rounds`` equals the number of nonempty rounds and
    :func:`parallel_penalty` reduces exactly to ``rounds / probes``. The ``ceil`` bites
    only if a batch is allowed to exceed ``W`` -- which is precisely why the two are
    kept apart and printed apart: a reader who sees ``ceil(k/W)`` and assumes it is
    doing work under the cap would be reading a load-bearing formula into a no-op.
    """
    if W < 1:
        raise ReplayError(f"W must be >= 1, not {W}")
    total = 0
    for row in trace:
        k = int(row.get("batch", len(row.get("selected", []))))
        if k > 0:
            total += -(-k // W)          # ceil, on ints, no float rounding
    return total


def parallel_penalty(result: dict, W: int) -> Fraction:
    """``effective_sequential_rounds / total_probes``: near 1 serial, near ``1/W`` batched.

    ``total_probes`` is the number of **revealed cells** -- the paper's own accounting,
    from B.2: *"Each revealed cell costs one probe."* That is **not** the ledger's ``N``:
    ``N`` is the revealed ``exec`` nodes (the *attempts*), while a cell is any revealed
    node. In the paper's world the two coincide, because every cell is a
    generation-evaluation attempt. In this engine they do not: a ``dispatch`` node is a
    decision record and a ``claim`` node is a verdict, and a round can reveal those
    without revealing any attempt at all.

    Measured, and the reason this distinction is written down rather than assumed: with
    the penalty taken over ``N`` instead of over cells, the serial policy's mean penalty
    on the corpus is **4.465** (3770 decision rounds against 1747 attempts) and it
    exceeds 1 on **335 of 372** trees -- outside the paper's stated ``[1/W, 1]`` range,
    which would invite the reading that the formula is wrong when in fact the
    denominator was. Over cells it is a ratio of rounds to revealed cells, and since
    every counted round reveals at least one new cell it is **at most 1 by
    construction**.

    A walk that reveals nothing has no penalty by definition here (and its reward is
    undefined upstream, because an unscoreable run is out of the pool).
    """
    probes = int(result.get("cells", result.get("N") or 0) or 0)
    if probes == 0:
        return Fraction(0)
    return Fraction(effective_sequential_rounds(result.get("trace") or [], W), probes)


def attainment_curve(result: dict) -> list:
    """``[(probes_spent, best_attained)]``, the frontier ``pareto.auc`` integrates.

    The x-axis is **probes = revealed cells**, the same quantity
    :func:`parallel_penalty` divides by, because both come from the one sentence in
    B.2 -- *"Each revealed cell costs one probe"*. Right-continuous by construction: an
    attainment counts from the probe that produced it, never before. ``None``
    attainment (nothing scored yet) is carried as ``None`` and treated as 0 by
    :func:`pareto_auc`, so a policy is never *credited* for a score it has not yet
    revealed.
    """
    pts = [(0, None)]
    for row in result.get("trace") or []:
        pts.append((int(row.get("probes_after") or 0), row.get("best_after")))
    return pts


def pareto_auc(result: dict) -> dict:
    """The area under the attainment-vs-probes step curve, normalised to ``[0, 1]``.

    A purely ordinal reading of "high attainment with few total probes": the ideal
    trajectory reaches its final attainment on the first probe and scores exactly
    ``1``; a trajectory that only reaches it at the last probe scores ``1/N``. **This
    normalisation is mine** (see the note above): the paper names ``pareto.auc`` and
    its intent, not the quadrature.

    Exact arithmetic throughout -- the value is a ``Fraction``, because a ranking
    turns on it.
    """
    pts = attainment_curve(result)
    total_probes = int(pts[-1][0]) if pts else 0
    final = None
    for _p, b in pts:
        if b is not None:
            final = b if final is None else max(final, b)
    if not total_probes or final is None or final == 0:
        return {"auc": Fraction(0), "points": pts, "total_probes": total_probes,
                "final_attainment": final,
                "normaliser": "final_attainment * total_probes",
                "why": ("no probe, no attainment, or final attainment 0: the curve has "
                        "no area to normalise")}
    area = Fraction(0)
    prev_probes, prev_best = 0, 0
    for p, b in pts:
        if b is None:
            b = prev_best
        area += Fraction(p - prev_probes) * Fraction(b)
        prev_probes, prev_best = p, b
    norm = Fraction(final) * Fraction(total_probes)
    return {"auc": area / norm, "area": area, "normaliser": norm, "points": pts,
            "total_probes": total_probes, "final_attainment": final,
            "why": "area under the right-continuous attainment step / (final * probes)"}


def paper_reward(result: dict, *, W: int, lam) -> dict:
    """``pareto.reward = pareto.auc - lambda * parallel_penalty`` (paper Appendix B.2)."""
    lam = Fraction(lam)
    auc = pareto_auc(result)
    pen = parallel_penalty(result, W)
    return {
        "reward": auc["auc"] - lam * pen,
        "auc": auc["auc"],
        "parallel_penalty": pen,
        "effective_sequential_rounds": effective_sequential_rounds(result.get("trace") or [], W),
        "probes": int(result.get("cells", result.get("N") or 0) or 0),
        "attempts": int(result.get("N") or 0),
        "W": W,
        "lambda": lam,
        "objective": "pareto.reward = pareto.auc - lambda * parallel_penalty",
    }


def sweep_paper_reward(candidates: list, pool: list, *, W: int, lam, root_open: str = "one") -> dict:
    """The paper's ``V^m`` -- the mean reward over the fixed history -- per candidate.

    Section 3: *"The evaluation score of policy version ``pi^m_t`` is its average
    replay score across the fixed history, ``V^m = (1/t) sum_i V^m_i``"*, and the next
    online policy is ``pi_{t+1} = pi^{m*}`` with ``m* = argmax_m V^m``. So selection is
    on the **average over every recorded world**, which is what this returns, with the
    incumbent included so the ``V^{m*} >= V^0`` guarantee has a candidate to hold on.
    """
    out = {}
    for name, policy in candidates:
        per = []
        for tree in pool:
            r = evaluate(policy, tree, b1=0, b2=0, W=W, root_open=root_open)
            per.append((tree.get("run"), paper_reward(r, W=W, lam=lam)))
        total = sum((p[1]["reward"] for p in per), Fraction(0))
        out[name] = {
            "mean_reward": total / len(pool) if pool else Fraction(0),
            "mean_auc": (sum((p[1]["auc"] for p in per), Fraction(0)) / len(pool)
                         if pool else Fraction(0)),
            "mean_parallel_penalty": (sum((p[1]["parallel_penalty"] for p in per), Fraction(0))
                                      / len(pool) if pool else Fraction(0)),
            "per_run": per,
        }
    return out


# ------------------------------------------------------------- the beta knob (B.2)
#
# The paper's ``beta`` is *one scalar* with **three roles, not to be conflated**:
#   1. within one episode it is **fixed** -- every behavioural threshold is routed
#      through one schedule; high beta = more width, deeper patience, weaker pruning;
#      low beta = fewer probes, earlier stagnation stops, stronger pruning;
#   2. during offline evaluation it is **swept** over a fixed grid, to measure whether
#      the policy exposes a real attainment/work/parallelism trade-off at all;
#   3. when the next policy version is proposed, a **default beta is baked in** from
#      evidence of earlier *live* cycles and their sweeps.
# This module keeps 1 and 3 as pure functions. It does **not** implement 2 as an
# online adaptive loop: adapting beta inside ``solve()`` is the thing the paper
# forbids, so nothing here reads an observation to change beta mid-episode.

#: ``{probe_ratio, depth_ratio}`` -- the thresholds a policy routes decisions through.
#: All of them are **ratios of the prefix's own statistics** (never absolute scores,
#: which the paper forbids). The *directions* are the paper's (more patience with
#: beta); the constants are mine, because the paper names no numbers.
def beta_schedule(beta, *, W: int = 4) -> dict:
    """Map one ``beta`` to the thresholds a policy uses, monotonically in patience.

    Monotone by construction, and that is the property to test: as beta rises,
    ``stagnation_rounds`` and ``prune_floor`` rise (more patience, weaker pruning) and
    ``fanout_target`` rises toward ``W`` (more width). Calibrated on hand cases first:
    at ``beta=0`` the schedule must have ``fanout_target == 1`` and at ``beta=1`` it
    must have ``fanout_target == W``, ``prune_floor == 0`` and the longest patience.
    """
    b = Fraction(beta)
    if b < 0 or b > 1:
        raise ReplayError(f"beta must lie in [0,1], not {beta!r}")
    return {
        "beta": b,
        "fanout_target": max(1, int(round(1 + (W - 1) * float(b)))),
        "stagnation_rounds": 1 + int(round(9 * float(b))),
        "prune_floor": Fraction(1, 1) - b,          # weak scores tolerated more as beta rises
        "prune_hold_attempts": 1 + int(round(4 * float(b))),
        "recovery_allowed": b >= Fraction(1, 2),    # at most one recovery, always <= 1 slot
        "reserve_patience": 1 + int(round(3 * float(b))),
        "absolute_cutoffs": False,
        "note": ("thresholds are ratios/rounds relative to the prefix; `absolute_cutoffs` is "
                 "False by construction, which is the paper's 'never use absolute score cutoffs'"),
    }


def default_beta(history: list) -> dict:
    """The paper's cross-cycle rule for the **baked-in** default beta (role 3).

    ``history`` is oldest-first, one entry per completed **live** cycle::

        {"live_best": float, "beta": float,
         "sweep": [{"beta": float, "attainment": float, "work": float,
                    "parallel_penalty": float}, ...]}

    The four rules are applied in the paper's own order and the one that fired is
    named in the result, so a reader can audit the decision rather than trust it:

    1. live best is still improving -> keep the prior default beta unless its own sweep
       clearly shows a better nearby beta;
    2. live best has plateaued, and a higher beta reaches higher attainment for a
       reasonable work/parallelism cost -> raise by a small step (0.1-0.2, clamped to
       [0,1]);
    3. a high default beta has already been tried through a plateau and high-beta sweep
       points add work without higher attainment -> lower it by a small step;
    4. history insufficient or evidence conflicting -> a moderately exploratory 0.6.

    Also enforced as a **refusal**: the default may not be chosen as the smallest beta
    that reaches a frozen trace's known ceiling -- that is replay's ceiling, not live
    evidence, and the paper says so explicitly.
    """
    if len(history) < 2:
        return {"beta": 0.6, "rule": 4, "action": "bootstrap",
                "reason": "fewer than two live cycles: evidence is insufficient, so a "
                          "moderately exploratory 0.6 is baked in rather than guessing"}

    prior = float(history[-1]["beta"])
    last_best = float(history[-1]["live_best"])
    prev_best = float(history[-2]["live_best"])
    sweep = history[-1].get("sweep") or []
    plateaued = last_best <= prev_best
    improving = last_best > prev_best

    if improving:
        better_near = [s for s in sweep
                       if abs(float(s["beta"]) - prior) <= 0.2
                       and float(s["attainment"]) > float(history[-1]["live_best"])
                       and float(s["work"]) <= float(history[-1].get("work", float("inf")))]
        if better_near:
            pick = max(better_near, key=lambda s: float(s["beta"]))
            return {"beta": max(0.0, min(1.0, float(pick["beta"]))), "rule": 1,
                    "action": "keep-nearby",
                    "reason": (f"live best still improving ({prev_best} -> {last_best}) and the "
                               f"cycle's own sweep shows beta={pick['beta']} reaching "
                               f"{pick['attainment']} at no more work: take the nearby point")}
        return {"beta": prior, "rule": 1, "action": "keep",
                "reason": (f"live best still improving ({prev_best} -> {last_best}) and no nearby "
                           f"sweep point beats it: keep the baked-in beta {prior}")}

    if plateaued:
        tried_high = [h for h in history if float(h["beta"]) >= 0.8]
        high_adds_work = [s for s in sweep
                          if float(s["beta"]) >= 0.8 and float(s["attainment"]) <= last_best]
        if tried_high and high_adds_work and float(history[-1]["beta"]) >= 0.8:
            return {"beta": max(0.0, min(1.0, prior - 0.1)), "rule": 3,
                    "action": "lower",
                    "reason": (f"a high default beta ({prior}) has already been carried through a "
                               f"plateau and the high-beta sweep points add work "
                               f"({len(high_adds_work)} of them) without higher attainment: lower it")}
        higher = [s for s in sweep
                  if float(s["beta"]) > prior and float(s["attainment"]) > last_best]
        if higher:
            pick = min(higher, key=lambda s: float(s["beta"]))
            cost_ok = (float(pick.get("work", 0)) <= 2 * float(history[-1].get("work", 1) or 1)
                       and float(pick.get("parallel_penalty", 0)) <= 1.0)
            if cost_ok:
                step = 0.1 if float(pick["beta"]) - prior > 0.2 else 0.2
                return {"beta": max(0.0, min(1.0, prior + step)), "rule": 2,
                        "action": "raise",
                        "reason": (f"live best has plateaued ({prev_best} -> {last_best}) and the "
                                   f"sweep reaches higher attainment ({pick['attainment']}) at a "
                                   f"reasonable cost: raise by a small step")}
            return {"beta": prior, "rule": 4, "action": "conflict",
                    "reason": ("plateaued, and the only higher-attainment sweep points cost more "
                               "work than is reasonable: evidence conflicts, so hold at the "
                               "moderately exploratory default rather than pretend the replay "
                               "ceiling is a live stopping signal")}
        return {"beta": prior, "rule": 4, "action": "conflict",
                "reason": (f"plateaued ({prev_best} -> {last_best}) with no sweep point reaching "
                           f"higher attainment: no evidence about which way to move beta")}

    return {"beta": prior, "rule": 4, "action": "conflict",
            "reason": "the recorded history does not fall in the paper's rule set"}


# ---------------------------------------------------- grid planning (B.2, required)
#
# The paper makes this **mandatory**: every proposed policy must implement
# ``plan_grid(context) -> GridPlan`` and it "must always return a non-None GridPlan".
# It runs *before* a new live grid is created, must never inspect a current episode's
# outcomes, and its answer is the runtime bound -- "controller thresholds may use
# less, but can never create branches or attempts beyond the effective plan".

#: The five evidence cases, in the paper's order, as a table a reader can check.
GRID_RULES = (
    ("many_roots_improve_early", "increase width, reduce/hold depth"),
    ("late_gains_on_few_directions", "reduce/hold width, increase depth"),
    ("all_plateau_while_classes_uncovered", "increase width"),
    ("hard_failures_or_redundancy", "reduce width and depth conservatively"),
    ("insufficient_or_conflicting", "explicit conservative bootstrap plan"),
)


def plan_grid(context: dict) -> dict:
    """The paper's width-vs-depth decision, as one deterministic function.

    ``context`` carries only prefix-safe facts (the paper's list): completed earlier
    live manifests (``history``), the fallback and hard caps (``fallback_branch_count``,
    ``fallback_refine_count``, ``hard_max_branch_count``, ``hard_max_refine_count``,
    ``worker_cap``) and the replay structural support fields
    (``trace_branch_count``, ``trace_refine_count``). It deliberately cannot see a
    current episode's outcomes -- there is no parameter through which they could be
    passed, which is how "never inside ``plan_grid``" is enforced structurally rather
    than by a promise.

    Every path returns a plan with a factual ``reason``; an empty history returns the
    conservative bootstrap plan explicitly rather than ``None`` or a default.
    """
    hmax_w = int(context.get("hard_max_branch_count") or 1)
    hmax_r = int(context.get("hard_max_refine_count") or 0)
    wcap = int(context.get("worker_cap") or hmax_w)
    fb_w = int(context.get("fallback_branch_count") or 1)
    fb_r = int(context.get("fallback_refine_count") or 0)
    hist = context.get("history") or []

    def plan(w, r, rule, reason):
        w = max(1, min(w, hmax_w))
        r = max(0, min(r, hmax_r))
        out = {"branch_count": w, "refine_count": r, "rule": rule, "reason": reason}
        out.update(replay_support(out, context))
        return out

    if not hist:
        return plan(fb_w, fb_r, GRID_RULES[4][0],
                    "no completed live cycle yet: an explicit conservative bootstrap plan "
                    "derived from the caller's fallback, not an inherited stub")

    latest = hist[-1]
    early_roots = latest.get("roots_that_improved_early")
    late_directions = latest.get("directions_with_late_gains")
    plateaued_all = latest.get("all_directions_plateaued")
    uncovered = latest.get("uncovered_direction_classes")
    hard = latest.get("hard_unrecoverable_count")
    redundant = latest.get("redundant_direction_count")
    prev_w = int(latest.get("planned_branch_count") or fb_w)
    prev_r = int(latest.get("planned_refine_count") or fb_r)

    if hard or redundant:
        return plan(max(1, prev_w - 1), max(0, prev_r - 1), GRID_RULES[3][0],
                    f"repeated hard failures ({hard or 0}) or redundant directions "
                    f"({redundant or 0}) in the last cycle: reduce both conservatively")
    if plateaued_all and uncovered:
        return plan(min(hmax_w, wcap, prev_w + 1), prev_r, GRID_RULES[2][0],
                    "every explored direction has plateaued after sufficient depth while "
                    f"{uncovered} direction class(es) remain uncovered: increase width")
    if late_directions:
        return plan(prev_w, min(hmax_r, prev_r + 1), GRID_RULES[1][0],
                    f"{late_directions} direction(s) delivered their gains late: hold width "
                    "and increase depth")
    if early_roots:
        return plan(min(hmax_w, wcap, prev_w + 1), prev_r, GRID_RULES[0][0],
                    f"{early_roots} semantically distinct root(s) improved early while deeper "
                    "refinements stalled: increase width and hold depth")
    return plan(fb_w, fb_r, GRID_RULES[4][0],
                "history present but neither case fires (evidence insufficient or "
                "conflicting): explicit conservative bootstrap plan")


def replay_support(plan: dict, context: dict) -> dict:
    """Is this plan inside what the frozen trace can support *in replay*?

    Paper: *"In replay, a requested plan beyond the frozen trace's
    ``context.trace_branch_count`` or ``context.trace_refine_count`` is out of support
    and cannot earn replay reward."* This is the rule that keeps a plan from being
    credited for a grid the world does not contain -- the same class of defect as
    crediting a policy for a branch the incumbent never reached.
    """
    tb = context.get("trace_branch_count")
    tr = context.get("trace_refine_count")
    if tb is None or tr is None:
        return {"in_support": None,
                "support_reason": "no frozen trace shape given, so support is undetermined "
                                  "(not 'in support')"}
    out_of = []
    if int(plan["branch_count"]) > int(tb):
        out_of.append(f"branch_count {plan['branch_count']} > trace {tb}")
    if int(plan["refine_count"]) > int(tr):
        out_of.append(f"refine_count {plan['refine_count']} > trace {tr}")
    return {"in_support": not out_of,
            "support_reason": ("within the frozen trace's grid" if not out_of
                               else "out of support: " + "; ".join(out_of)
                               + " -- such a plan cannot earn replay reward")}


# -------------------------------------------- failure classes and the batch (B.2)
#
# The paper's success semantics are **not** "it worked": *"an evaluated observation
# with ``error is None`` and ``fail_class == "ok"`` is a successful evaluation, even
# when ``valid == False``"*. Everything below follows from that one sentence plus the
# four classes the prompt names and the four closure rules it states.

#: The four classes, in the prompt's order.
FAIL_CLASSES = ("hard_unrecoverable", "repairable", "weak_but_underexplored",
                "repeatedly_unpromising")

#: Failures the prompt names as *normally repairable*.
REPAIRABLE_FAIL_CLASSES = ("output_correctness_mismatch", "shared_memory_resource_limits",
                           "variable_code_error", "mask_layout_shape_error")


def is_successful_evaluation(obs: dict) -> bool:
    """The paper's success semantics, in one place.

    *"an evaluated observation with ``error is None`` and ``fail_class == "ok"`` is a
    successful evaluation, even when ``valid == False`` or ``n_valid``/``n_total`` are
    unavailable. Never label it repairable solely because ``valid`` is false."*
    """
    return obs.get("error") is None and obs.get("fail_class") == "ok"


def classify_branch(observations: list, *, sufficient_valid_evidence: bool = False) -> dict:
    """Classify the current failure episode of one branch (four classes, with reasons).

    The rules, each from the prompt:

    * a later **success reopens** the branch and cancels closure based on an earlier
      failure -- so this looks at the *current* episode, not at the branch's history;
    * ``n_valid == 0`` and ``branch_failed_hard`` are **signals, not unconditional
      closure**: ``fail_class`` and ``error`` decide;
    * ``compile_other`` alone is **not** permanently hard;
    * output/correctness mismatch, shared-memory/resource limits, and
      variable/code, mask/layout/shape errors are **normally repairable**, and
      *"do not infer algorithmic failure from one such error"*.
    """
    if not observations:
        return {"class": "weak_but_underexplored", "reason": "no observation yet"}
    last_success = max((i for i, o in enumerate(observations)
                        if is_successful_evaluation(o)), default=None)
    episode = observations[(last_success + 1 if last_success is not None else 0):]
    if not episode:
        return {"class": None, "reason": "the latest successful evaluation is the last event: "
                                         "the branch is open, not closed"}
    obs = episode[-1]
    fc = obs.get("fail_class")
    if fc in REPAIRABLE_FAIL_CLASSES:
        return {"class": "repairable",
                "reason": f"fail_class={fc!r} is named as normally repairable; one such error "
                          "is not algorithmic failure"}
    if fc == "compile_other":
        return {"class": "repairable",
                "reason": "compile_other alone is not permanently hard"}
    if obs.get("n_valid") == 0 and fc not in ("env_dependency", "environment"):
        if len(episode) >= 2 and sufficient_valid_evidence:
            return {"class": "repeatedly_unpromising",
                    "reason": f"{len(episode)} consecutive failures of the same branch with "
                              "sufficient valid evidence: repeatedly unpromising"}
        return {"class": "weak_but_underexplored",
                "reason": "n_valid == 0 is a signal, not an unconditional closure: this is a "
                          "repairable zero-valid failure unless the environment is at fault"}
    if fc in ("env_dependency", "environment"):
        return {"class": "hard_unrecoverable",
                "reason": f"fail_class={fc!r} is an environment/dependency failure, which the "
                          "prompt separates from a repairable zero-valid failure"}
    if sufficient_valid_evidence and len(episode) >= 3:
        return {"class": "repeatedly_unpromising",
                "reason": f"{len(episode)} failures with sufficient valid evidence"}
    return {"class": "weak_but_underexplored",
            "reason": "evidence is not yet sufficient to close this frontier"}


def update_closed(closed: set, observations_by_branch: dict, *,
                  sufficient_valid_evidence=None) -> tuple:
    """Apply the closure rules to a set of closed branches, and report what reopened.

    A branch is closed only for ``hard_unrecoverable`` or ``repeatedly_unpromising``,
    and **a later successful result reopens it**. ``reopened`` is returned as a member
    set, because "nothing reopened" and "reopening was not evaluated" are different
    statements and only the member set tells them apart.
    """
    closed = set(closed)
    reopened, newly = set(), set()
    for branch, obs in observations_by_branch.items():
        ev = sufficient_valid_evidence
        if ev is None:
            ev = True
        cls = classify_branch(obs, sufficient_valid_evidence=ev)["class"]
        if branch in closed and cls is None:
            closed.discard(branch)
            reopened.add(branch)
        elif cls in ("hard_unrecoverable", "repeatedly_unpromising"):
            if branch not in closed:
                newly.add(branch)
            closed.add(branch)
    return closed, sorted(reopened), sorted(newly)


def portfolio_batch(exploitation: list, exploration: list, recovery: list, *,
                    frontier, W: int, closed=frozenset(), parents=None) -> dict:
    """Build one batch the way the paper requires a batch to be built.

    From the prompt, each of these is a rule and not a preference:

    * one **dynamic portfolio** of *independent* candidates -- exploitation (strong
      normal refinements), exploration (new roots or underexplored branches), and **at
      most one** recovery (an actual repairable failure);
    * when several roles are eligible, **exploration and justified recovery get
      representation before** the remaining slots are filled by priority;
    * **never sample randomly**, and **do not default to a singleton** merely because
      the top candidate is clear;
    * the batch must be legal *before* the call, have **no duplicate ids**, contain at
      most ``W`` cells, and **never contain a parent and its child together**;
    * recovery must not displace a normal successful refinement or leave workers idle.

    ``parents`` maps a cell to its parent; passing it enables the parent/child rule.
    Returns the batch plus everything refused and *why*, so the refusals are visible.
    """
    if W < 1:
        raise ReplayError(f"W must be >= 1, not {W}")
    legal = set(frontier) - set(closed)
    chosen, reasons, refusals = [], [], []

    def take(cell, role):
        if cell in chosen:
            refusals.append({"cell": cell, "why": "duplicate id"})
            return False
        if cell not in legal:
            refusals.append({"cell": cell, "why": "not legal on the revealed prefix, or closed"})
            return False
        chosen.append(cell)
        reasons.append({"cell": cell, "role": role})
        return True

    # 1. at most one recovery, and it does not displace a refinement: it goes in only
    #    when a slot exists after the two first-class roles have had their turn.
    # 2. exploration and exploitation each get representation before priority-filling.
    for role, group in (("exploitation", exploitation), ("exploration", exploration)):
        if group and len(chosen) < W:
            take(sorted(group)[0], role)
    for cell in sorted(list(exploitation) + list(exploration)):
        if len(chosen) >= W:
            break
        take(cell, "priority-fill")
    if recovery and len(chosen) < W:
        take(sorted(recovery)[0], "recovery")
    else:
        for cell in sorted(recovery or []):
            refusals.append({"cell": cell, "why": "at most one recovery, and only into a free slot"})

    # the parent/child rule, applied to what was chosen
    if parents:
        drop = set()
        for c in chosen:
            p = parents.get(c)
            if p in chosen:
                drop.add(c)
                refusals.append({"cell": c, "why": f"parent {p} is in the same batch"})
        chosen = [c for c in chosen if c not in drop]
        reasons = [r for r in reasons if r["cell"] not in drop]

    return {
        "batch": chosen,
        "reasons": reasons,
        "refusals": refusals,
        "roles_represented": sorted({r["role"] for r in reasons}),
        "at_most_one_recovery": sum(1 for r in reasons if r["role"] == "recovery") <= 1,
        "within_W": len(chosen) <= W,
        "no_duplicates": len(set(chosen)) == len(chosen),
        "no_parent_and_child": not parents or not any(o in chosen for o in
                                                      (parents.get(c) for c in chosen) if o),
        "random_sampling": False,
        "singleton_by_default": False,
    }


def compare_both(candidates, pool, *, b1, b2, W: int = 4, incumbent: str = "incumbent",
                 lam=1, root_open: str = "one") -> dict:
    """Both objectives over **one** pool, with the K3 exclusion applied exactly once.

    The paper's prose (`V = best - b1*N + b2*N/max(1,kbar)`) and its prompt
    (`pareto.reward = auc - lambda*parallel_penalty`) are different functions, and
    printing them side by side is only meaningful if they are means over the *same*
    set of worlds. They were not, in this function's first wiring: ``compare`` applies
    the one-predicate pool rule to a copy of the name, so a caller that then handed the
    *original* pool to the paper sweep scored that table over 382 runs while the other
    table was over 372 -- two numbers from two different populations, presented as a
    comparison. Measured before the fix: the incumbent's mean paper reward differed in
    its fourth decimal and its ``lambda`` crossing moved from 0.1943 to 0.1918.

    So the exclusion happens here, once, and both tables are handed the same list.
    """
    kept, excluded = pool_exclusion(pool)
    res = compare(candidates, kept, b1=b1, b2=b2, W=W, incumbent=incumbent,
                  root_open=root_open)
    paper = sweep_paper_reward(candidates, kept, W=W, lam=lam, root_open=root_open)
    return {
        "eq1": res,
        "paper": paper,
        "pool_size": len(kept),
        "pool_excluded_count": len(excluded),
        "pool_excluded": excluded_member_set(excluded),
        "same_pool": True,
        "root_open": root_open,
    }


# ------------------------------------------------------------------- comparison


def compare(candidates, pool, *, b1, b2, W: int = 4, incumbent: str = "incumbent",
            root_open: str = "one") -> dict:
    """Score the candidate set on the pool, incumbent included, and decide.

    ``candidates`` is a list of ``(name, policy)``; ``incumbent`` names the one that
    must be in the set. A challenger is adopted on *no worse* mean replay score and
    a strictly worse challenger is refused. Both means are printed, and the pool-bias
    line is printed with them.

    The pool is first reduced by the K3 rule (:func:`pool_exclusion`): runs with no
    scored claim are dropped, and their names are returned as ``pool_excluded`` with
    the count ``pool_excluded_count`` so the caller prints them. If a candidate's walk
    reaches an unscored claim node, its id is returned in ``unscored_hits`` and the
    caller names it in words.

    Two declared readings. (1) Because the incumbent is in the set, the winner's mean
    is always ``>=`` the incumbent's, which is the *no-worse guarantee* K7 names; this
    is reported as ``no_worse_guarantee``. (2) An exact tie breaks **toward the
    incumbent** -- substituting a policy that is equal on the pool is churn with no
    measurement behind it -- so ``adopted`` is true only when a challenger is the
    unique maximum (or the incumbent is not the maximum). That is stricter than
    ``>=`` and is stated rather than assumed.
    """
    names = [n for n, _ in candidates]
    if incumbent not in names:
        raise ReplayError(f"the incumbent {incumbent!r} is not in the candidate set {names}")
    # K3 pool rule, applied once, before any candidate is scored: a run with no
    # scored claim has an undefined `best` and is dropped and named, not entered.
    pool, excluded = pool_exclusion(pool)
    means: dict[str, Fraction] = {}
    unscored_hits: dict[str, list] = {}
    for name, policy in candidates:
        total = Fraction(0)
        per_run = []
        hits: set = set()
        for tree in pool:
            r = evaluate(policy, tree, b1=b1, b2=b2, W=W, root_open=root_open)
            total += r["V"]
            hits.update(r["unscored_revealed"])
            per_run.append({"run": tree.get("run"), "V": r["V"], "best": r["best"],
                            "N": r["N"], "rounds": r["rounds"], "kbar": r["kbar"],
                            "unscored_revealed": r["unscored_revealed"]})
        means[name] = total / len(pool) if pool else Fraction(0)
        means[name + "__per_run"] = per_run  # type: ignore[assignment]
        unscored_hits[name] = sorted(hits)

    ranked = sorted((n for n in names), key=lambda n: (-means[n], n != incumbent))
    winner = ranked[0]
    inc_mean = means[incumbent]
    refused = [n for n in names if n != incumbent and means[n] < inc_mean]
    adopted = winner != incumbent and means[winner] >= inc_mean
    return {
        "mean": {n: means[n] for n in names},
        "per_run": {n: means[n + "__per_run"] for n in names},
        "incumbent": incumbent,
        "incumbent_mean": inc_mean,
        "winner": winner,
        "winner_mean": means[winner],
        "adopted": adopted,
        "no_worse_guarantee": means[winner] >= inc_mean,
        "refused": refused,
        "unscored_hits": unscored_hits,
        "pool_excluded": excluded_member_set(excluded),
        "pool_excluded_count": len(excluded),
        "pool_rule_line": POOL_RULE_LINE,
        "root_open": root_open,
        "boundary_line": POOL_BIAS_LINE,
        "pool_size": len(pool),
    }


# ---------------------------------------------------------------- the gated path


def proposal_path(directory) -> pathlib.Path:
    return pathlib.Path(directory).expanduser().resolve() / "proposal.json"


def ratification_path(directory) -> pathlib.Path:
    return pathlib.Path(directory).expanduser().resolve() / "ratification.json"


def propose(directory, *, name: str, trace: dict, rationale: str = "") -> pathlib.Path:
    """Write a proposal produced from replay traces. Writes nothing into the contract.

    The engine's exploration rules are a contract with a human, so a machine may
    only *propose* a change to them. The proposal is data: the candidate's name, the
    replay traces it was justified by, and its mean score on the pool. It cannot
    change an engine behaviour by existing.
    """
    p = proposal_path(directory)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps({
        "schema": "ar.replay-proposal.v1",
        "name": name,
        "rationale": rationale,
        "mean_on_pool": str(trace.get("mean", "")),
        "boundary_line": POOL_BIAS_LINE,
        "traces": trace,
    }, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    return p


def ratify(directory, *, by: str, note: str = "") -> pathlib.Path:
    """Record that a human read the proposal and accepted it. This is the contract write."""
    p = ratification_path(directory)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps({
        "schema": "ar.replay-ratification.v1",
        "proposal": str(proposal_path(directory)),
        "by": by,
        "note": note,
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    return p


def adopt(directory, *, compare_result: dict, proposal: dict | None = None) -> dict:
    """Adopt a proposal -- but only with (a) no-worse on the pool and (b) a ratification.

    Refuses with a non-zero status if either is missing, and prints the refusal. A
    proposal may never write the contract directly; the ratification is what makes
    the write legitimate, and the no-worse check is what makes it earned.
    """
    if not proposal_path(directory).is_file():
        raise ReplayError("no proposal to adopt: write one with `propose` first")
    if not ratification_path(directory).is_file():
        raise ReplayError(
            "REFUSED: adoption requires a ratification record; a machine may propose "
            "but may not write the contract. Write the ratification with `ratify`.")
    if not compare_result.get("adopted"):
        if compare_result.get("winner") == compare_result.get("incumbent"):
            raise ReplayError(
                "REFUSED: no challenger is better than the incumbent on the recorded pool "
                f"(winner == incumbent == {compare_result.get('incumbent')!r}, "
                f"mean={compare_result.get('incumbent_mean')}); there is nothing to adopt")
        raise ReplayError(
            "REFUSED: the challenger is not no-worse on the recorded pool "
            f"(winner={compare_result.get('winner')!r}, "
            f"winner_mean={compare_result.get('winner_mean')}, "
            f"incumbent_mean={compare_result.get('incumbent_mean')})")
    p = pathlib.Path(directory).expanduser().resolve() / "adopted.json"
    p.write_text(json.dumps({
        "schema": "ar.replay-adoption.v1",
        "proposal": str(proposal_path(directory)),
        "ratification": str(ratification_path(directory)),
        "winner": compare_result.get("winner"),
        "winner_mean": str(compare_result.get("winner_mean")),
        "incumbent_mean": str(compare_result.get("incumbent_mean")),
        "boundary_line": POOL_BIAS_LINE,
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    return {"adopted": True, "path": str(p), "boundary_line": POOL_BIAS_LINE}
