import json, math, os

LIM = 200
if os.environ.get("AR_PROBE") == "1":
    LIM = 150

found = None
for n in range(0, LIM + 1):
    s = sum(math.comb(n, k) ** 2 for k in range(n + 1))
    if s != math.comb(2 * n, n):
        found = {"n": n, "lhs": s, "rhs": math.comb(2 * n, n)}
        break

out = {"counterexample": found, "scope": "n = 0..%d, exact integer arithmetic" % LIM}
with open(os.environ["AR_OUT"], "w") as fh:
    json.dump(out, fh)
print("counterexample:", found)
