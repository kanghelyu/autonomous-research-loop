# Run 2026-12-05-masa-thinness-corrected

| | |
|---|---|
| opened | 2026-09-24T16:00:57+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-thinness-corrected-statement` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T16:29:12+08:00 |

## The question, verbatim

> Row (BR) shows the failure set `{min_i ρ_i ≤ 0} = {P > 0}` is open and nonempty, hence not thin, while the thin object is the degeneracy locus `Z(P)`. Is the corrected statement — the degeneracy locus is thin and the failure region is open — a theorem for the general two-site coupling (a general traceless `J`, not only the `zz` slice), and is the eliminant still of degree one in the coupling there (row (BO)’s degree-one identity is proved on the `zz` slice at the certified tilt)? State the corrected form of the second half of `(RH)` explicitly.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertions (Y1,Y2,Y3) passed every verification channel at symbolic strength; the frozen question's three clauses are answered: the eliminant is quartic (degree one is a rank-one-slice phenomenon of the stationarity polynomial), the corrected pair (open failure region, thin degeneracy locus) holds on the declared general class, and the corrected form of the second half of (RH) is stated
- the criterion discharged by: Y1, Y2, Y3 (symbolic scope; exact-rational channel scripts/gen_check.py)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 Y1,Y2,Y3 frozen; G3 artifacts/out/GEN.json; G4 ar verify 3/3 verified at symbolic; G5 review/REVIEW.md; G6 Y1,Y2,Y3; G7 ar anchor --met

## What the run established

General two-site coupling (diagonal G with |g3| a strict maximum, so genuinely non-rank-one): the tilt-criticality polynomial is QUADRATIC in the coupling (S = 300b^2-300a^2+175ab+108g1^2+84g1g3-192g3^2) and the failure-set eliminant E = 4 gamma^2 - sigma_max^4 is QUARTIC with both signs attained, so {rho < 0} is open and non-empty and Z(E) is a proper algebraic hypersurface; on g1 = 0 both collapse to row (BO)'s degree-1 stationarity form with root J = C and rho = -(25/384)P
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
