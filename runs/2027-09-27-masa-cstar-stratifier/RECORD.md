# Run 2027-09-27-masa-cstar-stratifier

| | |
|---|---|
| opened | 2026-09-25T15:18:24+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-cstar-monotonicity-stratifier` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T15:36:39+08:00 |

## The question, verbatim

> FROZEN QUESTION — cstar-monotonicity-stratifier
id: 2027-09-27-masa-cstar-stratifier
Lane: symbolic (frozen 2026-09-25 15:02 local, 15H WAVE 36 — an AIMED wave per `CAMPAIGN-15H.md` section 11).
Scope: symbolic. Kernel grade is a bonus; declare what the claims actually reach.
Moves distance row: 1 -- the sharp quantitative reading of the off-locus modulus. Expected delta +3 to +5.
Source: lane L1's draft D4, from run `2027-03-16-masa-offlocus-minor`, which REFUTED monotonicity of `c*` in the
largest minor with `4652784` violating pairs. Frozen as drafted, and the refutation is the reason it is worth a
run: the right stratifier is the question, not whether the wrong one fails.

WHY: the campaign's quantitative reading of row (FG) needed replacing, and the natural replacement -- a
monotone function of the spectrum -- was refuted exactly, with a counted violation set. That refutation leaves
a specific question: on a declared box, is `c* = (sigma1^2 - sigma2^2)/2` monotone non-decreasing in `sigma1` and
non-increasing in `sigma2`, and is the NORMALISED modulus `c*/sigma1^2 = (1 - (sigma2/sigma1)^2)/2` monotone in
the ratio ALONE? The second is the shape the note needs, because a statement in the ratio is a statement about
the coupling's shape rather than its scale.

DELIVERABLES:
(1) The sharp statement on a declared box, exactly: the monotonicity of `c*` in `(sigma1, sigma2)` and of the
    normalised modulus in `sigma2/sigma1`, each either proved with its domain or refuted with a counted violation
    set and an explicit violating pair.
(2) Whether the statement survives the FIELDED perturbation -- i.e. with a field of a declared shape added, is
    the normalised modulus still monotone in the ratio, and if not, the exact locus where it fails.
(3) MANDATORY CONTROLS: reproduce run `2027-03-16-masa-offlocus-minor`'s refutation of monotonicity in the
    largest minor, with the count `4652784` and at least one explicit violating pair; reproduce the exact
    optimal modulus `c*` on the all-axes one-bond family; and reproduce row (FG)'s rank-one-locus criterion
    (every `2x2` minor vanishes).

HONEST BOUNDARY: a declared box and a declared field shape; a monotonicity in one parameterisation is not
monotonicity in general, and a refutation here does not touch the drop verdicts already landed on other boxes.
`thm:generic` stays conditional on `(RH)`. Report `min_i rho_i <= 0` never as a failure of the drop.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the frozen deliverables decided exactly on the declared boxes: the pure two-parameter statement with its census and both controls, and the fielded modulus 2c*=|s1^2-2lam^2| with the exact failure locus 2lam^2=s1^2; battery verified=3 failed=0 open=0
- the criterion discharged by: Q1, Q2, Q3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 Q1,Q2,Q3 frozen; G3 artifacts/out/CSTAR_PURE.json,CSTAR_FIELD.json,CSTAR_ONEBOND.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 Q1,Q2,Q3; G7 ar anchor --met

## What the run established

on the declared boxes: c* = max(0,(s1^2-s2^2)/2) with 4c*^2 = t^2-4s at every rank; the kernel-direction fielded modulus is 2c* = |s1^2-2lam^2| with the exact failure locus 2lam^2 = s1^2; the K1 count 4652784 and the rank-one criterion are regenerated from the definitions
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
