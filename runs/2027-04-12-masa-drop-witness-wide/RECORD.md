# Run 2027-04-12-masa-drop-witness-wide

| | |
|---|---|
| opened | 2026-09-25T05:57:02+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-drop-failure-witness-wide-search` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T06:03:20+08:00 |

## The question, verbatim

> The campaign has never found a drop-failure witness, and row (CQ) proves the reason cannot be a strictly increasing displacement: the vertex weights sum to one, so a strict increase is impossible and every degenerate witness in the campaign is the non-strict kind (rows (BK), (BL), (BQ)). Question: run the widest exact search the window can afford for a drop-failure witness -- a datum at which the maximal modulus c* = inf over y != x of [F(x) - F(y)] / [sum_i (1 - (x_i . y_i)^2)] is ZERO at every maximiser -- over a declared box that crosses the off-locus coupling matrices with a declared field box. The box must be stated with its cardinalities and the tie rule; the search must be exact (rational or algebraic arithmetic, no floating-point verdicts) and must include, as controls, the campaign's known positive data (the rank-one locus and at least one certified family from the note) which must come out positive. If a witness exists, give its exact coordinates, its maximiser set, and the separating sequence or the exact reason the ratio is zero. If none exists in the box, the deliverable is the box, its exact counts, and the strongest true statement the box supports -- never the sentence "no counterexample exists". Deliverable: the declared box and cardinalities, the exact per-datum verdicts, the controls' reproduction, and either the first exact drop-failure witness of the campaign or the boxed negative with its counts.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 4 claims verified at symbolic scope: the declared box classified exactly and the two-parameter failure boundary delivered
- the criterion discharged by: T1,T2,T3,T4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 T1-T4 frozen; G3 artifacts/out/DROP_WIDE.json; G4 ar verify verified=4 failed=0; G5 review/REVIEW.md; G6 T1-T4; G7 ar anchor --met

## What the run established

Box J(beta)=M0+beta e3e3^T x field lambda e_z: max F = max(1,beta^2+2 lambda^2); the drop fails exactly on the ellipse beta^2+2 lambda^2<=1 (75 of 189 grid data, same rational witness pair F=1, displacement 32/25, ratio 0); controls positive
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
