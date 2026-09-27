# Run 2027-03-20-masa-offlocus-adversary

| | |
|---|---|
| opened | 2026-09-25T03:36:22+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-offlocus-adversary-witness` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T05:56:27+08:00 |

## The question, verbatim

> Attack the campaign's remaining input rather than confirming it. Row (FG) (run ar-run-masa-oprh-drop-conjunct-named) fixed the drop half's boundary as the rank-one locus of the two-site coupling matrix, and off that locus the campaign has decided exactly one datum, M0 = [[0,1,0],[1,0,0],[0,0,0]], and only about a substitute constant -- never about the drop itself. Question: does there exist, in a declared off-locus box, a datum at which the drop conjunct of equation (eq:drop) FAILS -- that is, at which the maximal modulus c* = inf over y != x of [F(x) - F(y)] / [sum_i (1 - (x_i . y_i)^2)] is zero at every maximiser, so that no c > 0 works? Build the box to maximise the chance of a witness: the campaign's own degenerate witnesses (rows (BK), (BL), (BQ), (CQ)) are all non-strict, and row (CQ) proves strictly increasing F is impossible, so a witness must be a plateau or a displaced maximiser, not a strict increase. Verify each candidate with exact arithmetic and, if a witness exists, give its coordinates, its maximiser set, the exact reason c* = 0, and the exact value of the ratio on a separating sequence. If the box yields none, the deliverable is the declared box, its exact counts, and the strongest TRUE statement the box supports -- never "no counterexample exists". Deliverable: either the campaign's first exact drop-failure witness, or the box with exact counts and the honest negative.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 4 claims verified at symbolic scope: the frozen question's witness and its declared box both delivered
- the criterion discharged by: W1,W2,W3,W4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 W1-W4 frozen; G3 artifacts/out/ADV_WITNESS.json; G4 ar verify verified=4 failed=0; G5 review/REVIEW.md; G6 W1-W4; G7 ar anchor --met

## What the run established

The drop failure at M0 confirmed by a third exact route; the declared box shows it is thick along e3e3^T (all 9 declared t in [-1,1] fail) and dead in the traceless direction (F=25/16,25/9,289/64>1), census 14=9+5
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
