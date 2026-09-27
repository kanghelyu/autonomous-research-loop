#!/usr/bin/env python3
"""Tests with teeth for the replay port (`arlib/tree.py`, `arlib/replay.py`).

A tooth is only a tooth if it **fires on the weakened input** and is **quiet on the
true one**. Every test below is written that way: it is handed an implementation,
and asserts the property; then it is handed a deliberately weakened implementation
of the same contract and asserts the property *fails*. A check that passes both is
not a check, and this file would be where that would go unnoticed.

Self-contained: builds its own run directory and its own trees, and touches no
engine run and no toolchain. Run from anywhere:

    python3 scripts/tests/test_replay.py
"""
import json
import pathlib
import shutil
import sys
import tempfile
from fractions import Fraction

SKILL = pathlib.Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(SKILL / "scripts"))
from arlib import replay as R  # noqa: E402
from arlib import tree as T    # noqa: E402

fails = []


def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + ("" if cond else "  <- " + detail))
    if not cond:
        fails.append(name)


def node(i, p, k, score=0, phase=None, ts=""):
    return {"id": i, "parent": p, "kind": k, "ref": "", "phase": phase, "ts": ts,
            "passed": score, "failed": 0, "skipped": 0, "declared": score,
            "score": score, "frac": 0.0}


def cal_tree():
    """A six-node tree whose objective is known by hand.

    r0 -> d1 -> {x1 -> c:A(3), x2 -> c:B(5)}.  Fanning out reveals everything in
    three rounds: best=5, N=2, kbar=2/3 (clamped to 1) -> V = 5 - 2 + 4 = 7.
    """
    return {"run": "cal", "nodes": [
        node("r0", None, "root"), node("d1", "r0", "dispatch"),
        node("x1", "d1", "exec"), node("c:A", "x1", "claim", score=3),
        node("x2", "d1", "exec"), node("c:B", "x2", "claim", score=5)]}


def claim(channels):
    return {"channels": {c: {"status": s} for c, s in channels.items()}, "id": "C"}


def _raises(fn):
    try:
        fn()
        return False
    except R.ReplayError:
        return True


# --------------------------------------------------------------------------- K3

def tooth_thin_declaration(score_fn):
    """A claim that passes 4 of 5 must outrank one that passes 1 of 1."""
    thin = claim({T.CHANNELS[0]: "PASS"})
    thick = claim({T.CHANNELS[0]: "PASS", T.CHANNELS[1]: "PASS",
                   T.CHANNELS[2]: "PASS", T.CHANNELS[3]: "PASS",
                   T.CHANNELS[4]: "FAIL"})
    return score_fn(thin) < score_fn(thick)


def weakened_score_by_fraction(c):
    return T.claim_score(c)["frac"]


print("== K3: the score is a count, not a fraction ==")
check("K3 tooth: count ranks 1/1 below 4/5",
      tooth_thin_declaration(lambda c: T.claim_score(c)["score"]))
check("K3 tooth FIRES on the fraction (weakened input)",
      not tooth_thin_declaration(weakened_score_by_fraction))
check("K3: SKIP is not a pass",
      T.claim_score(claim({T.CHANNELS[0]: "SKIP", T.CHANNELS[1]: "PASS"}))["score"] == 1)
check("K3: declared counts PASS+FAIL, not SKIP",
      T.claim_score(claim({T.CHANNELS[0]: "PASS", T.CHANNELS[1]: "FAIL",
                           T.CHANNELS[2]: "SKIP"}))["declared"] == 2)

# ------------------------------------------------------------------ K3' / K3''

def claim_only_tree(run, declared, passed, cid="c:C"):
    """A tree whose only verdict is one claim, with an explicit declaration count."""
    c = {"id": cid, "parent": "x1", "kind": "claim", "ref": "", "phase": None, "ts": "",
         "passed": passed, "failed": declared - passed, "skipped": 0,
         "declared": declared, "score": passed, "unscored": declared == 0,
         "frac": (passed / declared) if declared else 0.0}
    return {"run": run, "nodes": [node("r0", None, "root"), node("d1", "r0", "dispatch"),
                                  node("x1", "d1", "exec"), c]}


def tooth_unscored_best(best_fn):
    """An unscored claim and a declared-but-zero claim must not share a `best`."""
    unscored = claim_only_tree("u", declared=0, passed=0)
    zero = claim_only_tree("z", declared=5, passed=0)
    return best_fn(unscored) != best_fn(zero)


def weakened_best_counts_unscored_as_zero(_t):
    """The weakness: treat a never-scored claim as if it had scored zero."""
    return max((n["score"] for n in _t["nodes"] if n["kind"] == "claim"), default=0)


print("== K3': an unscored claim is not a zero ==")
check("K3' tooth: an unscored claim and a declared-but-zero claim do NOT share a best",
      tooth_unscored_best(lambda t: R.evaluate(R.policy_fanout, t, b1=1, b2=2)["best"]))
check("K3' tooth FIRES when an unscored claim is scored as zero (weakened input)",
      not tooth_unscored_best(weakened_best_counts_unscored_as_zero))
check("K3': the report names the unscored node in words",
      R.evaluate(R.policy_fanout, claim_only_tree("u", 0, 0), b1=1, b2=2)["unscored_revealed"]
      == ["c:C"])


def claim_less_tree(run):
    """A run with no claim at all -- the *other* face of the same K3 predicate."""
    return {"run": run, "nodes": [node("r0", None, "root"), node("d1", "r0", "dispatch")]}


