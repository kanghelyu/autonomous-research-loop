import json, math, os

NMAX = 7
if os.environ.get("AR_PROBE") == "1":
    NMAX = 6

rows = []
for n in range(1, NMAX + 1):
    s_sq = sum(math.comb(n, k) ** 2 for k in range(n + 1))
    s = sum(math.comb(n, k) for k in range(n + 1))
    rows.append([n, s_sq, math.comb(2 * n, n), s, 2 ** n])

out = {"columns": ["n", "sum_sq_binom", "central_binom", "sum_binom", "pow2"], "rows": rows}
with open(os.environ["AR_OUT"], "w") as fh:
    json.dump(out, fh)
print("rows", len(rows))
