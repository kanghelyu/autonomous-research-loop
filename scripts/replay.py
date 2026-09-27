#!/usr/bin/env python3
"""`replay` — score an exploration policy on recorded engine history.

    python3 scripts/replay.py corpus   [--root DIR] [--json]
    python3 scripts/replay.py tree     --run DIR [--record] [--check] [--json]
    python3 scripts/replay.py rounds   --run DIR
    python3 scripts/replay.py sweep    [--b1 FRAC] [--b2 FRAC] [--kbar "1,2,4,8"]
    python3 scripts/replay.py compare  (--run DIR | --corpus) [--b1] [--b2] [--W] [--json]
    python3 scripts/replay.py pair     --run DIR [--b1] [--b2] [--W]
    python3 scripts/replay.py predicts [--root DIR]
    python3 scripts/replay.py propose  --out DIR --name NAME [--corpus] [--b1] [--b2]
    python3 scripts/replay.py ratify   --out DIR --by WHO [--note TEXT]
    python3 scripts/replay.py adopt    --out DIR [--corpus] [--b1] [--b2]
    python3 scripts/replay.py selftest

It is also wired as `ar replay` so the loop reaches it the way it reaches every
other engine capability. Every number this prints is computed with
`fractions.Fraction` -- there is no float on a path a verdict turns on.

What it does **not** do: it does not run a policy, does not regenerate an outcome
and does not re-evaluate a claim. It scores a policy on the tree a run already
recorded, which is what makes the score cost zero executions -- and is also exactly
why the score cannot see a branch nobody recorded (printed on every comparison).
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys
from fractions import Fraction

HERE = pathlib.Path(__file__).resolve().parent
#: The bundle directory (the parent of the ARL repository), which is the parent of
#: every `workspace-*/ar-run-*` the corpus lives under. Derived, never typed: a
#: literal home directory in a script is the portability failure `check_docs.py`
#: exists to catch.
BUNDLE_ROOT = HERE.parent.parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from arlib import replay as R  # noqa: E402
from arlib import tree as T    # noqa: E402


def _frac(text: str) -> Fraction:
    return Fraction(text)


def _print_pool_bias() -> None:
    print(R.POOL_BIAS_LINE)


def _print_pool_rule(res: dict) -> None:
    """Print the K3 pool rule once, with the excluded member set and the count."""
    print(R.POOL_RULE_LINE)
    print(f"  excluded: {res['pool_excluded_count']} run(s) with no scored claim "
          f"{res['pool_excluded']}")
    for name, hits in res.get("unscored_hits", {}).items():
        if hits:
            print(f"  unscored node(s) reached by {name!r}: {hits} "
                  f"<- excluded from `best`; NOT a quality of zero")


def load_pool(args) -> list[dict]:
    if getattr(args, "run", None):
        return [T.reconstruct(args.run)]
    root = getattr(args, "root", None) or str(BUNDLE_ROOT)
    return [T.reconstruct(d) for d in T.corpus_dirs(root)]


def _corpus_flag(q) -> None:
    """`--corpus` is the explicit spelling of the default pool (every measured run)."""
    q.add_argument("--corpus", action="store_true",
                   help="score on every measured run tree (the default when --run is absent)")


def _root_open_flag(q) -> None:
    """The paper's root transition, exposed so the rule in force is never implicit.

    ``one`` (default) is the paper: *"replay returns the earliest-created child of
    ``r`` ... opening one previously unrevealed branch"*. ``all`` is the earlier
    behaviour (every unrevealed root child at once), kept because results scored under
    it are on record.
    """
    q.add_argument("--root-open", dest="root_open", choices=("one", "all"), default="one",
                   help="root transition in replay: 'one' branch per selection (paper) "
                        "or 'all' at once (earlier behaviour)")


# ------------------------------------------------------------------- subcommands


def cmd_corpus(args) -> int:
    rep = T.corpus_report(args.root or BUNDLE_ROOT)
    if args.json:
        print(json.dumps(rep, indent=2, ensure_ascii=False))
        return 0
    print(f"class            : {rep['root']}/{rep['class']}")
    print(f"run directories  : {rep['run_count']}")
    print(f"non-empty trees  : {rep['non_empty_count']}")
    print(f"total nodes      : {rep['total_nodes']}")
    print(f"empty trees      : {rep['empty_count']}")
    print("empty-tree member set (named, not skipped silently):")
    for name in rep["empty_member_set"]:
        print(f"    {name}")
    print(f"claim-key collisions resolved (K7, ordinal in every key): "
          f"{rep['collision_total']} across {rep['collision_run_count']} run(s)")
    for name in rep["collision_runs"]:
        print(f"    {name}")
    excluded = sorted(r["name"] for r in rep["per_run"] if r["scored_claim_count"] == 0)
    print(R.POOL_RULE_LINE)
    print(f"  pool: {rep['run_count'] - len(excluded)} of {rep['run_count']} run(s) have a "
          f"scored claim; excluded {len(excluded)} (named, not counted):")
    for name in excluded:
        print(f"    {name}")
    sizes = sorted(((r["nodes"], r["name"]) for r in rep["per_run"]), reverse=True)
    over = [(n, name) for n, name in sizes if n > 31]
    print(f"node counts (per reconstructed tree, rows + root): max {sizes[0][0]} "
          f"({sizes[0][1]}); {len(over)} run(s) exceed 31 nodes:")
    for n, name in over:
        print(f"    {name}  {n}")
    # The branch x attempt grid, which is the coordinate system `plan_grid` plans in and
    # the bound the replay out-of-support rule measures a plan against: a plan is capped
    # by the largest (branch_count, refine_count) any frozen trace actually has.
    grids = []
    for d in T.corpus_dirs(args.root or BUNDLE_ROOT):
        tree = T.reconstruct(d)
        if not tree["nodes"][1:]:
            continue
        bv = T.branches(tree)
        grids.append((bv["grid"]["branch_count"], bv["grid"]["refine_count"],
                      len(bv["splits"]), pathlib.Path(tree["run"]).name))
    if grids:
        mb = max(g[0] for g in grids)
        mr = max(g[1] for g in grids)
        forks = [g for g in grids if g[2]]
        print(f"grid (branch x attempt): max branch_count {mb}, max refine_count {mr} "
              f"-> the widest replay support the corpus can offer is "
              f"({mb}, {mr})")
        print(f"  trees that fork below the root (branch_count is then a lower bound): "
              f"{len(forks)} of {len(grids)}")
        for b, r, s, name in sorted(forks, reverse=True)[:5]:
            print(f"    {name}  grid=({b}, {r})  splits={s}")
    return 0


def cmd_tree(args) -> int:
    rec = T.reconstruct(args.run)
    if args.record:
        out = T.record_tree(args.run)
        print(f"recorded tree written: {out['path']}")
        print(f"nodes appended       : {out['added_count']}")
        for i in out["added"]:
            print(f"    + {i}")
    if args.check:
        recorded = {n["id"] for n in T.load_recorded(args.run)}
        recon = set(rec["member_set"])
        print(f"reconstructed node-id member set ({len(recon)}):")
        print("    " + " ".join(sorted(recon)))
        print(f"recorded tree.jsonl member set  ({len(recorded)}):")
        print("    " + (" ".join(sorted(recorded)) if recorded else "(tree.jsonl absent or empty)"))
        print(f"member sets agree: {recorded == recon}")
        if recorded != recon:
            print(f"    only reconstructed: {sorted(recon - recorded)}")
            print(f"    only recorded     : {sorted(recorded - recon)}")
        return 0 if recorded == recon else 1
    if args.json:
        print(json.dumps(rec, indent=2, ensure_ascii=False))
        return 0
    print(f"run             : {rec['run']}")
    print(f"source rows     : {rec['source_rows']}")
    print(f"nodes           : {rec['stats']['nodes']}  by kind {rec['stats']['by_kind']}")
    print(f"tie groups      : {rec['stats']['tie_groups']} (nodes tied: {rec['stats']['tied_nodes']})")
    print(f"no deterministic parent: {rec['stats']['no_deterministic_parent_count']} "
          f"{rec['stats']['no_deterministic_parent']}")
    print(f"claim-key collisions resolved (naive `c:<id>`): "
          f"{rec['stats']['claim_key_collisions_resolved']} "
          f"colliding ids={rec['stats']['claim_key_colliding_ids']}")
    print(f"unscored claims : {len(rec['stats']['unscored_claims'])} "
          f"{rec['stats']['unscored_claims']}   scored claims: {rec['stats']['scored_claim_count']}")
    print(f"parent rule     : {rec['stats']['parent_rule']}")
    print(f"{'id':<10}{'parent':<10}{'kind':<10}{'score':>5} {'p':>3} {'f':>3} {'s':>3} {'d':>3} {'frac':>6}  ref")
    for n in rec["nodes"]:
        print(f"{n['id']:<10}{str(n['parent']):<10}{n['kind']:<10}{n['score']:>5} "
              f"{n['passed']:>3} {n['failed']:>3} {n['skipped']:>3} {n['declared']:>3} "
              f"{n['frac']:>6.3f}  {n['ref']}")
    return 0


def cmd_rounds(args) -> int:
    d = T.derive_rounds(args.run)
    print(f"rule              : {d['rule']}")
    print(f"rounds recorded   : {d['rounds_recorded']}  "
          f"(review/rounds.jsonl is empty -- the batch dimension is DERIVED, not recorded)")
    print(f"round count       : {d['round_count']}")
    print(f"round sizes       : {d['round_sizes']}")
    print(f"ambiguous phases  : {d['ambiguous_count']} {d['ambiguous_phases']}")
    return 0


def cmd_sweep(args) -> int:
    b1 = _frac(args.b1)
    b2 = _frac(args.b2)
    grid = [_frac(x) for x in args.kbar.split(",") if x.strip()]
    print(f"objective: V = best - b1*N + b2*N/max(1,kbar)   with b1={b1} b2={b2}")
    print("coefficient of N (governs 'more attempts'): b2/max(1,kbar) - b1")
    print("K4 also names a coefficient 'b2 - b1/kbar'; it does not follow from the "
          "objective above and is printed beside the true one (see references/replay.md).")
    print(f"{'kbar':>6} {'max(1,kbar)':>12} {'coeff_true':>12} {'coeff_named':>12} "
          f"{'prefers_more_attempts':>22}")
    for kb in grid:
        c = R.volume_coefficient(kb, b1, b2)
        named = c["coefficient_criterion_named"]
        print(f"{str(kb):>6} {str(c['max_1_kbar']):>12} {str(c['coefficient_true']):>12} "
              f"{str(named):>12} {str(c['prefers_more_attempts']):>22}")
    x = R.crossover(b1, b2)
    print(f"crossover (governing): objective prefers more attempts iff b2 > b1*max(1,kbar); "
          f"at b1={b1},b2={b2} the flip is at kbar = {x['governing_flip_kbar']}")
    print(f"crossover (K4-named form): {x['criterion_flip_kbar']}  <- the reciprocal; a defect")

    # The second objective: what the paper's *implementation* ranks by, printed beside
    # the first so that neither can be read as the whole story (see the note above
    # `effective_sequential_rounds`).
    if args.run:
        tree = T.reconstruct(args.run)
        if R.run_excluded(tree):
            print(f"run              : {tree['run']}")
            print("POOL RULE: this run has no scored claim, so it is out of the pool: its "
                  "`best` is undefined and neither objective is defined on it. `--run` a run "
                  "with a scored claim, or use `--corpus`.")
            return 0
        grid = T.branches(tree)
        lam = _frac(args.lam)
        print(f"run              : {tree['run']}")
        print(f"grid (branch x attempt): {grid['grid']}  "
              f"branch_count_exact={grid['branch_count_is_exact']}  splits={grid['splits']}")
        print(f"root_open        : {args.root_open}  (paper: 'one' -- the root opens exactly "
              f"one branch per selection)")
        print(f"{'candidate':<18}{'auc':>10}{'par_pen':>10}{'Eq(1) V':>10}{'paper reward':>34}")
        rows = R.sweep_paper_reward(_candidates(), [tree], W=args.W, lam=lam,
                                    root_open=args.root_open)
        for name, fn in _candidates():
            v1 = R.evaluate(fn, tree, b1=b1, b2=b2, W=args.W,
                            root_open=args.root_open)["V"]
            r = rows[name]
            print(f"{name:<18}{float(r['mean_auc']):>10.3f}"
                  f"{float(r['mean_parallel_penalty']):>10.3f}{str(v1):>10}"
                  f"{str(r['mean_reward']):>34}")
        fan = R.evaluate(R.policy_fanout, tree, b1=b1, b2=b2, W=args.W,
                         root_open=args.root_open)
        pr = R.paper_reward(fan, W=args.W, lam=lam)
        print(f"paper objective : {pr['objective']} with lambda={lam} "
              f"(fanout: auc={pr['auc']} penalty={pr['parallel_penalty']} "
              f"esr={pr['effective_sequential_rounds']} probes={pr['probes']})")
        print("both are printed and neither is the whole story: Eq(1) is what the paper's "
              "prose promises, `pareto.reward` is what its prompt ranks by")
    _print_pool_bias()
    return 0


def cmd_pair(args) -> int:
    tree = T.reconstruct(args.run)
    b1, b2 = _frac(args.b1), _frac(args.b2)
    ghost = "node-that-was-never-recorded"
    pair = R.score_pair(R.policy_fanout, R.with_ghost(R.policy_fanout, ghost),
                        tree, b1=b1, b2=b2, W=args.W, root_open=args.root_open)
    print(f"run              : {tree['run']}")
    print(f"root_open        : {pair['root_open']}")
    print(f"A  (fanout)            V={pair['A']['V']}  revealed={pair['A']['revealed']}")
    print(f"B  (fanout + ghost id) V={pair['B']['V']}  revealed={pair['B']['revealed']}")
    print(f"named-but-unrecorded id ignored: {pair['reported_ignored']}")
    print(f"same V: {pair['same_V']}   same revealed set: {pair['same_revealed']}")
    _print_pool_bias()
    return 0 if (pair["same_V"] and pair["same_revealed"]) else 1


def _candidates():
    return [(name, fn) for name, fn in R.REFERENCE_POLICIES.items()]


def cmd_compare(args) -> int:
    pool = load_pool(args)
    b1, b2 = _frac(args.b1), _frac(args.b2)
    cands = _candidates()
    # the incumbent is the reference `serial` policy; it is always in the set.
    # Both objectives are computed by `compare_both`, over ONE pool: the pool rule is
    # applied once there, so the Eq(1) column and the paper column are means over the
    # same worlds (see its docstring -- wiring them to two different pools was a real
    # defect, caught by the numbers disagreeing in the fourth decimal).
    both = R.compare_both(cands, pool, b1=b1, b2=b2, W=args.W, incumbent=args.incumbent,
                          lam=Fraction(args.lam), root_open=args.root_open)
    res, paper = both["eq1"], both["paper"]
    if args.json:
        print(json.dumps({k: v for k, v in res.items() if k != "per_run"},
                         indent=2, ensure_ascii=False, default=str))
    else:
        print(f"pool size        : {res['pool_size']}")
        print(f"b1={b1} b2={b2} W={args.W} root_open={res['root_open']} lambda={args.lam}")
        print(f"{'candidate':<18}{'mean Eq(1) V':>16}{'mean paper reward':>20}"
              f"{'rank(paper)':>13}")
        paper_rank = sorted(cands, key=lambda c: (-paper[c[0]]["mean_reward"], c[0]))
        order = {name: i + 1 for i, (name, _) in enumerate(paper_rank)}
        for name, _ in cands:
            print(f"{name:<18}{float(res['mean'][name]):>16.4f}"
                  f"{float(paper[name]['mean_reward']):>20.4f}{order[name]:>13}")
        print(f"incumbent        : {res['incumbent']}  mean={res['incumbent_mean']}")
        print(f"winner           : {res['winner']}  mean={res['winner_mean']}")
        print(f"adopted          : {res['adopted']}")
        print(f"refused (strictly worse than incumbent): {res['refused']}")
        print("(rewards are means of exact Fractions, displayed rounded; --json carries them exact)")
        pw = paper_rank[0][0]
        verdict = "AGREE" if pw == res["winner"] else (
            "DISAGREE -- a fact about the two objectives, not about the policies")
        print(f"paper-objective argmax : {pw}   Eq(1) argmax : {res['winner']}   {verdict}")
        # The hazard is named rather than left to be discovered: the paper's reward and the
        # null policy live on different scales -- `stop` scores 0 with no probe, while any
        # policy that spends probes pays lambda * penalty out of an attainment area that
        # this module normalises into [0, 1]. So a ported-out reward with an uncalibrated
        # lambda can prefer doing nothing. Printed with the value of lambda at which the
        # incumbent starts to beat the null policy.
        null_r = paper.get("stop", {}).get("mean_reward")
        inc = paper[res["incumbent"]]
        if null_r is not None and inc["mean_parallel_penalty"] > 0:
            cross = inc["mean_auc"] / inc["mean_parallel_penalty"]
            print(f"lambda note      : `stop` scores {float(null_r):.4f}; the incumbent "
                  f"({res['incumbent']}) beats it only for lambda < {float(cross):.4f}. With "
                  f"lambda={args.lam} the null policy is "
                  f"{'AHEAD' if null_r > inc['mean_reward'] else 'behind'} the incumbent.")
    _print_pool_rule(res)
    _print_pool_bias()
    return 0


def cmd_predicts(args) -> int:
    """Resolve P1-P4 on the real corpus, printing the command that resolves each."""
    root = args.root or BUNDLE_ROOT
    rep = T.corpus_report(root)
    print(f"[P1] corpus-report over {rep['class']}")
    print(f"     trees non-empty = {rep['non_empty_count']} (predicted >= 370) "
          f"-> {'HELD' if rep['non_empty_count'] >= 370 else 'FAILED'}")
    print(f"     total nodes     = {rep['total_nodes']} (predicted >= 6000) "
          f"-> {'HELD' if rep['total_nodes'] >= 6000 else 'FAILED'}")

    all_trees = [T.reconstruct(d) for d in T.corpus_dirs(root)]
    pool, excluded = R.pool_exclusion(all_trees)
    with_unscored = [t for t in all_trees
                     if any(n["kind"] == "claim" and n["unscored"] for n in t["nodes"])]
    print("[pool] K3 pool rule (one predicate): a run with no scored claim has an "
          "undefined best (every-claim-unscored OR no claim at all)")
    print(f"     runs carrying >=1 unscored claim    : {len(with_unscored)} "
          f"{sorted(pathlib.Path(t['run']).name for t in with_unscored)}")
    print(f"     runs EXCLUDED (no scored claim)     : {len(excluded)} "
          f"{R.excluded_member_set(excluded)}")
    print(f"     pool after exclusion                : {len(pool)} of {len(all_trees)}")
    b1 = Fraction(1)
    print("[P2] sweep b2 over the real pool and look for a ranking reversal")
    policies = [("serial", R.policy_serial), ("fanout", R.policy_fanout),
                ("fanout_after_1", R.policy_after(1)), ("fanout_after_2", R.policy_after(2))]
    grid = [Fraction(i, 4) for i in range(0, 21)]     # b2 = 0 .. 5 in quarters
    ranks = {}
    for b2 in grid:
        means = {}
        for name, pol in policies:
            tot = Fraction(0)
            for t in pool:
                tot += R.evaluate(pol, t, b1=b1, b2=b2, W=4)["V"]
            means[name] = tot / len(pool)
        ranks[b2] = means
    order0 = sorted(ranks[grid[0]], key=lambda n: -ranks[grid[0]][n])
    reversals = []
    for b2 in grid[1:]:
        order = sorted(ranks[b2], key=lambda n: -ranks[b2][n])
        if order != order0:
            reversals.append((str(b2), order))
    print(f"     ordering at b2={grid[0]}: {order0}")
    if reversals:
        b2s, order = reversals[0]
        print(f"     first reversal at b2={b2s}: {order}  -> HELD (a real-pool crossover exists)")
    else:
        print("     no reversal on the swept grid -> FAILED")

    thin_real, thin_vacuous, claims = [], [], []
    for t in all_trees:                      # P3 is corpus-wide: it asks whether the hazard exists
        best = None
        for n in t["nodes"]:
            if n["kind"] != "claim":
                continue
            claims.append((pathlib.Path(t["run"]).name, n["id"], n["passed"], n["declared"], n["frac"]))
            if best is None or n["score"] > best["score"]:
                best = n
        if best is None:
            continue
        if 1 <= best["declared"] <= 2 and best["passed"] >= 1:
            thin_real.append((pathlib.Path(t["run"]).name, best["id"], best["score"],
                              best["declared"], best["passed"]))
        elif best["declared"] == 0:
            thin_vacuous.append((pathlib.Path(t["run"]).name, best["id"], best["score"]))
    print(f"[P3] runs whose best-scoring claim is a thin declaration (declared<=2): "
          f"{len(thin_real) + len(thin_vacuous)} (predicted >= 1) -> "
          f"{'HELD' if (thin_real or thin_vacuous) else 'FAILED'}")
    print(f"     non-vacuous thin (1<=declared<=2 and passed>=1): {len(thin_real)}")
    for r in thin_real:
        print(f"       {r[0]}: {r[1]} score={r[2]} declared={r[3]} passed={r[4]}")
    print(f"     vacuous thin (declared==0, nothing declared -- SKIP is not a pass): "
          f"{len(thin_vacuous)}")
    for r in thin_vacuous:
        print(f"       {r[0]}: {r[1]} score={r[2]}")

    # The K3 hazard itself, exhibited on real corpus rows. The sharpest form is a
    # *thin* claim (declared<=2, all passed) that the fraction ranks above a claim
    # that passed strictly MORE channels -- which is exactly the reward for declaring
    # less that K3 forbids. Failing that, any pair the two orders disagree about.
    thin = [c for c in claims if 1 <= c[3] <= 2 and c[2] >= 1]
    pair = None
    for a in sorted(thin, key=lambda c: (-c[4], -c[2])):
        cands = [c for c in claims if c[2] > a[2] and c[3] and c[4] < a[4]]
        if cands:
            b = max(cands, key=lambda c: (c[2], c[4]))
            pair = (a, b)
            break
    if pair is None:
        for a in sorted(claims, key=lambda c: (-c[2], c[4])):
            cands = [c for c in claims if c[2] < a[2] and c[3] and c[4] > a[4]]
            if cands and a[3]:
                pair = (a, max(cands, key=lambda c: c[4]))
                break
    print("[K3] real-corpus hazard: rank by `passed` vs rank by `passed/declared`")
    if pair:
        a, b = pair          # a: fewer PASS channels, higher fraction.  b: more, lower.
        print(f"     A = {a[0]}:{a[1]}  passed={a[2]} declared={a[3]} frac={a[4]:.3f}")
        print(f"     B = {b[0]}:{b[1]}  passed={b[2]} declared={b[3]} frac={b[4]:.3f}")
        print(f"     rank by passed   : B (passed={b[2]}) > A (passed={a[2]})")
        print(f"     rank by fraction : A (frac={a[4]:.3f}) > B (frac={b[4]:.3f})")
        print("     -> the two orders disagree: the fraction promotes the claim with FEWER "
              "PASS channels, because it declared fewer. That is the reward for declaring "
              "less, and it is why K3's score is the count and never the fraction.")
    else:
        print("     no disagreeing pair found on the corpus")
    return 0


def cmd_propose(args) -> int:
    pool = load_pool(args)
    b1, b2 = _frac(args.b1), _frac(args.b2)
    cands = _candidates()
    res = R.compare(cands, pool, b1=b1, b2=b2, W=args.W, incumbent=args.incumbent)
    trace = {"mean": str(res["mean"].get(args.name, "")),
             "winner": res["winner"], "incumbent_mean": str(res["incumbent_mean"]),
             "pool_size": res["pool_size"]}
    p = R.propose(args.out, name=args.name, trace=trace,
                  rationale=args.rationale or "produced from replay traces")
    print(f"proposal written : {p}")
    print(f"mean on pool     : {trace['mean']}")
    _print_pool_rule(res)
    _print_pool_bias()
    return 0


def cmd_ratify(args) -> int:
    p = R.ratify(args.out, by=args.by, note=args.note or "")
    print(f"ratification written: {p}")
    print(f"by                  : {args.by}")
    return 0


def cmd_adopt(args) -> int:
    pool = load_pool(args)
    b1, b2 = _frac(args.b1), _frac(args.b2)
    cands = _candidates()
    res = R.compare(cands, pool, b1=b1, b2=b2, W=args.W, incumbent=args.incumbent)
    try:
        out = R.adopt(args.out, compare_result=res)
    except R.ReplayError as exc:
        print(str(exc), file=sys.stderr)
        _print_pool_rule(res)
        _print_pool_bias()
        return 2
    print(f"adopted: {out['path']}")
    _print_pool_rule(res)
    _print_pool_bias()
    return 0


def cmd_selftest(_args) -> int:
    """Calibrate the instrument on a tree whose answer is known by hand.

    The tree is deliberately given **two root children**, because that is the only
    shape in which the paper's root transition (``root_open="one"``) differs from the
    earlier behaviour (``"all"``): with one root child the two rules coincide. The
    tree is ``r0 -> {d1 -> x1 -> c:A(3), d2 -> x2 -> c:B(5)}`` and both round counts are
    hand-computed before either is printed. Note what the numbers say: ``V`` comes out
    **equal in both modes** (7), because ``2/rounds < 1`` for both and ``max(1,kbar)``
    clamps to 1 -- so a calibration that watched only ``V`` would be blind to this rule
    entirely. That is why ``rounds`` and the first round's revealed set are asserted
    separately, and why the clamp is worth knowing about before trusting ``V``.
    """
    def node(i, p, k, score=0):
        return {"id": i, "parent": p, "kind": k, "ref": "", "phase": None, "ts": "",
                "passed": score, "failed": 0, "skipped": 0, "declared": score,
                "score": score, "frac": 0.0}
    cal = {"run": "cal", "nodes": [
        node("r0", None, "root"),
        node("d1", "r0", "dispatch"), node("x1", "d1", "exec"),
        node("c:A", "x1", "claim", score=3),
        node("d2", "r0", "dispatch"), node("x2", "d2", "exec"),
        node("c:B", "x2", "claim", score=5)]}
    # all : r1 opens d1+d2 | r2 opens x1+x2 | r3 opens c:A+c:B          -> rounds 3
    # one : r1 opens d1    | r2 opens x1 and d2 | r3 opens c:A+x2
    #                       | r4 opens c:B                             -> rounds 4
    expect = {
        ("stop", "one"): {"best": 0, "N": 0, "rounds": 0, "V": Fraction(0)},
        ("stop", "all"): {"best": 0, "N": 0, "rounds": 0, "V": Fraction(0)},
        ("fanout", "all"): {"best": 5, "N": 2, "rounds": 3, "V": Fraction(7)},
        ("fanout", "one"): {"best": 5, "N": 2, "rounds": 4, "V": Fraction(7)},
    }
    ok = True
    for (name, mode), want in expect.items():
        got = R.evaluate(R.REFERENCE_POLICIES[name], cal, b1=Fraction(1), b2=Fraction(2),
                         W=4, root_open=mode)
        good = all(got[k] == v for k, v in want.items())
        ok &= good
        print(f"calibration {name:8s} root_open={mode:3s} got best={got['best']} N={got['N']} "
              f"rounds={got['rounds']} V={got['V']}  expected {want}  -> "
              f"{'OK' if good else 'MISMATCH'}")
    first = {m: R.evaluate(R.policy_fanout, cal, b1=1, b2=2, W=4, root_open=m)["trace"][0]["revealed"]
             for m in ("all", "one")}
    good = first["all"] == ["d1", "d2"] and first["one"] == ["d1"]
    ok &= good
    print(f"calibration root transition: first round reveals {first['all']} under 'all' and "
          f"{first['one']} under 'one' (paper: one branch) -> {'OK' if good else 'MISMATCH'}")
    pair = R.score_pair(R.policy_fanout, R.with_ghost(R.policy_fanout, "ghost"),
                        cal, b1=Fraction(1), b2=Fraction(2))
    good = pair["same_V"] and pair["same_revealed"]
    ok &= good
    print(f"calibration prefix-only: same_V={pair['same_V']} "
          f"same_revealed={pair['same_revealed']} -> {'OK' if good else 'MISMATCH'}")

    # the paper's parallel-penalty algebra, on traces whose answers are known by hand
    # before being printed: serial (k=1 each round) -> 1; full batches of W -> 1/W;
    # half-full batches of 2 -> ceil(2/4)/2 = 1/2.
    W = 4
    hand = [
        ("serial k=1 x4", [{"batch": 1}] * 4, Fraction(4, 4)),
        ("full batches k=W x2", [{"batch": 4}] * 2, Fraction(2, 8)),
        ("half batch k=2 x2", [{"batch": 2}] * 2, Fraction(2, 4)),
    ]
    for label, trace, want in hand:
        esr = R.effective_sequential_rounds(trace, W)
        pen = R.parallel_penalty({"N": sum(t["batch"] for t in trace), "trace": trace}, W)
        good = pen == want
        ok &= good
        print(f"calibration parallel_penalty {label:18s} esr={esr} penalty={pen} "
              f"expected {want} -> {'OK' if good else 'MISMATCH'}")

    # the denominator, calibrated on the case where it matters: five rounds revealing
    # five *cells* but only one *attempt*. Over cells the penalty is 1 (the paper's
    # accounting); over attempts it would be 5, outside the paper's own stated range.
    cells_trace = [{"batch": 1}] * 5
    over_cells = R.parallel_penalty({"cells": 5, "N": 1, "trace": cells_trace}, W)
    over_atts = R.parallel_penalty({"N": 1, "trace": cells_trace}, W)
    good = over_cells == Fraction(1) and over_atts == Fraction(5)
    ok &= good
    print(f"calibration penalty denominator: over cells (paper) -> {over_cells}; over attempts "
          f"-> {over_atts} (outside [1/W,1], which is the tell) -> {'OK' if good else 'MISMATCH'}")

    # the attainment curve, on a two-point case whose area is hand-computable:
    # one probe reaches 5, a second adds nothing -> area 2*5 = 10, ideal 5*2 = 10 -> auc 1.
    cal2 = R.pareto_auc({"N": 2, "trace": [
        {"batch": 1, "probes_after": 1, "best_after": 5},
        {"batch": 1, "probes_after": 2, "best_after": 5}]})
    good = cal2["auc"] == Fraction(1)
    ok &= good
    print(f"calibration pareto_auc: {cal2['auc']} (expected 1: final attainment reached on "
          f"the first probe) -> {'OK' if good else 'MISMATCH'}")

    # the beta schedule's monotonicity, on the two ends before the middle
    lo, hi = R.beta_schedule(0), R.beta_schedule(1)
    good = (lo["fanout_target"] == 1 and hi["fanout_target"] == W
            and hi["prune_floor"] == 0 and hi["stagnation_rounds"] > lo["stagnation_rounds"])
    ok &= good
    print(f"calibration beta_schedule ends: beta=0 -> fanout {lo['fanout_target']} "
          f"stagnation {lo['stagnation_rounds']}; beta=1 -> fanout {hi['fanout_target']} "
          f"prune_floor {hi['prune_floor']} -> {'OK' if good else 'MISMATCH'}")
    print("SELFTEST", "OK" if ok else "FAILED")
    return 0 if ok else 1


def build() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="replay", description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="cmd", required=True)

    q = sub.add_parser("corpus")
    q.add_argument("--root", default=None)
    q.add_argument("--json", action="store_true")
    q.set_defaults(fn=cmd_corpus)

    q = sub.add_parser("tree")
    q.add_argument("--run", required=True)
    q.add_argument("--record", action="store_true")
    q.add_argument("--check", action="store_true")
    q.add_argument("--json", action="store_true")
    q.set_defaults(fn=cmd_tree)

    q = sub.add_parser("rounds")
    q.add_argument("--run", required=True)
    q.set_defaults(fn=cmd_rounds)

    q = sub.add_parser("sweep")
    q.add_argument("--b1", default="1")
    q.add_argument("--b2", default="2")
    q.add_argument("--kbar", default="1,2,4,8,16")
    q.add_argument("--run", default=None,
                   help="also print the paper's implemented objective on this run's tree")
    q.add_argument("--W", type=int, default=4)
    q.add_argument("--lam", default="1")
    _root_open_flag(q)
    q.set_defaults(fn=cmd_sweep)

    for name, fn in (("compare", cmd_compare), ("pair", cmd_pair),
                     ("propose", cmd_propose), ("adopt", cmd_adopt)):
        q = sub.add_parser(name)
        q.add_argument("--run", default=None)
        q.add_argument("--root", default=None)
        q.add_argument("--incumbent", default="serial",
                       help="the reference policy that is always in the candidate set")
        _corpus_flag(q)
        q.add_argument("--b1", default="1")
        q.add_argument("--b2", default="2")
        q.add_argument("--W", type=int, default=4)
        q.add_argument("--lam", default="1",
                       help="lambda in the paper's implemented objective "
                            "pareto.reward = auc - lambda * parallel_penalty")
        _root_open_flag(q)
        q.add_argument("--json", action="store_true")
        if name == "propose":
            q.add_argument("--out", required=True)
            q.add_argument("--name", required=True)
            q.add_argument("--rationale", default="")
        if name == "adopt":
            q.add_argument("--out", required=True)
        q.set_defaults(fn=fn)

    q = sub.add_parser("ratify")
    q.add_argument("--out", required=True)
    q.add_argument("--by", required=True)
    q.add_argument("--note", default="")
    q.set_defaults(fn=cmd_ratify)

    q = sub.add_parser("predicts")
    q.add_argument("--root", default=None)
    q.set_defaults(fn=cmd_predicts)

    q = sub.add_parser("selftest")
    q.set_defaults(fn=cmd_selftest)
    return p


def main(argv=None) -> int:
    args = build().parse_args(argv)
    return args.fn(args)


if __name__ == "__main__":
    raise SystemExit(main())
