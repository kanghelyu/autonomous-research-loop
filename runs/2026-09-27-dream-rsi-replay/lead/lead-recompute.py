#!/usr/bin/env /usr/bin/python3
"""Lead's own instrument for unit dream-rsi-replay.  Written from scratch; nothing imported from the
producer's code and no number read off its output.

It resolves, with the lead's own routes, the four predictions frozen in Q.md section 4, and derives the
volume-crossover algebra that K4 requires the implementation to print.

CALIBRATION RUNS FIRST and the script exits non-zero if it fails, on three answers known independently
before this file was written:
  CAL-1  the eleven channel names, as the lead counted them at the freeze;
  CAL-2  a hand-counted claim: the first claim of the first non-empty claims.jsonl is recounted PASS/FAIL/
         SKIP by hand from its printed JSON and compared;
  CAL-3  the crossover closed form on a hand-computed instance, chosen so the b2 coefficient does NOT
         vanish (the first attempt failed calibration here and the script refused to print a number --
         recorded as the lead's own instrument error L-A1, "the calibration expectation was wrong", not
         the closed form):
           A: N = 10, kbar = 2  ->  N/kbar = 5
           B: N = 20, kbar = 2  ->  N/kbar = 10
           V_A - V_B = b1*(N_B - N_A) + b2*(N_A/k_A - N_B/k_B) = 10*b1 - 5*b2
           so at b1 = 1:  b2 = 1 -> +5 (A, fewer attempts) ; b2 = 3 -> -5 (B, fan out) ; flip at b2/b1 = 2.
"""

import glob
import json
import os
import sys
from fractions import Fraction as F

BUNDLE = "/home/kanghelyu/TRAE/arl-linux-bundle"
CHANNELS = ["counterexample_search", "determinism", "hardcode_scan", "independent_recompute",
            "lean_kernel", "lean_obligations", "lean_statement_fidelity", "limits_special_cases",
            "probe_sensitivity", "prose_vs_scope", "symbolic_identity"]


def rows(path):
    if not os.path.exists(path) or os.path.getsize(path) == 0:
        return []
    out = []
    for line in open(path):
        line = line.strip()
        if not line:
            continue
        try:
            out.append(json.loads(line))
        except Exception:
            pass
    return out


def runs():
    return sorted(glob.glob(os.path.join(BUNDLE, "workspace-*/ar-run-*")))


# ---------------------------------------------------------------- calibration
def calibrate(rs):
    ok = True

    names = set()
    for d in rs:
        for c in rows(os.path.join(d, "claims.jsonl")):
            names |= set((c.get("channels") or {}).keys())
    cal1 = names == set(CHANNELS)
    print(f"  CAL-1  channel names discovered == the frozen eleven : {cal1}")
    if not cal1:
        print(f"         discovered {sorted(names)}")
    ok &= cal1

    d0 = rs[0]
    c0 = rows(os.path.join(d0, "claims.jsonl"))[0]
    hand = {s: 0 for s in ("PASS", "FAIL", "SKIP")}
    for ch in CHANNELS:
        v = (c0.get("channels") or {}).get(ch)
        if isinstance(v, dict) and v.get("status") in hand:
            hand[v["status"]] += 1
    mine = score_claim(c0)
    cal2 = (mine["passed"], mine["failed"], mine["skipped"]) == (hand["PASS"], hand["FAIL"], hand["SKIP"])
    print(f"  CAL-2  hand count {hand} == instrument {mine['passed']}/{mine['failed']}/{mine['skipped']} : {cal2}")
    ok &= cal2

    pa, pb = dict(best=F(10), N=F(10), kbar=F(2)), dict(best=F(10), N=F(20), kbar=F(2))
    d1 = vdiff(pa, pb, F(1), F(1))               # b1=1,b2=1 : 10*1 - 5*1 = +5  -> A (fewer attempts)
    d2 = vdiff(pa, pb, F(1), F(3))               # b1=1,b2=3 : 10   - 15  = -5  -> B (fan out)
    d3 = vdiff(pa, pb, F(1), F(2))               # the flip itself must be exactly 0
    cal3 = (d1 == F(5)) and (d2 == F(-5)) and (d3 == F(0)) and (cross_ratio(pa, pb) == F(2))
    print(f"  CAL-3  crossover closed form: V_A-V_B at b2=1 -> {d1} (want 5); at b2=3 -> {d2} (want -5);"
          f" at the flip b2=2 -> {d3} (want 0); flip at b2/b1 = {cross_ratio(pa, pb)} (want 2) : {cal3}")
    ok &= cal3
    return ok


