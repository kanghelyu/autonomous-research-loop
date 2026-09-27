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

print()
print("all replay tests passed" if not fails else f"{len(fails)} FAILED: {fails}")
sys.exit(1 if fails else 0)
