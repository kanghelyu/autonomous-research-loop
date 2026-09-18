import json, math, os

NMAX = 7
if os.environ.get("AR_PROBE") == "1":
    NMAX = 6

rows = []
for n in range(0, NMAX + 1):
    s = sum(math.comb(n, k) ** 2 for k in range(n + 1))
    rows.append([n, s, math.comb(2 * n, n) + 1])

out = {"columns": ["n", "sum_sq_binom", "claimed"], "rows": rows}
with open(os.environ["AR_OUT"], "w") as fh:
    json.dump(out, fh)
print("rows", len(rows))
