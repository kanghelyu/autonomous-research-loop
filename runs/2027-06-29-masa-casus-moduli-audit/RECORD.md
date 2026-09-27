# Run 2027-06-29-masa-casus-moduli-audit

| | |
|---|---|
| opened | 2026-09-25T08:36:23+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-casus-moduli-intervals-audit` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T08:39:38+08:00 |

## The question, verbatim

> FROZEN QUESTION — casus-moduli-intervals-audit
id: 2027-06-29-masa-casus-moduli-audit
Lane: symbolic (trust / V-line).

WHY: run 2027-06-22-masa-casus-real (note row (IZ)) gave the five casus irreducibilis values by Viete's
trigonometric solution and carried the moduli as c* = delta/2 with CERTIFIED RATIONAL ISOLATING INTERVALS.
Note also that (IZ) is the row whose engine record reads PARTIAL because K4 failed on a wiring defect -- so its
strongest content is exactly the class of claim a second line should check rather than inherit. An interval
that is merely written down is not an interval that has been verified, and the campaign's own history has
three rows corrected by exactly this kind of independent re-derivation.

DELIVERABLES:
(1) Independently re-derive, from the definitions and importing no audited run's script or artefact, the five
    casus values and their moduli, and state for each whether row (IZ)'s recorded quantities are CONFIRMED or
    corrected, with the exact comparison (not a numerical agreement).
(2) Verify the certified intervals themselves: that each recorded interval CONTAINS the true value and that the
    branch (z_0 / z_1 / z_2) recorded for each class is the one the triple-angle identity selects, with the
    exact interval containment argument rather than a re-evaluation.
(3) MANDATORY CONTROLS: (7,7,1) reproduced exactly as delta = 2 + 2 sqrt2 (x^2 - 4x - 4) and (6,9,4) as
    delta = 3, c* = 3/2; the per-class data (5,6,1): A = sqrt21/3, c = -3sqrt21/14, z_0; (6,5,1): A = sqrt7,
    c = -sqrt7/14, z_0; (6,9,1): A = sqrt3, c = -sqrt3/2, z_2; (7,11,1)/(8,16,4): A = 16/3, c = 487/512,
    z_2/z_1; and the ordering z_0 > z_2 > z_1 reproduced as FORCED by |c| < 1.

HONEST BOUNDARY: an audit of recorded quantities, not a new solution of the cubic; classification is not
refutation and a discrepancy must be reported with the exact failed test; state explicitly that a
trigonometric real description is NOT a radical expression; the box is D with zero field data and the rank-3
stratum only; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: row (IZ)'s five casus moduli intervals are CONFIRMED: for each class the recorded interval for delta = lambda_1 - lambda_2 contains the true value (decided by refining delta's exact isolating interval out of the class's own cubic until it is inside the recorded interval or provably disjoint -- no floating-point comparison), and the recorded c* interval is exactly the delta interval halved. The trigonometric certificate is exact: A = sqrt(-p/3) and c = -q/(2A^3) hold for the minimal polynomial x^3+px+q of delta with |c| < 1, so theta_0 in (0, pi/3) forces the branch order z_0 > z_2 > z_1, and each recorded branch -- (5,6,1) z_0, (6,5,1) z_0, (6,9,1) z_2, (7,11,1) z_2, (8,16,4) z_1 -- is confirmed by exact interval containment. Controls: (7,7,1) delta = 2 + 2 sqrt2 with x^2 - 4x - 4 and c* = 1 + sqrt2; (6,9,4) delta = 3 with c* = 3/2. Record note: the columns delta_exact, delta_real_form_value and agreement_error hold DECIMAL STRINGS and a floating-point difference, so they are not the exact content of that table -- the exact content is minpoly_of_delta and the moduli intervals; no numeral of row (IZ) moves, and its strongest content is CONFIRMED rather than inherited.
- the criterion discharged by: S1, S2, S3 (symbolic)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 S1-S3 frozen; G3 artifacts/out/CASUSAUDIT.json; G4 ar verify 3/3 verified, 0 failed; G5 review/REVIEW.md; G6 S1-S3; G7 ar anchor --met

## What the run established

Row (IZ)'s five casus moduli intervals and branch selections are verified as CONFIRMED by exact rational interval refinement -- their recorded intervals contain the true delta and their recorded branches are the ones the triple-angle identity selects -- and the table's delta_exact / delta_real_form_value / agreement_error columns are reported as decimal records rather than exact ones.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
