#!/usr/bin/env /usr/bin/python3
"""Lead's SECOND instrument for unit dream-rsi-replay.  It checks, with the lead's own routes, the four
quantitative claims the independent attacker filed against the criterion and against the landed code.

CLAIMS UNDER TEST
  C1  K4's stated volume coefficient `b2 - b1/kbar` is algebraically WRONG; the coefficient of N in
      V = best - b1*N + b2*N/max(1,kbar) is `b2/max(1,kbar) - b1`, so a sweep driven by K4's text prefers
      the wrong policy at some grid points.  The attacker counts 9 of 24.
  C2  the member set of runs carrying a claim with declared == 0 is 5, not the 3 the lead's first
      instrument reported (the lead filtered on "best-scoring claim", a lossy digest).
  C3  in those runs `best` can be empty: if EVERY claim of a run is unscored then `max over {}` is
      undefined, and Q2's repair traded a defined-but-wrong value for an undefined one.
  C4  two runs repeat claim ids, so a node-id list keyed by `c:{id}` drops rows while the count agrees.

CALIBRATION runs first; the script exits non-zero without printing a result if it fails.
"""

import glob
import json
import os
import sys
from fractions import Fraction as F

BUNDLE = "/home/kanghelyu/TRAE/arl-linux-bundle"
CH = ["counterexample_search", "determinism", "hardcode_scan", "independent_recompute", "lean_kernel",
      "lean_obligations", "lean_statement_fidelity", "limits_special_cases", "probe_sensitivity",
      "prose_vs_scope", "symbolic_identity"]


def rows(p):
    if not os.path.exists(p) or os.path.getsize(p) == 0:
        return []
    out = []
    for line in open(p):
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


def declared(c):
    n = 0
    for ch in CH:
        v = (c.get("channels") or {}).get(ch)
        if isinstance(v, dict) and v.get("status") in ("PASS", "FAIL"):
            n += 1
    return n


# ---------------------------------------------------------------- the two coefficient readings
def coeff_of_N_true(b1, b2, kbar):
    """dV/dN = -b1 + b2/max(1,kbar)."""
    return -b1 + b2 / max(F(1), kbar)


def coeff_of_N_k4(b1, b2, kbar):
    """The reading K4's text states: b2 - b1/kbar."""
    return b2 - b1 / max(F(1), kbar)


def prefers_A(a, b, b1, b2):
    """True: does V(A) > V(B)?  Uses the objective as stated, not a coefficient proxy."""
    return (a["best"] - b1 * a["N"] + b2 * a["N"] / max(F(1), a["kbar"])) > \
           (b["best"] - b1 * b["N"] + b2 * b["N"] / max(F(1), b["kbar"]))


def prefers_A_by_k4(a, b, b1, b2):
    """Does the reading K4's text states prefer A?  A is preferred iff its N-coefficient is larger."""
    return coeff_of_N_k4(b1, b2, a["kbar"]) > coeff_of_N_k4(b1, b2, b["kbar"])


def calibrate():
    ok = True
    # CAL-A: the two readings agree exactly when kbar == 1, and disagree for kbar != 1 whenever b1 != 0.
    same1 = coeff_of_N_true(F(3), F(5), F(1)) == coeff_of_N_k4(F(3), F(5), F(1))
    diff2 = coeff_of_N_true(F(3), F(5), F(2)) != coeff_of_N_k4(F(3), F(5), F(2))
    print(f"  CAL-A  the two readings coincide at kbar=1 : {same1}; differ at kbar=2 : {diff2}")
    ok &= same1 and diff2

    # CAL-B: hand-computed instance.  b1=10, b2=100, kbar=2 -> true coeff = -10 + 50 = 40;
    #        K4's reading = 100 - 5 = 95.  Both positive, but on a pair with kbar=4 the true coeff is
    #        -10 + 25 = 15 while K4's reading is 100 - 2.5 = 97.5.
    t2, k2 = coeff_of_N_true(F(10), F(100), F(2)), coeff_of_N_k4(F(10), F(100), F(2))
    t4, k4 = coeff_of_N_true(F(10), F(100), F(4)), coeff_of_N_k4(F(10), F(100), F(4))
    calb = (t2 == F(40)) and (k2 == F(95)) and (t4 == F(15)) and (k4 == F(195, 2))
    print(f"  CAL-B  hand check: true(2)={t2} want 40; K4(2)={k2} want 95; true(4)={t4} want 15;"
          f" K4(4)={k4} want 195/2 : {calb}")
    ok &= calb

    # CAL-C: the crossover the lead published for the real shapes, recomputed by the objective itself.
    a = dict(best=F(5), N=F(31), kbar=F(2))
    b = dict(best=F(5), N=F(1), kbar=F(1))
    lo = prefers_A(a, b, F(29), F(60))      # exactly at b2/b1 = 60/29 -> neither, tie
    below = prefers_A(a, b, F(29), F(59))   # just below -> B
    above = prefers_A(a, b, F(29), F(61))   # just above -> A
    calc = (not lo) and (not below) and above
    print(f"  CAL-C  the published crossover 60/29 reproduced by the objective: tie at 60/29={not lo},"
          f" below->B={not below}, above->A={above} : {calc}")
    ok &= calc
    return ok