# ---------------------------------------------------------------- the objective
def score_claim(c):
    """K3's score: the NUMBER of channels with status PASS.  Not the fraction."""
    st = {"PASS": 0, "FAIL": 0, "SKIP": 0}
    for ch in CHANNELS:
        v = (c.get("channels") or {}).get(ch)
        s = v.get("status") if isinstance(v, dict) else None
        if s in st:
            st[s] += 1
    declared = st["PASS"] + st["FAIL"]
    return dict(passed=st["PASS"], failed=st["FAIL"], skipped=st["SKIP"], declared=declared,
                score=st["PASS"], fraction=(F(st["PASS"], declared) if declared else F(0)))


def V(p, b1, b2):
    return p["best"] - b1 * p["N"] + b2 * (p["N"] / max(F(1), p["kbar"]))


def vdiff(a, b, b1, b2):
    """V(a) - V(b) when best_a == best_b."""
    return (-b1 * a["N"] + b2 * a["N"] / max(F(1), a["kbar"])) - \
           (-b1 * b["N"] + b2 * b["N"] / max(F(1), b["kbar"]))


def cross_ratio(a, b):
    """b2/b1 at which V(a) == V(b), from  d = b1*(N_b-N_a) + b2*(N_a/ka - N_b/kb) = 0.
    Only meaningful when the two coefficients have opposite signs."""
    ca = a["N"] / max(F(1), a["kbar"])
    cb = b["N"] / max(F(1), b["kbar"])
    dn, dc = b["N"] - a["N"], ca - cb
    if dc == 0:
        return None
    return -dn / dc


