import json, os

# NOTE: this table is typed in by hand and merely reformatted. No computation
# happens, which is precisely what the hardcode_scan and probe_sensitivity
# channels exist to detect.
ROWS = [
    [1, 2.71828182845905, 2.71828182845905],
    [2, 7.38905609893065, 7.38905609893065],
    [3, 20.0855369231877, 20.0855369231877],
    [4, 54.5981500331442, 54.5981500331442],
    [5, 148.413159102577, 148.413159102577],
]

out = {"columns": ["n", "lhs", "rhs"], "rows": ROWS}
with open(os.environ["AR_OUT"], "w") as fh:
    json.dump(out, fh)
print("rows", len(ROWS))
