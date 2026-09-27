# Run 2026-12-24-masa-vline-audit-r3

| | |
|---|---|
| opened | 2026-09-24T17:49:39+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-vline-audit-r3` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T17:53:22+08:00 |

## The question, verbatim

> Independent recomputation (V line, third instalment; NO script of any earlier run may be imported, copied, executed or read). From the definitions alone, in exact rational arithmetic: (a) recompute the modulus `rho(d) = c* - (c_2/2)(d - 2|E|/N)` of row (BQ) at three declared data points, and the criterion `c* >= (c_2/2)(d_max - 2|E|/N)` at two of them; (b) recompute `P(1,3) = 21` and `c*(1,3) = -175/128` (rows (BR)/(BZ)) and hence settle the sign of `P` at `(1,3)`; (c) recompute `P(beta/alpha = (25 + sqrt(1201))/24) = 0` symbolically, including that `1201` is not a perfect square; (d) recompute row (CG)'s inversion datum `c_2 = 2`, degrees `(3,4)`, fields `(9/10,4/5)` and `(1,12/5)` with `gamma = (3/2,5)` and `rho = (-3/2,1)`. Report each number against the row it audits, with the exact arithmetic shown, and state any disagreement as the deliverable.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the four recorded numbers of rows (BQ),(BR),(BZ),(CG) were recomputed from the definitions in exact rational arithmetic without reading any earlier run script: items (a),(b),(c) and the gamma of (d) reproduce exactly, and the recorded rho of (d) reproduces only with a vanishing offset, which is reported as the deliverable and filed as an ISSUE rather than resolved by choice; battery verified=2 failed=0
- the criterion discharged by: V1, V2 (exact rational and exact ring arithmetic plus one symbolic identity; no kernel claim)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 V1,V2 frozen; G3 artifacts/out/VR3A.json,VR3I.json; G4 battery verified=2 failed=0; G5 review/REVIEW.md; G6 V1,V2; G7 ar anchor --met

## What the run established

V-line third instalment: P(1,3)=21 and c*(1,3)=-175/128 with P positive there; the row (BQ) modulus evaluated at three declared data with the criterion agreeing on both sides of its boundary (star rho=(1,3,3,3) rhs 3/2, path rho=(3/2,1/2,1/2,3/2) rhs 1/2, two-site (3,4) rho=(-431/128,-559/128) rhs 3); the form 12t^2-25t-12 evaluated at the recorded slope (25+sqrt1201)/24 as exactly (0,0) in Q(sqrt 1201) with 1201 prime and not a square; gamma=25ab/12 reproducing (3/2,5) at the row (CG) field pairs; and the recorded rho=(-3/2,1) reproducing only with a vanishing offset (literal 2|E|/N=1 gives (-1/2,2))
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