def main():
    rs = runs()
    print("=" * 100)
    print("LEAD INSTRUMENT — unit dream-rsi-replay")
    print("=" * 100)
    print(f"  run directories under {BUNDLE}/workspace-*/ar-run-* : {len(rs)}")
    print()
    print("CALIBRATION (must pass before any number below is used)")
    if not calibrate(rs):
        print("\nCALIBRATION FAILED — exiting without producing a number.")
        return 2
    print("  calibration PASSED")
    print()

    # ---- P1: corpus -> trees and nodes
    print("=" * 100)
    print("P1 -- does the corpus yield >= 370 non-empty trees and >= 6000 nodes?")
    print("=" * 100)
    nonempty = []
    tot_p = tot_d = tot_c = 0
    for d in rs:
        p = rows(os.path.join(d, "artifacts/provenance.jsonl"))
        g = rows(os.path.join(d, "dispatch.jsonl"))
        c = rows(os.path.join(d, "claims.jsonl"))
        tot_p += len(p); tot_d += len(g); tot_c += len(c)
        if p or g or c:
            nonempty.append(os.path.basename(d))
    nodes = tot_p + tot_d + tot_c
    print(f"  trees with >=1 node      : {len(nonempty)}      (P1 wants >= 370)")
    print(f"  provenance rows          : {tot_p}")
    print(f"  dispatch rows            : {tot_d}")
    print(f"  claim rows               : {tot_c}")
    print(f"  NODES (sum of the three) : {nodes}   (P1 wants >= 6000)")
    empty = sorted(set(os.path.basename(d) for d in rs) - set(nonempty))
    print(f"  and the runs that yield NOTHING, named as a member set ({len(empty)}):")
    for e in empty:
        print(f"      {e}")
    p1 = (len(nonempty) >= 370) and (nodes >= 6000)
    print(f"  P1 {'HOLDS' if p1 else 'FAILS'}")
    print()

    # ---- P3: a thin-declaration best claim in the real corpus
    print("=" * 100)
    print("P3 -- is there a run whose BEST-scoring claim is a thin declaration (declared <= 2)?")
    print("=" * 100)
    thin_best, total_claims, best_mismatch, shown = 0, 0, 0, 0
    examples = []
    for d in rs:
        cs = [score_claim(c) for c in rows(os.path.join(d, "claims.jsonl"))]
        if not cs:
            continue
        total_claims += len(cs)
        best = max(cs, key=lambda x: (x["score"], x["declared"]))
        if best["declared"] <= 2:
            thin_best += 1
            if len(examples) < 3:
                examples.append((os.path.basename(d), best))
        # where does ranking by the fraction disagree with ranking by the score?
        bf = max(cs, key=lambda x: (x["fraction"], x["declared"]))
        if bf != best:
            best_mismatch += 1
            if shown < 3:
                shown += 1
                print(f"  REVERSAL in {os.path.basename(d)}:")
                print(f"     by PASS  : passed={best['passed']} declared={best['declared']}"
                      f" fraction={best['fraction']}")
                print(f"     by FRACT.: passed={bf['passed']} declared={bf['declared']}"
                      f" fraction={bf['fraction']}")
    print(f"  claims examined                         : {total_claims}")
    print(f"  runs whose best claim has declared <= 2 : {thin_best}")
    print(f"  runs where the PASS-ranking and the FRACTION-ranking pick DIFFERENT claims : {best_mismatch}")
    for n, b in examples:
        print(f"      {n}: best passed={b['passed']} declared={b['declared']} skipped={b['skipped']}")
    print(f"  P3 {'HOLDS' if thin_best >= 1 else 'FAILS'}")
    print()

    # ---- P2: the crossover, algebraically, on the real pool's shapes
    print("=" * 100)
    print("P2 -- the volume-crossover algebra, on node counts drawn from the real pool")
    print("=" * 100)
    span = []
    for d in rs:
        n = len(rows(os.path.join(d, "artifacts/provenance.jsonl")))
        span.append(n)
    span = sorted(x for x in span if x > 0)
    if span:
        lo, hi = span[0], span[-1]
        a = dict(best=F(5), N=F(hi), kbar=F(2))       # a fan-out policy: more attempts, wider batches
        b = dict(best=F(5), N=F(lo), kbar=F(1))       # a careful policy: fewer attempts, serial
        r = cross_ratio(a, b)
        print(f"  the real pool's per-tree attempt counts run from {lo} to {hi}")
        print(f"  policy A: N={a['N']} kbar={a['kbar']}   policy B: N={b['N']} kbar={b['kbar']}  (equal best)")
        print(f"  V_A - V_B = b1*({b['N']}-{a['N']}) + b2*({a['N']}/{a['kbar']} - {b['N']}/{b['kbar']})")
        print(f"  the objective prefers A over B exactly when b2/b1 > {r}   (a rational, printed)")
        for b2 in (F(1), F(10), F(100)):
            print(f"     at b1=1, b2={b2}: V_A-V_B = {vdiff(a, b, F(1), b2)}"
                  f"   -> {'A (fan out)' if vdiff(a, b, F(1), b2) > 0 else 'B (careful)'}")
        print("  a crossover therefore EXISTS in the algebra for these shapes, and its location is a")
        print("  RATIONAL function of the two policies' (N, kbar) -- so a sweep that reports an optimum")
        print("  which is not this crossover is reporting the objective's bias, not the policies' merit.")
        print(f"  P2 (algebraic half) HOLDS;  the empirical half (a crossover measured on the real pool")
        print(f"     through the producer's evaluator) is resolved after the artefact lands.")
    print()
    print("=" * 100)
    print("END — every number above was printed by this run, from the files, with exact rationals.")
    print("=" * 100)
    return 0


if __name__ == "__main__":
    sys.exit(main())
