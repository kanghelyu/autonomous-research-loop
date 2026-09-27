# Run 2027-01-07-masa-adversary-strict

| | |
|---|---|
| opened | 2026-09-24T17:30:17+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-adversary-strict-increase` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T17:36:21+08:00 |

## The question, verbatim

> Declare the box first, then search for the SHARPEST possible refutation: a datum together with a maximiser `x` and a point `y` with `F(y) > F(x)` -- a STRICT increase, not `F(y) = F(x)`. Row (BU)'s 59022 witnesses all have `F(y) = F(x)` with largest admissible modulus exactly 0, and the campaign has no strict-increase witness anywhere, so this is the one object that would refute the drop half in its strongest form. Box: `n = 3` path, axis fields of magnitude `{1,2,3}`, rank-one Pauli couplings `c e_alpha e_beta^T` with `c in {0,1,2}`, exactly certified maximisers, exact rational arithmetic; plus, if that box returns nothing, the `n = 4` box with the same structure. Report the box, the exact number of maximisers inspected, and every strict-increase witness with its exact margin. A negative result is a result: state the box and the counts.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the strict-increase object was excluded on both declared boxes by the weight-sum convexity identity, and the exhaustive vertex scan with exact midpoint evaluations found 0 witnesses while firing at 263169 data against a wrong maximiser; 2/2 claims verified
- the criterion discharged by: U1, U2 (symbolic identity and finite exact integer/rational scope; no kernel claim)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 U1,U2 frozen; G3 artifacts/out/STRICTI.json,STRICT.json; G4 ar verify 2/2; G5 review/REVIEW.md; G6 U1,U2; G7 ar anchor --met

## What the run established

The strict-increase object (F(y) > F(x) at a certified maximiser) cannot exist on the declared axis-aligned boxes because the vertex weights sum to 1 identically and the functional is multi-affine, so F(y) is a convex combination of the vertex values; the exact scan over W3 (263169 data, 27 vertices each) and W4 (1296000 data, 256 each) gives 0 strict increases over 338881563 vertex evaluations and 2906 midpoints, and the same scan fires at 263169 data against the second-best vertex as a wrong maximiser
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