def tooth_all_unscored_pool(compare_fn):
    """A run with no scored claim -- all-unscored OR claim-less -- is excluded, by name."""
    res = compare_fn([("inc", R.policy_fanout)],
                     [claim_only_tree("good", 5, 2), claim_only_tree("bad1", 0, 0),
                      claim_only_tree("bad2", 0, 0), claim_less_tree("bad3")],
                     b1=1, b2=2, incumbent="inc")
    return (res["pool_excluded_count"] == 3
            and set(res["pool_excluded"]) == {"bad1", "bad2", "bad3"} and res["pool_size"] == 1)


def weakened_compare_keeps_all(cands, pool, **kw):
    """The weakness: keep all-unscored runs in the pool with an empty `best`."""
    res = R.compare(cands, pool, **kw)
    res["pool_excluded"], res["pool_excluded_count"], res["pool_size"] = [], 0, len(pool)
    return res


print("== K3'': a run with no scored claim is excluded from the pool and named ==")
check("K3'' tooth: no-scored-claim runs (all-unscored and claim-less) are excluded by name",
      tooth_all_unscored_pool(R.compare))
check("K3'' tooth FIRES when no-scored-claim runs are kept (weakened input)",
      not tooth_all_unscored_pool(weakened_compare_keeps_all))
check("K3'': all-unscored and claim-less are ONE predicate",
      R.run_excluded(claim_only_tree("y", 0, 0)) and R.run_excluded(claim_less_tree("x"))
      and not R.run_excluded(claim_only_tree("z", 5, 2)))

# --------------------------------------------------------------- K7 node keys

def _rows_of(path, key):
    return [json.loads(l)[key] for l in path.read_text().splitlines() if l.strip()]


print("== K7: node keys include the row ordinal, so repeated ids cannot collide ==")
_keydir = pathlib.Path(tempfile.mkdtemp(prefix="ar-replay-keys-"))
try:
    _keydir.mkdir(parents=True, exist_ok=True)
    (_keydir / "artifacts").mkdir(parents=True, exist_ok=True)
    (_keydir / "run.json").write_text(json.dumps({"phase": "EXECUTE", "created": "t"}),
                                      encoding="utf-8")
    (_keydir / "dispatch.jsonl").write_text(
        json.dumps({"role": "exec", "phase": "EXECUTE", "ts": "2026-01-01T00:01:00"}) + "\n",
        encoding="utf-8")
    (_keydir / "artifacts" / "provenance.jsonl").write_text(
        json.dumps({"artifact": "A1", "ts": "2026-01-01T00:02:00", "exit": 0}) + "\n",
        encoding="utf-8")
    # three claim rows that REPEAT the recorded id "S1"
    (_keydir / "claims.jsonl").write_text(
        "".join(json.dumps({"id": "S1", "artifact": "A1", "status": "open",
                            "channels": {}}) + "\n" for _ in range(3)), encoding="utf-8")
    _rec = T.reconstruct(_keydir)
    _ids = [n["id"] for n in _rec["nodes"] if n["kind"] == "claim"]
    check("K7: repeated claim ids get distinct keys (ordinal in the key)",
          len(_ids) == len(set(_ids)) == 3 and _rec["stats"]["claim_key_collisions_resolved"] == 2,
          f"ids={_ids} resolved={_rec['stats']['claim_key_collisions_resolved']}")
    check("K7: the naive c:<id> key WOULD collide (the weakness it repairs)",
          len({f"c:{i}" for i in _rows_of(_keydir / 'claims.jsonl', 'id')}) == 1)
finally:
    shutil.rmtree(_keydir, ignore_errors=True)

# --------------------------------------------------------------------------- K4

def tooth_crossover(coeff_fn):
    """The coefficient must agree in sign with dV/dN from the objective itself."""
    b1, b2, kbar, best = Fraction(1), Fraction(2), Fraction(4), Fraction(10)
    def V(N):
        return best - b1 * N + b2 * N / max(Fraction(1), kbar)
    slope = V(2) - V(1)
    coeff = coeff_fn(kbar, b1, b2)
    return (coeff > 0) == (slope > 0) and (coeff < 0) == (slope < 0)


print("== K4: the volume coefficient and the crossover ==")
check("K4 tooth: true coefficient has the objective's sign",
      tooth_crossover(lambda kb, b1, b2: R.volume_coefficient(kb, b1, b2)["coefficient_true"]))
check("K4 tooth FIRES on the criterion-named form (weakened input)",
      not tooth_crossover(lambda kb, b1, b2: R.volume_coefficient(kb, b1, b2)
                          ["coefficient_criterion_named"]))
check("K4: crossing is at kbar = b2/b1, not its reciprocal",
      R.crossover(1, 2)["governing_flip_kbar"] == Fraction(2)
      and R.crossover(1, 2)["criterion_flip_kbar"] == Fraction(1, 2))

# --------------------------------------------------------------------------- K5

def evaluate_fetching(policy, tree, *, b1, b2, W=4, **kw):
    """A deliberately WRONG evaluator: it 'fetches' a named id it never saw.

    This is the weakness the K5 tooth exists to catch -- an evaluator that credits a
    branch the policy named but the tree never recorded.
    """
    nodes, children = R._indexes(tree)
    revealed = {T.ROOT_ID}
    rounds = 0
    for _ in range(1000):
        front = R.frontier(revealed, children)
        selected, stop = policy({"round": rounds, "frontier": sorted(front),
                                 "revealed": sorted(revealed),
                                 "nodes": {i: nodes[i] for i in sorted(revealed) if i in nodes}})
        if stop:
            break
        honoured = [i for i in selected][:W]           # <- no frontier intersection
        if not honoured:
            break
        rounds += 1
        for i in honoured:
            revealed.add(i)                            # <- credit the fetched id
            for c in children.get(i, []):
                revealed.add(c)
    N = sum(1 for i in revealed if i in nodes and nodes[i]["kind"] == "exec")
    best = max((nodes[i]["score"] for i in revealed if i in nodes), default=0)
    kbar = Fraction(N, rounds) if rounds else Fraction(0)
    return {"V": Fraction(best) - Fraction(b1) * N + Fraction(b2) * N / max(Fraction(1), kbar),
            "revealed": sorted(revealed)}


