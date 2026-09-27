# Run 2027-03-16-masa-offlocus-minor

| | |
|---|---|
| opened | 2026-09-25T01:09:07+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-offlocus-drop-minor-monotone` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T01:17:21+08:00 |

## The question, verbatim

> Row (FG) (run ar-run-masa-oprh-drop-conjunct-named) made the campaign's remaining input a condition on the coupling matrix: the per-term charge exists if and only if every 2x2 minor M_ij*M_kl - M_il*M_kj vanishes, a system of homogeneous quadratics, so the boundary of the factorising class is a determinantal variety of codimension two and not a hyperplane. Question: is there a QUANTITATIVE version -- does the maximal drop modulus degrade monotonically with the size of the largest non-vanishing minor? On a declared box of coupling matrices with declared field data, compute for each datum the exact maximal modulus c* and the exact quantity m(M) = max over (i,j,k,l) of |M_ij*M_kl - M_il*M_kj|, and decide whether c* is monotone non-increasing in m(M), strictly so, or neither. A refuting datum -- two matrices with m(M1) < m(M2) but c*(M1) < c*(M2) -- is the deliverable if it exists, with both exact moduli; if no such datum exists in the box, give the exact count of pairs violating monotonicity, which is zero or not. State the box, the tie rule and the counts. Deliverable: the monotonicity verdict with exact moduli and either the refuting pair or the exact zero count.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the exact box census refutes monotonicity of the maximal drop modulus in the largest 2x2 minor with an exact pair (m grows 0->1 while c* grows 1/2 -> sqrt(3)) and gives the exact count 4652784 of violating pairs; ar verify: verified=3 failed=0 open=0
- the criterion discharged by: C1, C2, C3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1,C2,C3 frozen; G3 artifacts/out/MINOR_C2.json; G4 ar verify: verified=3 failed=0 open=0; G5 review/REVIEW.md; G6 C1,C2,C3; G7 ar anchor --met

## What the run established

Over B = {M in {-1,0,1}^{3x3} : rank <= 2} (7875 data, field data zero) the maximal drop modulus c* = max(0,(sig1^2-sig2^2)/2) is NOT monotone non-increasing in the largest 2x2 minor m(M): M1 = [[1,0,0],[0,0,0],[0,0,0]] has m=0, c*=1/2 and M2 = [[-1,-1,-1],[-1,-1,0],[0,0,-1]] has m=1, c*=sqrt(3); 4652784 violating pairs; m=0 iff rank<=1 reproduces the campaign criterion
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
