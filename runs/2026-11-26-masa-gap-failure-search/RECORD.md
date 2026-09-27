# Run 2026-11-26-masa-gap-failure-search

| | |
|---|---|
| opened | 2026-09-24T14:06:20+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-gap-failure-search` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T14:10:25+08:00 |

## The question, verbatim

> Declare the box first: `n = 3` sites, general traceless coupling matrices with entries in `{0,1,2}`, axis-aligned local fields with components in `{0,1,2,3}`, and the reduced functional `F` evaluated in exact rational arithmetic. Inside this declared box, does there exist a datum whose maximiser is unique and yet satisfies `min_i ρ_i ≤ 0` (which would falsify the central hypothesis H* that every maximiser of a general `V` has `min_i ρ_i > 0`)? Report the exact number of box points, the exact number with a unique maximiser, the exact number with `min_i ρ_i ≤ 0`, and every witness with its exact rational margin.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 2 assertion(s) passed every verification channel: an exhaustive certified enumeration of the declared sub-box in exact integer arithmetic, with the structural channels passing and 50 rows independently recomputed at zero relative error
- the criterion discharged by: F1, F2 (finite scope); the modulus and the exact obstruction to the strict form of H* are cited from 2026-11-23-masa-twosite-general-coupling-b
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 F1,F2 frozen; G3 artifacts/out/BOX69.json; G4 ar verify 2/2; G5 review/REVIEW.md; G6 F1,F2; G7 ar anchor --met

## What the run established

Inside the declared sub-box (n=3 on a path; 531441 data: fields h_i = m_i e_sigma_i with m_i in {1,2,3}, couplings diag(c1,c2,c3) with c_k in {0,1,2}) the run certifies 20736 unique maximisers by exact attainment of a term-by-term upper bound: 18273 with a non-positive minimum margin under rho_i = gamma_i - 2 sqrt2 sum s_e^2 and 2463 with a positive one, every sign an integer comparison; the naive modulus gamma_i is violated 580 times on the pool, so the coupling correction is load-bearing; no drop failure was found at any inspected witness, and by the companion run none can exist at the pure-coupling end, so the result is about the modulus construction and not a counterexample to the campaign goal.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
