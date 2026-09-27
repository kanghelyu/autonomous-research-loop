# Run 2027-04-13-masa-eliminant-d3

| | |
|---|---|
| opened | 2026-09-25T02:08:32+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-thinness-eliminant-degree-d3` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T02:13:16+08:00 |

## The question, verbatim

> On the two-site qubit slice the eliminant is degree one in the coupling (row (BO) exists to record that correction), and the thinness half's concrete open object is the eliminant's degree for a general coupling (run ar-run-masa-cert-region-general and the window's own thinness questions). Question: compute the eliminant's degree for a QUTRIT (d = 3) two-body coupling on a declared box -- the first case where the per-site dimension exceeds two and the diagonal/off-diagonal structure differs from the qubit case. Set up the elimination explicitly (the polynomial system, the ring, the resultant or Groebner basis, the monomial ordering), produce the eliminant, state its degree and leading coefficient's factorisation, and check the qubit case (d = 2) as a specialisation where the degree must be one. Report whether the degree depends on the datum (in which case give the exact function or two witnesses with different degrees, both eliminants shown), and how the degree compares with the count 7536 of singular determinant-zero matrices of {-1,0,1}^9 with rank >= 2 that row (FG) established. Deliverable: the elimination setup, the eliminant, its exact degree or the two-degree refutation, the d = 2 specialisation check, and the comparison with the 7536 count.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the eliminant of a qutrit (d=3) two-body coupling is computed exactly by the symmetric-function route (power sums plus Newton, no eigenvalue extracted): degree 8 in gamma^2 and degree 32 in t at the declared generic ray against 28 at the degenerate ray, so the degree is datum-dependent, with the drop 32-28=4 explained as 7*4+0 and the leading coefficient 2^28*31^5*193; the qubit specialisation reproduces 12/8, and the 7536 control is recounted with the honest comparison
- the criterion discharged by: Q1, Q2, Q3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 Q1,Q2,Q3 frozen; G3 artifacts/out/ELIMINANT_D3.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 Q1,Q2,Q3; G7 ar anchor --met

## What the run established

Extends the eliminant line to a qutrit coupling: Phi_d = prod over d^2-1 eigenvalues, degree d^2-1 in gamma^2, with the qubit 12/8 reproduced and the qutrit 32 against 28 refuting a single degree, the drop explained exactly and the leading coefficient factorised.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
