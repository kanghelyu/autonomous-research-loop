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


REFERENCE_POLICIES = {
    "stop": policy_stop,
    "serial": policy_serial,
    "fanout": policy_fanout,
    "fanout_after_1": policy_after(1),
    "fanout_after_2": policy_after(2),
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


def evaluate(policy, tree: dict, *, b1, b2, W: int = 4, max_rounds: int = 10_000) -> dict:
    """Walk ``policy`` over ``tree`` and return the objective and its ledger.

    ``policy`` is called with an observation ``{"round", "frontier", "revealed",
    "nodes"}`` that holds **only revealed nodes**, and returns ``(selected_ids,
    stop)``. ``selected_ids`` is intersected with the frontier before anything is
    revealed, so an unrecorded or out-of-order id costs the policy nothing and is
    recorded as ``ignored`` in the trace.

    ``best`` is the best score among the **scored claims** revealed; a revealed
    unscored claim is listed in ``unscored_revealed`` and never contributes to
    ``best``. If the whole tree has no scored claim the run is unscoreable and
    ``best``/``V`` are ``None`` -- the run belongs out of the pool, not in it with a
    fabricated zero (see :func:`pool_exclusion`).
    """
    nodes, children = _indexes(tree)
    b1 = Fraction(b1)
    b2 = Fraction(b2)
    revealed = {T.ROOT_ID}
    rounds = 0
    trace: list[dict] = []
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
            for c in children.get(i, []):
                if c not in revealed:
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
        trace.append({"round": rounds, "selected": honoured, "ignored": ignored,
                      "revealed": sorted(newly)})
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
        "rounds": rounds,
        "kbar": kbar,
        "max_1_kbar": vmax,
        "V": V,
        "run_scoreable": scoreable,
        "unscored_revealed": unscored_revealed,
        "revealed": sorted(revealed),
        "ignored": sorted({i for t in trace for i in t["ignored"]}),
        "trace": trace,
    }


def score_pair(policy_a, policy_b, tree: dict, *, b1, b2, W: int = 4) -> dict:
    """Score two policies and assert the prefix-only property on the pair.

    Used for the K5 tooth: policy B is policy A plus one extra id that was never
    recorded. Their ``V`` must be *equal* and their revealed node sets must be
    *equal*; both are returned so the equality is printed, not asserted silently.
    """
    a = evaluate(policy_a, tree, b1=b1, b2=b2, W=W)
    b = evaluate(policy_b, tree, b1=b1, b2=b2, W=W)
    return {
        "A": a, "B": b,
        "same_V": a["V"] == b["V"],
        "same_revealed": a["revealed"] == b["revealed"],
        "reported_ignored": b["ignored"],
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


# ------------------------------------------------------------------- comparison


def compare(candidates, pool, *, b1, b2, W: int = 4, incumbent: str = "incumbent") -> dict:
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
            r = evaluate(policy, tree, b1=b1, b2=b2, W=W)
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
