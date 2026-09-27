# Run 2027-02-03-masa-failure-measure-gen

| | |
|---|---|
| opened | 2026-09-24T18:42:34+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-failure-measure-general-coupling` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T18:46:19+08:00 |

## The question, verbatim

> Row (CZ) (run `ar-run-masa-failure-set-measure`) computes the exact measure of the `kappa = 1/2` failure set on the declared box `B = [0,2] x [0,10]` in `(alpha, beta)`: `lambda(failure) = 215/12 - sqrt(1201)/12`. Do the same for the general-coupling locus `{E <= 0}` of rows (BV)/(CL) on the same box with the coupling fixed at `J = C` on the rank-one slice, and give the exact measure in `Q(sqrt(1201))` or the exact obstruction (e.g. the locus is not semialgebraic-of-degree-2 in the box). Compare the two measures exactly and state which failure set is larger on this box, with the exact difference.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertions (Y1,Y2,Y3) passed every verification channel at symbolic strength; the general-coupling failure locus's measure is given exactly in radicals as 20 - 2(t2-t1) = 19.315138998..., the Q(sqrt(1201)) branch is refused with the exact degree-8 obstruction, and the general-coupling locus is rigorously larger than the kappa = 1/2 set by 4.286426240...
- the criterion discharged by: Y1, Y2, Y3 (symbolic scope; exact channel scripts/fmg_check.py)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 Y1,Y2,Y3 frozen; G3 artifacts/out/FMG.json; G4 ar verify 3/3 verified at symbolic; G5 review/REVIEW.md; G6 Y1,Y2,Y3; G7 ar anchor --met

## What the run established

On row (CZ)'s box B = [0,2]x[0,10] with the coupling fixed at J = C, the general-coupling failure locus {E <= 0} is computed exactly downstream of row (CZ)'s cited identity E|_(J=C) = -(625/4608)Q: Q = alpha^4 f(beta/alpha) with f(t) = 144t^4+168t^3-271t^2-168t+144, which is TWISTED-PALINDROMIC: f(t)/t^2 = 144w^2+168w+17 with w = t - 1/t, equivalently (12w+7)^2 = 32, so w = (-7 -/+ 4 sqrt 2)/12 exactly and the two POSITIVE roots are the exact radicals t1 = (w2+sqrt(w2^2+4))/2 = 0.603169876... and t2 = (w1+sqrt(w1^2+4))/2 = 0.945600377..., reproducing row (CZ)'s decimals 0.6031698... and 0.9456003...; the other two roots are negative (-1.0575..., -1.6579...), so the failure locus is exactly the union of the cones {beta <= t1 alpha} and {beta >= t2 alpha} and its measure is 20 - 2(t2 - t1) = 19.315138998... The question's Q(sqrt(1201)) branch is REFUSED WITH THE EXACT OBSTRUCTION: the measure's minimal polynomial over Q has degree 8 while [Q(sqrt(1201)) : Q] = 2, so no such expression exists -- this also CORRECTS row (CZ)'s F3, whose 'algebraic of degree 4' is true of each root of f but false of the difference t2 - t1 of two independent degree-4 numbers (degree 8); the conclusion (irrational, not in Q(sqrt(1201))) is unaffected. THE COMPARISON: the kappa = 1/2 measure is 215/12 - sqrt(1201)/12 = 15.028712758..., so the GENERAL-COUPLING LOCUS IS LARGER, with the exact difference 25/12 + sqrt(1201)/12 - 2(t2 - t1) = 4.286426240... > 0, decided RIGOROUSLY by lambda_+ > 2 (because 25 + sqrt(1201) > 48 iff 1201 > 529) > 1/2 > t2 - t1 (by the exact rational brackets t1 in [6031698/10^7, 6031699/10^7] and t2 in [9456003/10^7, 9456004/10^7])
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
