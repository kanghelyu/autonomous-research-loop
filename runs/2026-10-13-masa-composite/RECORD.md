# Run 2026-10-13-masa-composite

| | |
|---|---|
| opened | 2026-09-23T08:59:10+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-composite` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-23T08:59:30+08:00 |

## The question, verbatim

> For a general two-local interaction in the square-of-sums form, does the per-site drop of the field part assemble into a global drop with an explicit modulus, and what does dropping the transversality of run 17 cost -- is the cost exactly a constant in the charge, so that the linear modulus survives precisely when the coupling vanishes at the field tuple?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: (not yet fixed)
- the criterion discharged by: C1,C2,C3,C4
- gates and the evidence cited for each: G0,G1,G2,G3,G4,G5,G6

## What the run established

The composite for a general square-of-sums two-local coupling: C1 site_charge (the per-site charge with an explicit constant), C2 site_charge_transverse (transversality removes the constant -- run 17's family isolated as the case where it vanishes), C3 composite_drop (charge plus field dominance with margin gives the global drop c*T - A), C4 square_sum_charge (the explicit constants 4 K^4 #kappa and 12 K^4 #kappa). Four claims, 4/4 at kernel grade in the first round, 0 errors and 0 warnings. The run's content is a dichotomy: the linear-in-displacement modulus at the field tuple survives the general coupling exactly when the coupling vanishes there, and otherwise one pays a constant that is now a formula.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
