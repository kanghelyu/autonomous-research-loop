# Run 2027-03-12-masa-offlocus-witness

| | |
|---|---|
| opened | 2026-09-25T00:13:35+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-offlocus-drop-witness-modulus` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T00:49:17+08:00 |

## The question, verbatim

> Row (FG) (run ar-run-masa-oprh-drop-conjunct-named) located the campaign's single remaining input: for a two-site term with coupling matrix M the reduced functional Phi_M = n_a^T M n_b factorises as a product of per-site factors if and only if rank M <= 1, if and only if every 2x2 minor vanishes; and the exact datum just outside that locus is M0 = [[0,1,0],[1,0,0],[0,0,0]] (rank 2, the failing minor M0_11*M0_22 - M0_12*M0_21 = -1). At M0 the factorising route's substitute ||M0||_F^2/2 = 1 bounds the reduced functional only by 18/25, a failure by the exact factor 32/25 -- but that is a failure of the route's premise, not of the drop, and the drop at M0 has never been decided. Decide it. For F = Phi_M0 / 2^n on a declared box (state the number of sites n, the field terms with their axes and magnitudes, and the coupling coefficient; begin with the pure two-site coupling and then add the campaign's certified field pattern if it changes the maximiser), compute the exact maximal modulus c* = inf over y != x of [F(x) - F(y)] / [sum_i (1 - (x_i . y_i)^2)] at the maximiser x, decide whether c* > 0, and give either the exact value (rational, or algebraic with its minimal polynomial) or an exact witness pair (x,y) proving c* = 0. Report which maximiser attains the infimum when the maximiser set has more than one point, and name the displaced site(s) in the minimising y. Deliverable: the exact c* with its witness, the box it holds on, and the maximiser set.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the drop at the off-locus datum M0 is DECIDED: c* = 0 for the pure two-site coupling with an exact two-maximiser witness, and c* = sigma - S (S in exact two-branch closed form) on the certified-field box; 3/3 claims verified, 0 failed
- the criterion discharged by: W1, W2, W3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 W1,W2,W3 frozen; G3 artifacts/out/WITNESS.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 W1,W2,W3; G7 ar anchor --met

## What the run established

at M0 the pure two-site drop FAILS (c*=0, exact witness); with the certified field shape it holds with the exact modulus sigma-S, S = 2 beta^2/sigma (alpha<=beta) or sigma/(2 alpha^2) (alpha>=beta)
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
