# Run 2027-01-06-masa-rho-rational-offtilt

| | |
|---|---|
| opened | 2026-09-24T17:58:29+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-rho-rational-offtilt` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T18:02:15+08:00 |

## The question, verbatim

> Row (CA) (run `ar-run-masa-rho-rational-in-data`) proves that on the certified locus `W = W*` the margin is a POLYNOMIAL with denominator 1, and that OFF the certified locus there is NO rational closed form and no closed form at all -- the ratio at `s = 3/4 + 1/k` being exactly `(Q_i'(3/4) k + q_2)/16`, linear in `k`, hence divergent, so rationality is EQUIVALENT to the tilt being stationary. Two questions follow, both in scope: (a) is there a declared family on which the margin is rational off the certified locus (i.e. a non-stationary tilt with rational `rho`)? (b) for the general coupling of (BT), what is the exact condition on the datum for the margin to be rational -- express it in the invariants `T, D, E` and `gamma`, and give the exact set of data satisfying it.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertions (R1,R2,R3) passed every verification channel at symbolic strength; both halves of the question are answered three ways, one per definition and modulus: no family under (CA)'s ratio definition (Q_i(3/4) = 0 identically, the ratio affine in k), a declared family with a rational non-stationary margin under the (R66-b) eigenvalue definition with the (BJ)/(BO) constant, and for the (BK) 2 sqrt2 modulus the rational-margin set is exactly the failure boundary
- the criterion discharged by: R1, R2, R3 (symbolic scope; exact-rational channel scripts/rro_check.py)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 R1,R2,R3 frozen; G3 artifacts/out/RRO.json; G4 ar verify 3/3 verified at symbolic; G5 review/REVIEW.md; G6 R1,R2,R3; G7 ar anchor --met

## What the run established

Three exact answers. (R1) Under row (CA)'s ratio definition there is NO family with a rational margin off the certified locus, and the reason is structural: A^2 = 16(alpha+3beta/4)^2 with A = 4alpha+3beta gives Q_i(3/4) = 0 identically, so the ratio Q_i/(4s-3)^2 is 0/0 at the tilt and at s = 3/4 + 1/k it equals (Q_i'(3/4) k + q_2)/16, affine in k and hence divergent -- there is no finite value to be rational. (R2) Under the (R66-b) eigenvalue definition YES: the declared family alpha = 0, G = diag(0,0,g) gives a.v = 0 and gamma^2 = (beta^2 - 16g^2/25)^2, so gamma = |beta^2 - 16g^2/25| is rational and rho = gamma - g^2/2 is rational, while the tilt is stationary iff beta^2 = 16g^2/25 iff gamma = 0; at (beta,g) = (1,1), gamma = 9/25 and rho = -7/50 with a NON-stationary tilt. In general with rational sigma_max^2, rho is rational iff gamma^2 is a rational square. (R3) For the (BK) 2 sqrt2 modulus the rational-margin set is EXACTLY the failure boundary: rho = q rational forces sqrt(r) = q + 2 sqrt2 s, and squaring gives r = q^2 + 8s^2 + 4 sqrt2 q s, whose radical term must vanish, so q s = 0 and hence q = 0 and r = 8 s^2; i.e. rho in Q iff rho = 0 iff gamma^2 = 8 sigma^4, with sigma^2 the largest root of s^3 - T s^2 + D s - E. The zero-coupling case sigma^2 = 0 is separate and named
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
