# Run 2027-03-09-masa-klocal-k-laws

| | |
|---|---|
| opened | 2026-09-24T22:59:59+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-klocal-k-laws-proof` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-09-24T23:07:48+08:00 |

## The question, verbatim

> Rows (EW) and (FE) tabulate the `K`-ladder and find two exact laws: the number of data admitting NO positive modulus is `12, 18, 24, 30, 36` (arithmetic with step 6 across `K = 2..6`) and the number with a non-positive declared margin is `27, 81, 243, 729, 2187 = 3^(K-1)`. Both are now observed at five rungs, which is evidence and not proof. Prove them, or refute one at `K = 7`: state each count as a closed form in `K` for the declared kind of box (one `K`-site term with coefficient in `{0,1}`, uniform axis-aligned field of magnitude `1` or `2`, decided at the `3^K` axis tuples) and prove the identity, OR compute `K = 7` exactly and report whether the arithmetic progression and the exact power continue. A proof and an exact refutation are equally complete; a sixth data point is not a proof and must not be called one.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **PARTIAL**
- terminal reason: 3/3 claims verified at symbolic scope; the hash-frozen criterion declared at SCOPE demands kernel evidence (--scope kernel, mis-declared for a finite-census lane), which these claims cannot reach; no claim widened, no re-anchor after the freeze
- the criterion discharged by: P1, P2, P3 (symbolic scope, declared box)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 P1,P2,P3 frozen; G3 artifacts/out/KLOCAL7.json; G4 ar verify 3/3 (verified=3 failed=0); G5 review/REVIEW.md; G6 P1,P2,P3; G7 ar anchor --met (discharge recorded, criterion unmet: symbolic vs kernel)

## What the run established

K=7 exact census (42 no positive modulus, 6561 non-positive declared margin) and the two K-laws 6K / 3^(K+1) confirmed on K=1..7 with zero structural disagreements; PARTIAL because the criterion was mis-declared as kernel.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