def tooth_prefix_only(eval_fn):
    tree = cal_tree()
    ghost = "node-never-recorded"
    a = eval_fn(R.policy_fanout, tree, b1=Fraction(1), b2=Fraction(2), W=4)
    b = eval_fn(R.with_ghost(R.policy_fanout, ghost), tree, b1=Fraction(1), b2=Fraction(2), W=4)
    return a["V"] == b["V"] and a["revealed"] == b["revealed"]


print("== K5: replay is prefix-only ==")
check("K5 tooth: a named unrecorded id changes nothing",
      tooth_prefix_only(R.evaluate))
check("K5 tooth FIRES on a fetching evaluator (weakened input)",
      not tooth_prefix_only(evaluate_fetching))
check("K5: the ignored id is reported",
      R.evaluate(R.with_ghost(R.policy_fanout, "ghost"), cal_tree(),
                 b1=1, b2=2)["ignored"] == ["ghost"])

# --------------------------------------------------------------------------- K7

def tooth_refuse_worse(compare_fn):
    pool = [cal_tree()]
    res = compare_fn([("incumbent", R.policy_fanout), ("worse", R.policy_stop)],
                     pool, b1=1, b2=2, W=4, incumbent="incumbent")
    return (res["winner"] == "incumbent" and res["adopted"] is False
            and "worse" in res["refused"])


def weakened_compare_no_incumbent(cands, pool, **kw):
    """A compare that ignores its incumbent argument and picks any winner."""
    res = R.compare(cands, pool, **kw)
    res["adopted"] = True
    return res


print("== K7: the incumbent is protected ==")
check("K7 tooth: a strictly worse challenger is refused",
      tooth_refuse_worse(R.compare))
check("K7 tooth FIRES when a worse challenger is adopted (weakened input)",
      not tooth_refuse_worse(weakened_compare_no_incumbent))
check("K7: the incumbent must be in the candidate set",
      _raises(lambda: R.compare([("a", R.policy_stop), ("b", R.policy_fanout)],
                                [cal_tree()], b1=1, b2=2, incumbent="incumbent")))


def _raises(fn):
    try:
        fn()
        return False
    except R.ReplayError:
        return True


# --------------------------------------------------------------------------- K8

def tooth_boundary(compare_fn):
    pool = [cal_tree()]
    p = R.policy_fanout
    res = compare_fn([("incumbent", p), ("unrecorded_branch", R.with_ghost(p, "ghost"))],
                     pool, b1=1, b2=2, W=4, incumbent="incumbent")
    same = res["mean"]["incumbent"] == res["mean"]["unrecorded_branch"]
    line = "pool contains only outcomes" in (res.get("boundary_line") or "")
    return same and line


def weakened_compare_no_boundary(cands, pool, **kw):
    res = R.compare(cands, pool, **kw)
    res["boundary_line"] = ""            # <- the line is documented, not printed
    return res


print("== K8: the pool boundary is printed on every comparison ==")
check("K8 tooth: an unrecorded-branch challenger scores identically, line printed",
      tooth_boundary(R.compare))
check("K8 tooth FIRES when the boundary line is dropped (weakened input)",
      not tooth_boundary(weakened_compare_no_boundary))

# -------------------------------------------------------------------------- K10

def tooth_acceptance_gate(adopt_fn, directory):
    """Adoption without a ratification must be refused; with one it must succeed."""
    R.propose(directory, name="candidate", trace={"mean": "1"})
    refused = False
    try:
        adopt_fn(directory, compare_result={"adopted": True, "winner": "candidate",
                                            "winner_mean": "1", "incumbent_mean": "1"})
    except R.ReplayError:
        refused = True
    if not refused:
        return False
    R.ratify(directory, by="tester")
    out = adopt_fn(directory, compare_result={"adopted": True, "winner": "candidate",
                                              "winner_mean": "1", "incumbent_mean": "1"})
    # ... and a not-no-worse challenger is still refused with a ratification present
    worse_refused = False
    try:
        adopt_fn(directory, compare_result={"adopted": False, "winner": "candidate",
                                            "winner_mean": "0", "incumbent_mean": "1"})
    except R.ReplayError:
        worse_refused = True
    return bool(out.get("adopted")) and worse_refused


def weakened_adopt_ungated(directory, *, compare_result, proposal=None):
    """An adopt that writes the contract with no ratification -- the weakness K10 stops."""
    d = pathlib.Path(directory)
    (d / "adopted.json").write_text(json.dumps({"adopted": True}), encoding="utf-8")
    return {"adopted": True, "path": str(d / "adopted.json")}


print("== K10: the policy-improvement path is gated ==")
_tmp = tempfile.mkdtemp(prefix="ar-replay-test-")
check("K10 tooth: adoption without ratification is refused, with one it succeeds",
      tooth_acceptance_gate(R.adopt, _tmp))
shutil.rmtree(_tmp, ignore_errors=True)
_tmp = tempfile.mkdtemp(prefix="ar-replay-test-")
check("K10 tooth FIRES on an ungated adopt (weakened input)",
      not tooth_acceptance_gate(weakened_adopt_ungated, _tmp))
shutil.rmtree(_tmp, ignore_errors=True)

# ------------------------------------------------- K1/K2/K6: the tree and its routes

print("== K1/K2/K6: the tree, three routes, the parent rule, the derived rounds ==")



