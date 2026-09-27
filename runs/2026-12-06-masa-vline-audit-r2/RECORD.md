# Run 2026-12-06-masa-vline-audit-r2

| | |
|---|---|
| opened | 2026-09-24T15:49:09+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-vline-audit-r2` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T17:23:28+08:00 |

## The question, verbatim

> Independent recomputation from the definition, importing none of the earlier runs' scripts: (i) the conditional gap `γ_i = 25αβ/12` and the per-site constant `1/2` of row (BJ) at the certified tilt; (ii) the two-site modulus `ρ_i = γ_i − 2√2 σ_max(G)²` of row (BK) at the witness `G = diag(1,0,1)`, `x = (3/5,0,4/5)`, `y = (−3/5,0,4/5)`, where the residual takes the value `1152/625`; (iii) `P(1,3) = 21` and `c*(1,3) = −525/384` of row (BR). For each of the three, either reproduce the number exactly or exhibit the smallest object that shows the disagreement, and report the box and the exact counts of whatever sweep you run.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: six kernel claims all verified at kernel scope by the battery (verified=6 failed=0), each of the three audited items reproduced exactly, with the datum for item (i) derived rather than cited and the gap's attainment set characterised as an iff; 5/5 exact-arithmetic decisions ok
- the criterion discharged by: V1, V2, V3, V4, V5, V6 (kernel scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 V1..V6 frozen; G3 artifacts/out/VLINR2.json; G4 ar verify 6/6 (after reordering the file so the weak-tactic probe targets the attainment-set statement); G5 review/REVIEW.md; G6 V1..V6; G7 ar anchor --met

## What the run established

independent recomputation from the definitions reproduces all three items of the audit exactly: (i) at the DERIVED datum (alpha=3, beta=4, W=W*=14, site form [[16,12],[12,23]], eigenvalues 32 and 7, rational maximiser (3/5,0,4/5)) the gap is 25 = 25 alpha beta/12 with attainment set exactly the in-plane circle, and kappa = 1/2; (ii) at the (BK) witness sigma=1, the displacements are 576/625, the factorised residual is 1152/625, gamma = sigma^2 and 1 - 2 sqrt2 < 0; (iii) P(1,3) = 21 and c*(1,3) = -525/384 = -175/128. No disagreement found
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