def main():
    print("=" * 100)
    print("LEAD INSTRUMENT 2 — unit dream-rsi-replay — the attacker's four quantitative claims")
    print("=" * 100)
    if not calibrate():
        print("\nCALIBRATION FAILED — exiting without producing a result.")
        return 2
    print("  calibration PASSED")
    print()

    print("=" * 100)
    print("C1 — is K4's stated coefficient wrong, and how many grid points does it flip?")
    print("=" * 100)
    print("  V = best - b1*N + b2*N/max(1,kbar)   =>  the coefficient of N is  b2/max(1,kbar) - b1")
    print("  K4's text states                        b2 - b1/kbar")
    print("  the two agree only at kbar = 1, because  b2 - b1/kbar = b2/kbar - b1  iff kbar = 1")
    a = dict(best=F(5), N=F(31), kbar=F(2))
    b = dict(best=F(5), N=F(1), kbar=F(1))
    flip = 0
    tot = 0
    bad = []
    for b1 in (F(1), F(2), F(3), F(4)):
        for b2 in (F(1), F(2), F(4), F(8), F(16), F(32)):
            for kbar in (F(1), F(2)):
                a2 = dict(a, kbar=kbar)
                tot += 1
                if prefers_A(a2, b, b1, b2) != prefers_A_by_k4(a2, b, b1, b2):
                    flip += 1
                    bad.append((str(b1), str(b2), str(kbar), prefers_A(a2, b, b1, b2)))
    print(f"  grid: b1 in {{1,2,3,4}} x b2 in {{1,2,4,8,16,32}} x kbar in {{1,2}} = {tot} points")
    print(f"  points where the two readings PREFER DIFFERENT POLICIES : {flip}    (attacker says 9 of 24)")
    for r in bad[:6]:
        print(f"      b1={r[0]} b2={r[1]} kbar={r[2]}  true prefers A(fan-out)={r[3]}")
    print(f"  => K4's text is {'WRONG' if flip else 'right'}, and the lead's own calibration and P2 used the")
    print(f"     TRUE algebra, which is why they passed while the prose said otherwise.")
    print()

    print("=" * 100)
    print("C2 — the member set of runs carrying a declared==0 claim")
    print("=" * 100)
    any_zero, best_zero, all_zero = [], [], []
    for d in runs():
        cs = rows(os.path.join(d, "claims.jsonl"))
        if not cs:
            continue
        ds = [declared(c) for c in cs]
        name = os.path.basename(d)
        if any(x == 0 for x in ds):
            any_zero.append(name)
        best = max(zip(ds, range(len(ds))), key=lambda t: t[0])
        if best[0] == 0:
            best_zero.append(name)
        if all(x == 0 for x in ds):
            all_zero.append(name)
    print(f"  runs with AT LEAST ONE declared==0 claim : {len(any_zero)}")
    for n in any_zero:
        print(f"      {n}")
    print(f"  runs whose BEST claim has declared==0    : {len(best_zero)}   <- what the lead's first instrument")
    print(f"                                                  reported, because it filtered on `best`")
    for n in best_zero:
        print(f"      {n}")
    print(f"  runs where EVERY claim is unscored       : {len(all_zero)}   <- C3: `best` is max over {{}} here")
    for n in all_zero:
        print(f"      {n}")
    print()

    print("=" * 100)
    print("C4 — do claim ids repeat inside a run (so a `c:{id}` node key drops rows)?")
    print("=" * 100)
    for d in runs():
        cs = rows(os.path.join(d, "claims.jsonl"))
        if not cs:
            continue
        ids = [c.get("id") for c in cs]
        if len(ids) != len(set(ids)):
            print(f"  {os.path.basename(d)}: {len(ids)} claim rows, {len(set(ids))} distinct ids"
                  f"   dropped by a set/dict key: {len(ids) - len(set(ids))}")
    print()

    print("=" * 100)
    print("END — every number above printed by this run, from the files, with exact rationals.")
    print("=" * 100)
    return 0


if __name__ == "__main__":
    sys.exit(main())