def build_run(root: pathlib.Path):
    """A run directory written by hand -- no engine call -- so it is reproducible."""
    root.mkdir(parents=True, exist_ok=True)
    (root / "artifacts").mkdir(parents=True, exist_ok=True)
    (root / "run.json").write_text(json.dumps({"phase": "EXECUTE",
                                               "created": "2026-01-01T00:00:00"}),
                                   encoding="utf-8")
    disp = [
        {"role": "scoper", "phase": "SCOPE", "ts": "2026-01-01T00:01:00", "result": "inline"},
        {"role": "exec", "phase": "EXECUTE", "ts": "2026-01-01T00:02:00", "result": "inline"},
        {"role": "exec", "phase": "EXECUTE", "ts": "2026-01-01T00:03:00", "result": "inline"},
    ]
    prov = [
        {"artifact": "A1", "ts": "2026-01-01T00:02:30", "exit": 0, "ephemeral": False},
        {"artifact": "A2", "ts": "2026-01-01T00:03:30", "exit": 0, "ephemeral": False},
    ]
    cl = [
        {"id": "C1", "artifact": "A1", "status": "verified",
         "channels": {T.CHANNELS[0]: {"status": "PASS"}, T.CHANNELS[1]: {"status": "SKIP"}}},
        {"id": "C2", "artifact": "A9-no-such-artifact", "status": "open", "channels": {}},
    ]
    (root / "dispatch.jsonl").write_text(
        "".join(json.dumps(r) + "\n" for r in disp), encoding="utf-8")
    (root / "artifacts" / "provenance.jsonl").write_text(
        "".join(json.dumps(r) + "\n" for r in prov), encoding="utf-8")
    (root / "claims.jsonl").write_text(
        "".join(json.dumps(r) + "\n" for r in cl), encoding="utf-8")
    return root


_tmp = pathlib.Path(tempfile.mkdtemp(prefix="ar-replay-tree-"))
try:
    run = build_run(_tmp / "handmade")
    rec = T.reconstruct(run)

    route_recon = set(rec["member_set"])
    T.record_tree(run)
    route_recorded = {n["id"] for n in T.load_recorded(run)}
    # Route C: an INDEPENDENT construction, from the row counts alone -- not from
    # the reconstruction and not from tree.jsonl. Never re-use one enumerator on
    # both sides of a coverage check.
    def rows(p):
        return [l for l in p.read_text().splitlines() if l.strip()]
    route_independent = {"r0"}
    route_independent |= {f"d{i:04d}" for i in range(len(rows(run / "dispatch.jsonl")))}
    route_independent |= {f"x{i:04d}" for i in range(len(rows(run / "artifacts" / "provenance.jsonl")))}
    route_independent |= {f"c{i:04d}:{json.loads(l)['id']}"
                          for i, l in enumerate(rows(run / "claims.jsonl"))}

    check("K2: three routes agree on the node-id member set",
          route_recon == route_recorded == route_independent,
          f"recon={sorted(route_recon)} recorded={sorted(route_recorded)} "
          f"independent={sorted(route_independent)}")

    check("K1: node fields carry passed/failed/skipped/declared/score (+ K3 unscored)",
          all(all(k in n for k in ("passed", "failed", "skipped", "declared", "score",
                                   "unscored"))
              for n in rec["nodes"]))
    check("K1: a claim with no matching exec is counted as no-deterministic-parent",
          rec["stats"]["no_deterministic_parent"] == ["c0001:C2"],
          str(rec["stats"]["no_deterministic_parent"]))
    check("K1: exec parent is the last dispatch preceding it",
          next(n for n in rec["nodes"] if n["id"] == "x0001")["parent"] == "d0002")
    check("K1: claim parent is the exec whose artifact matches",
          next(n for n in rec["nodes"] if n["id"] == "c0000:C1")["parent"] == "x0000")

    rounds = T.derive_rounds(rec)
    check("K6: the round rule is stated and the batch is flagged as derived",
          rounds["rounds_recorded"] is False and "maximal group" in rounds["rule"])
    check("K6: ambiguity is counted, not hidden",
          isinstance(rounds["ambiguous_count"], int) and "ambiguous_phases" in rounds)
