# Run 2026-12-04-masa-drop-unconditional

| | |
|---|---|
| opened | 2026-09-24T16:48:59+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-drop-half-unconditional` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T16:56:41+08:00 |

## The question, verbatim

> Rows (BI)-(BR) certify the drop half on the declared ladder: the corrected per-site domination with an explicit modulus, for arbitrary `N` and edge set `E` at the certified datum, for the general traceless two-site coupling at `n = 2`, and for the `n = 3` path. Is the drop half of `thm:generic` therefore unconditional on the declared classes — i.e. is `F(y) ≤ F(x) − c Σ_i (1 − (x_i·y_i)²)` a theorem for every `V` of the declared classes with an explicit `c > 0`, so that the hypothesis `(RH)` reduces to its corrected thinness half alone — and if not, exactly which declared class is missing an ingredient, and which row supplies (or fails to supply) that conjunct?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: five kernel claims U1,U2,U3,U4,U5 all verified at kernel scope by the battery (verified=5 failed=0), each with its own exact-rational decision and its own tooth; the verdict answers both branches of the frozen question (no on the per-site route; the missing ingredient is named and the failing row is cited)
- the criterion discharged by: U1, U2, U3, U4, U5 (kernel scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 U1,U2,U3,U4,U5 frozen; G3 artifacts/out/DROPU.json; G4 ar verify 5/5; G5 review/REVIEW.md; G6 U1,U2,U3,U4,U5; G7 ar anchor --met

## What the run established

the drop half is certified class by class but is NOT unconditional on the per-site route: the only step that reads a uniform constant needs c <= min_i lam (U1) and the certified modulus is -(25/384)*21 < 0 at (1,3) (U5, with U4 the bridge), the two-site assembly exists (U2) while the general term-level order is the square root and is not linearly dominated (U3); the missing ingredient is a class-level assembly for general K-local V and the row that fails to supply it is (BP) L3; no drop failure is claimed anywhere
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
