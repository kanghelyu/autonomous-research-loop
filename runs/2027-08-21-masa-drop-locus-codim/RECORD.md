# Run 2027-08-21-masa-drop-locus-codim

| | |
|---|---|
| opened | 2026-09-25T12:02:57+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-drop-failure-locus-codim` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T12:09:01+08:00 |

## The question, verbatim

> FROZEN QUESTION — drop-failure-locus-codim
id: 2027-08-21-masa-drop-locus-codim
Lane: symbolic (frozen 2026-09-25 12:20, 15H WAVE 20 -- the AIMED wave, `CAMPAIGN-15H.md` section 11).
Scope: symbolic. Kernel grade is a bonus, not a requirement; declare what the claims actually reach.
Moves distance row: 1, as an input to the `(RH)` route. Expected delta +4 to +8.
Source: rows (FQ), (FW), (IC), (HT), (IL), (IQ), (IW), (II), and the census rows' boxes. NOTE: this is NOT
`failure-locus-both-ways`, which asks whether the failure set is exactly `{min_i rho_i <= 0}` -- that
equivalence has already been decided NO (the two propositions are different), so that question must not be
launched.

WHY: the census decided the drop's failure POINT BY POINT -- the datum `M0` (FQ, FW), four sites (HT), the
connected four-site case that fails at every declared datum (IL), the level crossing (IC), the pair locus
(IQ), the fielded box (IW), and the corrected top of the stratum (II). A list of data cannot be a device for a
generic statement; a proper subvariety can. The `(RH)` route therefore needs the object rather than more
points: the failure locus with its equations and its codimension.

DELIVERABLES:
(1) The defining equations (an ideal, or the minimal set of polynomials) of the drop-failure locus in a
    declared family, and its codimension -- EXACTLY, not to a tolerance and not to six significant digits.
(2) Say which of the landed census data lie on that locus and which do not, naming (HT) and (IL) explicitly,
    and say whether the locus is irreducible there and what its components are.
(3) MANDATORY CONTROLS: reproduce the `M0` maximal modulus exactly zero; reproduce (II)'s extremal ordering
    against rank; reproduce the rank-3 split `6048 + 5760 = 11808` and the rank split `1/338/7536/11808`.

HONEST BOUNDARY: a declared family and box. "The locus is proper" is an input to `(RH)` and does not discharge
it; a locus of codimension 0 would be the refutation and must be reported as one, as a family statement.
`thm:generic` stays conditional on `(RH)`. Report `min_i rho_i <= 0` never as a failure of the drop.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the freeze is answered at symbolic scope in the declared family (n = 2, J = M0, field shape h = (beta,0,alpha), box GRID^2, 81 data). The field-point identity F(u,u) - F(a,b) = sigma D(a,b) - (n_a^T M0 n_b)^2 is DERIVED here from the definitions (the unit field point has zero middle coordinate, so (n^T M0 n) vanishes at it and F(u,u) = 2 sigma), giving c* = sigma - S wherever the field point is a maximiser. There the modulus vanishes EXACTLY on f1 = (alpha^2+beta^2)^2 - 2 beta^2 (alpha <= beta) and f2 = 2 alpha^2 - 1 (alpha >= beta): codimension 1, PROPER, and NO declared datum lies on it (all 79 decided data have c* > 0). f1 is irreducible over Q and splits over Q(sqrt2); f2 is a line; they meet at the single point (1/sqrt2, 1/sqrt2). The positive-measure region S > sigma (where the field point is NOT a maximiser, so the identity does not determine the modulus) is named as the EXACT OBSTRUCTION -- no codimension-0 refutation is claimed, because the field-point ratio there (-1/2 at (1/2,1/2), -7/20 at (1/2,1)) is not the modulus. All five claims passed the battery (verified=5 failed=0 open=0)
- the criterion discharged by: C1, C2, C3, C4, C5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C5 frozen; G3 artifacts/out/DLC.json; G4 ar verify verified=5 failed=0 open=0; G5 review/REVIEW.md; G6 C1-C5; G7 ar anchor --met

## What the run established

The drop-failure locus at the field point is the codimension-1 proper set {f1 = 0} union {f2 = 0} (no declared datum on it), with f1 irreducible over Q and splitting over Q(sqrt2) and the two components meeting at (1/sqrt2,1/sqrt2); the positive-measure region S > sigma is the exact obstruction to a density verdict for this family, not a refutation
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