finally:
    shutil.rmtree(_tmp, ignore_errors=True)

    # ------------------------------------------------------- the paper's own algorithms
    #
    # Everything from here on is Appendix B.2's mechanism rather than Eq. (1)'s: the
    # root transition, the parallelism penalty with its ceil(k/W), the pareto reward,
    # the beta knob, the mandatory grid planner, and the failure/recovery rules. Each
    # tooth is handed the real function and a weakened one of the same contract.

    cal2 = {"run": "cal2", "nodes": [
        node("r0", None, "root"),
        node("d1", "r0", "dispatch"), node("x1", "d1", "exec"),
        node("c:A", "x1", "claim", score=3),
        node("d2", "r0", "dispatch"), node("x2", "d2", "exec"),
        node("c:B", "x2", "claim", score=5)]}

    def tooth_root_open(fn):
        """The paper's root rule: one branch per selection, not all of them."""
        return fn(cal2, "one") == ["d1"] and fn(cal2, "all") == ["d1", "d2"]

    def weakened_root_open(_tree, _mode):
        return ["d1", "d2"]          # never distinguishes the two rules

    check("K12 paper: the root opens ONE branch per selection (quiet on the true rule)",
          tooth_root_open(lambda t, m: R.evaluate(R.policy_fanout, t, b1=1, b2=2, W=4,
                                                  root_open=m)["trace"][0]["revealed"]))
    check("K12 paper: the root rule's tooth fires on the rule that opens every branch",
          not tooth_root_open(weakened_root_open))

    def tooth_parallel_penalty(fn):
        """ceil(k/W): serial -> 1, two full batches of W=4 -> 1/4, not 4."""
        serial = fn([{"batch": 1}] * 4, 4)
        full = fn([{"batch": 4}] * 2, 4)
        return serial == Fraction(1) and full == Fraction(1, 4)

    def weakened_parallel_penalty(trace, W):
        # the kbar reading: *attempts per round* (Eq. 1's volume term, a bonus) used
        # where B.2's penalty belongs. Serial looks the same (1), but a full batch of
        # W looks W times as expensive instead of 1/W -- the sign of the term is
        # inverted, which is the confusion this tooth exists to catch.
        return Fraction(sum(t["batch"] for t in trace) or 0,
                        len(trace) or 1)

    def penalty_of(trace, W):
        return R.parallel_penalty({"N": sum(t["batch"] for t in trace), "trace": trace}, W)

    check("K13 paper: parallel_penalty is ceil(k/W) per round (serial 1, full 1/W)",
          tooth_parallel_penalty(penalty_of))
    check("K13 paper: that tooth fires on a penalty that counts decision rounds",
          not tooth_parallel_penalty(weakened_parallel_penalty))
    # the declared consequence, asserted rather than assumed: under the paper's own
    # cap |C| <= W the ceil is inert and the penalty is exactly rounds/probes.
    capped = [{"batch": 2}, {"batch": 3}, {"batch": 1}]
    check("K13 paper: under |C| <= W the ceil is inert -- esr == number of nonempty rounds",
          R.effective_sequential_rounds(capped, 4) == 3
          and penalty_of(capped, 4) == Fraction(3, 6),
          f"esr={R.effective_sequential_rounds(capped, 4)} penalty={penalty_of(capped, 4)}")
    check("K13 paper: the ceil DOES bite once a batch may exceed W (the reason to keep it)",
          R.effective_sequential_rounds([{"batch": 8}], 4) == 2)
    # the denominator: B.2 charges one probe per revealed *cell*, not per attempt. On a
    # walk of five cells and one attempt the two denominators differ by 5x, and only the
    # cell-based one stays inside the paper's own stated range for the penalty.
    cells_trace = [{"batch": 1}] * 5
    check("K13 paper: the penalty divides by revealed CELLS, not by attempts",
          R.parallel_penalty({"cells": 5, "N": 1, "trace": cells_trace}, 4) == Fraction(1)
          and R.parallel_penalty({"N": 1, "trace": cells_trace}, 4) == Fraction(5),
          f"cells={R.parallel_penalty({'cells': 5, 'N': 1, 'trace': cells_trace}, 4)} "
          f"attempts={R.parallel_penalty({'N': 1, 'trace': cells_trace}, 4)}")

    def tooth_pareto_auc(fn):
        """Ideal 1 (final attainment on the first probe), and < 1 when late."""
        ideal = fn({"N": 2, "trace": [{"batch": 1, "probes_after": 1, "best_after": 5},
                                      {"batch": 1, "probes_after": 2, "best_after": 5}]})
        late = fn({"N": 2, "trace": [{"batch": 1, "probes_after": 1, "best_after": None},
                                     {"batch": 1, "probes_after": 2, "best_after": 5}]})
        return ideal == Fraction(1) and late == Fraction(1, 2)

    def weakened_pareto_auc(_result):
        return Fraction(1)           # "it attained something, so full marks"

    check("K14 paper: pareto_auc is 1 for early attainment and 1/2 for late",
          tooth_pareto_auc(lambda r: R.pareto_auc(r)["auc"]))
    check("K14 paper: that tooth fires on an auc that ignores when attainment arrived",
          not tooth_pareto_auc(weakened_pareto_auc))

    def tooth_beta_schedule(fn):
        lo, mid, hi = fn(0), fn(0.5), fn(1)
        return (lo["fanout_target"] <= mid["fanout_target"] <= hi["fanout_target"]
                and lo["stagnation_rounds"] <= mid["stagnation_rounds"] <= hi["stagnation_rounds"]
                and lo["prune_floor"] >= mid["prune_floor"] >= hi["prune_floor"]
                and fn(0.5)["beta"] == Fraction(1, 2))

    def weakened_beta_schedule(_beta):
        return {"beta": Fraction(0), "fanout_target": 2, "stagnation_rounds": 3,
                "prune_floor": Fraction(1, 2)}   # beta never reaches the thresholds

    check("K15 paper: beta moves width/patience/pruning monotonically, and is carried",
          tooth_beta_schedule(R.beta_schedule))
    check("K15 paper: that tooth fires on a schedule that ignores beta",
          not tooth_beta_schedule(weakened_beta_schedule))

    def tooth_default_beta(fn):
        boot = fn([])
        improving = fn([{"live_best": 1.0, "beta": 0.4, "sweep": []},
                        {"live_best": 1.4, "beta": 0.4, "sweep": []}])
        plateau_raise = fn([
            {"live_best": 1.0, "beta": 0.4, "work": 100, "sweep": []},
            {"live_best": 1.0, "beta": 0.4, "work": 100,
             "sweep": [{"beta": 0.8, "attainment": 1.4, "work": 150, "parallel_penalty": 0.3}]}])
        high_tried = fn([
            {"live_best": 1.0, "beta": 0.9, "work": 100, "sweep": []},
            {"live_best": 1.0, "beta": 0.9, "work": 100,
             "sweep": [{"beta": 0.8, "attainment": 0.9, "work": 180, "parallel_penalty": 0.9}]}])
        # a manifest with no beta at all: real, because an earlier writer produced
        # `"beta": null`, and reading it as a number crashed the rule.
        no_beta = fn([{"live_best": 1.0, "beta": None, "sweep": []},
                      {"live_best": 1.2, "beta": None, "sweep": []}])
        return (boot["rule"] == 4 and boot["beta"] == 0.6
                and improving["rule"] == 1 and improving["beta"] == 0.4
                and plateau_raise["rule"] == 2 and 0.4 < plateau_raise["beta"] <= 0.6
                and high_tried["rule"] == 3 and high_tried["beta"] < 0.9
                and no_beta["rule"] == 4 and no_beta["beta"] == 0.6)

    def weakened_default_beta(_history):
        return {"beta": 1.0, "rule": 2, "reason": "always more"}   # never keeps or lowers

    check("K16 paper: default_beta implements all four cross-cycle rules",
          tooth_default_beta(R.default_beta))
    check("K16 paper: that tooth fires on a rule that only ever raises beta",
          not tooth_default_beta(weakened_default_beta))

    ctx = {"history": [], "fallback_branch_count": 2, "fallback_refine_count": 3,
           "hard_max_branch_count": 10, "hard_max_refine_count": 8, "worker_cap": 6,
           "trace_branch_count": 5, "trace_refine_count": 6}

    def tooth_plan_grid(fn):
        boot = fn(ctx)
        over = fn({**ctx, "history": [{"planned_branch_count": 4, "planned_refine_count": 2,
                                       "all_directions_plateaued": True,
                                       "uncovered_direction_classes": 2}]})
        return (boot["branch_count"] == 2 and boot["refine_count"] == 3
                and boot["reason"] and boot["in_support"] is True
                and over["branch_count"] == 5 and over["rule"] == "all_plateau_while_classes_uncovered"
                # a plan beyond the frozen trace cannot earn replay reward
                and fn({**ctx, "hard_max_branch_count": 99, "worker_cap": 99,
                        "history": [{"planned_branch_count": 99, "planned_refine_count": 99,
                                     "roots_that_improved_early": 1}]})["in_support"] is False)

    def weakened_plan_grid(c):
        p = dict(c)
        return {"branch_count": p["hard_max_branch_count"], "refine_count": p["hard_max_refine_count"],
                "rule": "x", "reason": None, "in_support": True}   # caps only, no evidence

    check("K17 paper: plan_grid always returns an explicit plan with a reason, and the "
          "out-of-support rule refuses a plan the trace cannot support",
          tooth_plan_grid(R.plan_grid))
    check("K17 paper: that tooth fires on a planner that ignores evidence and support",
          not tooth_plan_grid(weakened_plan_grid))

    def tooth_reopen(fn):
        # branch 7: an environment failure -> hard. branch 8: a code error -> repairable,
        # never closed. branch 9: an environment failure FOLLOWED BY a success -> the
        # success cancels the closure, so 9 must come back out of `closed`.
        obs = {7: [{"error": "boom", "fail_class": "env_dependency"}],
               8: [{"error": "boom", "fail_class": "variable_code_error"}],
               9: [{"error": "boom", "fail_class": "env_dependency"},
                   {"error": None, "fail_class": "ok", "valid": False}]}
        closed, reopened, newly = fn({7, 9}, obs)
        cls8 = R.classify_branch(obs[8], sufficient_valid_evidence=False)["class"]
        cls9 = R.classify_branch(obs[9])["class"]
        return (7 in closed and 8 not in closed and 9 not in closed
                and reopened == [9] and newly == []
                and cls8 == "repairable" and cls9 is None)

    def weakened_reopen(closed, *_a, **_k):
        # closure is sticky and env-dependency is the only class it knows: a later
        # success never reopens, and a repairable failure is never distinguished.
        return (set(closed) | {8}, [], [])

    check("K18 paper: success reopens a closed branch, and a repairable failure is not closed",
          tooth_reopen(lambda c, o: R.update_closed(c, o, sufficient_valid_evidence=False)))
    check("K18 paper: that tooth fires on a closure rule that never reopens",
          not tooth_reopen(weakened_reopen))

    def tooth_portfolio(fn):
        got = fn(["e1", "e2"], ["n1"], ["r1"], frontier={"e1", "e2", "n1", "r1", "r2"},
                 W=3, parents={"e1": "r0", "e2": "e1", "n1": "r0", "r1": "r0", "r2": "r0"})
        return (len(got["batch"]) <= 3 and got["no_duplicates"] and got["no_parent_and_child"]
                and got["at_most_one_recovery"] and "exploration" in got["roles_represented"]
                and not got["random_sampling"] and not got["singleton_by_default"])

    def weakened_portfolio(exploitation, exploration, recovery, *, frontier, W,
                           closed=frozenset(), parents=None):
        # fills by priority only: the child wins a slot next to its own parent, and the
        # exploration/recovery representation rule is not honoured.
        return {"batch": sorted(list(exploitation) + list(recovery))[:W],
                "reasons": [], "refusals": [], "roles_represented": [],
                "at_most_one_recovery": True, "within_W": True, "no_duplicates": True,
                "no_parent_and_child": False, "random_sampling": False,
                "singleton_by_default": False}

    check("K19 paper: one portfolio batch, legal, roles represented, never parent+child",
          tooth_portfolio(R.portfolio_batch))
    check("K19 paper: that tooth fires on a batch that fills by priority and pairs a "
          "parent with its own child",
          not tooth_portfolio(weakened_portfolio))

    # the branch x attempt reading, which is the coordinate system plan_grid plans in
    grid3 = {"run": "grid3", "nodes": [
        node("r0", None, "root"),
        node("d1", "r0", "dispatch"), node("x1", "d1", "exec"), node("x2", "x1", "exec"),
        node("c:A", "x2", "claim", score=2),
        node("d2", "r0", "dispatch"), node("x3", "d2", "exec"),
        node("d3", "r0", "dispatch"), node("x4", "d3", "exec")]}
    bv = T.branches(grid3)
    check("K12 paper: the branch x attempt grid reads back exactly (3 branches, depth 2)",
          bv["grid"] == {"branch_count": 3, "refine_count": 2} and bv["splits"] == []
          and bv["branch_count_is_exact"] is True,
          str(bv["grid"]) + " splits=" + str(bv["splits"]))
    fork = {"run": "fork", "nodes": [
        node("r0", None, "root"),
        node("d1", "r0", "dispatch"), node("x1", "d1", "exec"),
        node("d2", "x1", "dispatch"), node("d3", "x1", "dispatch")]}
    bv2 = T.branches(fork)
    check("K12 paper: a fork is reported, not smoothed, and the branch count is called a "
          "lower bound",
          bv2["splits"] == ["x1"] and bv2["branch_count_is_exact"] is False,
          str(bv2["splits"]))

    # the two objectives must be means over the SAME pool. Wiring them to different
    # pools (one excluded, one not) produced two numbers from two populations shown as a
    # comparison; that happened here, and this is the tooth that would have caught it.
    scored_tree = {"run": "scored", "nodes": [
        node("r0", None, "root"), node("d1", "r0", "dispatch"),
        node("x1", "d1", "exec"), node("c:A", "x1", "claim", score=4)]}
    unscoreable = claim_less_tree("unscoreable")
    cands = [("serial", R.policy_serial), ("fanout", R.policy_fanout)]
    want = R.sweep_paper_reward([("serial", R.policy_serial)], [scored_tree],
                                W=4, lam=1)["serial"]["mean_reward"]
    mixed = R.sweep_paper_reward([("serial", R.policy_serial)],
                                 [scored_tree, unscoreable], W=4, lam=1)["serial"]["mean_reward"]

    def tooth_one_pool(fn):
        out = fn(cands, [scored_tree, unscoreable], b1=1, b2=2, W=4, incumbent="serial")
        return out["pool_size"] == 1 and out["paper"]["serial"]["mean_reward"] == want

    def weakened_one_pool(candidates, pool, **kw):
        # applies the pool rule to the Eq(1) table only, leaving the paper table over the
        # raw pool: two populations, one comparison.
        res = R.compare(candidates, pool, b1=kw["b1"], b2=kw["b2"], W=kw["W"],
                        incumbent=kw["incumbent"])
        sweep = R.sweep_paper_reward(candidates, pool, W=kw["W"], lam=1)
        return {"eq1": res, "paper": sweep,
                "pool_size": res["pool_size"], "pool_excluded_count": res["pool_excluded_count"],
                "pool_excluded": res["pool_excluded"], "same_pool": False}

    check("K20 both objectives are means over ONE pool (excluding the unscoreable run "
          "from both tables, which moves the paper mean)",
          tooth_one_pool(R.compare_both) and want != mixed,
          f"kept={want} mixed={mixed}")
    check("K20 that tooth fires when the paper table is left over the raw pool",
          not tooth_one_pool(weakened_one_pool))

    # ------------------------------------------------- the live cycle's sidecars (role 2/3)
    #
    # Without these files `default_beta` and `plan_grid` have no input: measured, 0 such
    # files existed, so the cross-cycle half of the paper's loop was callable but inert.

    def tooth_beta_sweep(fn):
        """The sweep is non-degenerate iff beta moves the attainment/work trade-off."""
        live = fn([scored_tree], grid=(0.0, 1.0), W=4, lam=1)
        flat = fn([scored_tree], grid=(0.5, 0.5), W=4, lam=1)   # the grid itself is flat
        return live["non_degenerate"] is True and flat["non_degenerate"] is False

    def weakened_beta_sweep(_trees, *, grid=(0.0, 1.0), W=4, lam=1, **_kw):
        # a family whose beta does nothing: every point identical, and still called
        # non-degenerate -- which is the reading this tooth exists to refuse.
        pts = [{"beta": float(b), "auc": Fraction(1, 2), "parallel_penalty": Fraction(1, 2),
                "reward": Fraction(0), "attainment": 4, "work": 1, "decision_rounds": 1}
               for b in grid]
        return {"points": pts, "non_degenerate": True}

    check("K21 role 2: the beta sweep reports non-degeneracy only when beta moves the "
          "attainment/work trade-off",
          tooth_beta_sweep(R.beta_sweep))
    check("K21 role 2: that tooth fires on a sweep that calls a flat grid non-degenerate",
          not tooth_beta_sweep(weakened_beta_sweep))

    def tooth_beta_policy(fn):
        """High beta is more patient than low beta: it must not reveal fewer cells."""
        lo = R.evaluate(fn(0.0), scored_tree, b1=0, b2=0, W=4)
        hi = R.evaluate(fn(1.0), scored_tree, b1=0, b2=0, W=4)
        return (hi["cells"] > lo["cells"] and lo["rounds"] <= hi["rounds"]
                and R.beta_schedule(0.0)["fanout_target"] == 1)

    def weakened_beta_policy(_beta, W=4):
        return R.policy_fanout        # ignores beta entirely

    check("K21 role 1: the beta-parameterised policy really moves with beta",
          tooth_beta_policy(R.policy_beta))
    check("K21 role 1: that tooth fires on a policy that ignores beta",
          not tooth_beta_policy(weakened_beta_policy))

    def tooth_manifest_roundtrip(fn):
        """Write both sidecars into a temp cycle, read them back, and compare numbers.

        The property is the **round trip**: a manifest that cannot be read back -- or that
        reads back with different numbers -- is a cycle the loop will mis-learn from, and
        that is invisible unless the written file is re-read rather than assumed.
        """
        # the engine's own layout, spelled as `corpus_dirs` spells it: a run lives under
        # a `workspace-*` directory. Building the probe anywhere else made `corpus_dirs`
        # find nothing, and the trace support a plan is measured against came out (0,0)
        # while every other check passed -- the layout is part of the contract.
        cyc = _tmp / "workspace-probe" / "ar-run-cycle-probe"
        cyc.mkdir(parents=True, exist_ok=True)
        (cyc / "dispatch.jsonl").write_text(json.dumps(
            {"role": "lead", "agent": "a", "result": "ok", "phase": "EXECUTE",
             "ts": "2026-01-01T00:00:00"}) + "\n")
        (cyc / "artifacts").mkdir(exist_ok=True)
        (cyc / "artifacts" / "provenance.jsonl").write_text(json.dumps(
            {"script": "s", "exit": 0, "artifact": "o.txt", "ts": "2026-01-01T00:00:01"}) + "\n")
        (cyc / "claims.jsonl").write_text(json.dumps(
            {"id": "C1", "kind": "claim", "statement": "s", "status": "verified",
             "channels": {"determinism": {"status": "PASS"}, "hardcode_scan": {"status": "FAIL"}}}) + "\n")
        (cyc / "run.json").write_text(json.dumps({"created": "2026-01-01T00:00:00",
                                                  "finished": "2026-01-01T00:10:00",
                                                  "terminal": "EXHAUSTED"}) + "\n")
        out = fn(cyc, W=4, lam=1, root=_tmp)
        back = R.live_manifests(_tmp)
        if len(back) != 1:
            return False
        m = back[0]
        return (m["run"] == "ar-run-cycle-probe" and m["live_best"] == out["manifest"]["live_best"]
                and m["cells"] == out["manifest"]["cells"]
                and m["attempts"] == out["manifest"]["attempts"]
                and m["sweep"] == out["manifest"]["sweep"]
                and (cyc / "beta_sweep.json").is_file())

    def weakened_sidecars(run_dir, **_kw):
        # writes the sweep but no manifest: the cycle leaves a file the loop cannot order
        # or read, and nothing says so.
        run_dir = pathlib.Path(run_dir)
        (run_dir / "beta_sweep.json").write_text("{}\n")
        return {"manifest": {"run": run_dir.name, "live_best": None, "cells": 0,
                             "attempts": 0, "sweep": []}}

    check("K22 the cycle sidecars round-trip: what is written is what is read back",
          tooth_manifest_roundtrip(R.write_cycle_sidecars))
    check("K22 that tooth fires on a cycle that leaves no readable manifest",
          not tooth_manifest_roundtrip(weakened_sidecars))

    # the loop closing: one input set feeds both the beta default and the grid plan
    man = R.cycle_manifest(_tmp / "workspace-probe" / "ar-run-cycle-probe",
                           sweep=None, beta=0.4)
    m2 = dict(man, run="ar-run-cycle-probe-2", live_best=(man["live_best"] or 0) + 1,
              beta=0.4, work=man["work"], sweep=[])
    ctx = R.plan_context(_tmp, fallback_branch_count=2, fallback_refine_count=1)
    nxt = R.next_cycle_plan(_tmp, fallback_branch_count=2, fallback_refine_count=1)
    # the support is checked against an INDEPENDENT max over the same class -- never one
    # enumerator on both sides of a comparison
    ind_w = ind_r = 0
    for d in T.corpus_dirs(_tmp):
        tt = T.reconstruct(d)
        if len(tt["nodes"]) <= 1:
            continue
        g = T.branches(tt)["grid"]
        ind_w = max(ind_w, g["branch_count"])
        ind_r = max(ind_r, g["refine_count"])
    check("K23 the loop reads ONE input set: plan context and beta default both come from "
          "the recorded manifests, with the replay support measured independently",
          bool(ctx["history"]) and ctx["trace_branch_count"] == ind_w
          and ctx["trace_refine_count"] == ind_r
          and nxt["plan"]["in_support"] is True
          and nxt["default_beta"]["rule"] == 4
          and R.default_beta([m2, dict(m2, live_best=m2["live_best"] + 1)])["rule"] == 1,
          f"support=({ctx['trace_branch_count']},{ctx['trace_refine_count']}) "
          f"independent=({ind_w},{ind_r}) "
          f"plan={nxt['plan']['branch_count']}/{nxt['plan']['refine_count']} "
          f"beta_rule={nxt['default_beta']['rule']}")

    # the layout contract: the two sidecars exist from `init` as explicit bootstrap files,
    # and `ar finish` replaces them with the measured cycle. check_docs refuses a
    # documented run file that `init` does not create, and this is that rule's tooth.
    boot_dir = _tmp / "workspace-probe" / "ar-run-bootstrap-probe"
    boot_dir.mkdir(parents=True, exist_ok=True)

    def tooth_layout(fn):
        fn(boot_dir)
        # `.get` throughout: a tooth that raises on a short file is not a tooth that
        # fires -- it is a tooth that dies before it can report anything.
        m = json.loads((boot_dir / "live_cycle_manifest.json").read_text())
        sw = json.loads((boot_dir / "beta_sweep.json").read_text())
        return (m.get("stage") == "bootstrap" and sw.get("stage") == "bootstrap"
                and m.get("live_best") is None and sw.get("points") == []
                and sw.get("non_degenerate") is None
                and len(m.get("evidence_absent") or []) >= 6)

    def weakened_layout(run_dir):
        # writes the manifest only: the layout promises two files and leaves one
        (pathlib.Path(run_dir) / "live_cycle_manifest.json").write_text('{"stage": "bootstrap"}')

    check("K24 the run layout is honest from `init`: both sidecars exist, marked bootstrap, "
          "with every measurement absent and NAMED rather than zero",
          tooth_layout(R.bootstrap_manifest))
    check("K24 that tooth fires when `init` leaves one of the two files out",
          not tooth_layout(weakened_layout))

    print()
    print("all replay tests passed" if not fails else f"{len(fails)} FAILED: {fails}")
    sys.exit(1 if fails else 0)
