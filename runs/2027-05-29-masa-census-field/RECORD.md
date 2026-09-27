# Run 2027-05-29-masa-census-field

| | |
|---|---|
| opened | 2026-09-25T07:58:28+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-offlocus-census-with-field` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-09-25T08:11:32+08:00 |

## The question, verbatim

> FROZEN QUESTION — offlocus-census-with-field
id: 2027-05-29-masa-census-field
Lane: symbolic (declared finite box; exact integer / algebraic arithmetic).

WHY: Row (HZ) decided the rank-3 stratum of the off-locus census exactly (c* = (lambda_1 - lambda_2)/2 with
lambda_i from the INTEGER matrix M M^T; 19683 = 1 + 338 + 7536 + 11808 by rank; c* = 0 at exactly 1441 data)
and its own stated boundary is that the box carries ZERO FIELD DATA. The fielded census is the widening the
campaign needs, because rows (HU)/(HX) show the field direction changes both boundedness and attainment.

DELIVERABLES:
(1) Declare a fielded box (for example the 19683 couplings with a declared field h = lambda e_z per site and
    a declared lambda grid) and decide the census: how many data have c* = 0, how many have c* > 0, and the
    exact per-rank strata counts.
(2) Decide whether the vanishing set is still an integer/algebraic test, and give it; state whether (HZ)'s
    counts are recovered as the lambda -> 0 slice.
(3) MANDATORY CONTROLS: (HZ)'s 1/338/7536/11808 and 1441 reproduced at lambda = 0; the 40 spectrum classes;
    (HU)'s unbounded family and (HX)'s floored bound cited as the two field regimes.
HONEST BOUNDARY: min_i rho_i <= 0 is never a drop failure; a census is not a theorem for all M; if the fielded
census is only decidable on a sub-box, name it.

STALE-CONTROL CORRECTION -- ADDED BY THE ORCHESTRATOR 2026-09-25 08:10. This file was frozen quoting (HZ)'s
"c* = 0 at exactly 1921", and its mandatory control in (3) previously read "1921 reproduced at lambda = 0".
That is WRONG and has been corrected in place to 1441: (HZ) said 1921 = 1 + 0 + 480 + 1440, and the exact
count is 1441 = 1 + 0 + 480 + 960, because c* = (lambda_1 - lambda_2)/2 vanishes iff the TOP TWO eigenvalues
of M M^T coincide, while the discriminant test used there also fires when the repeated root is the SMALLEST.
Rows (II) and (IN) carry the correction and the independent V-line audit. CONSEQUENCE FOR THE LANE: the
lambda -> 0 slice must reproduce 1441/18242, NOT 1921/17762 -- a run that "reproduces" 1921 has reproduced
an over-count and has FAILED this control. This is the same failure mode that the original
family-normalised-census freeze hit when its first mandatory control quoted a numeral that a later landed row
overturned; the orchestrator now sweeps the freeze files for quoted numerals whenever a landed row corrects
one (that sweep is what produced this note).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **PARTIAL**
- terminal reason: 4/4 claims verified at symbolic scope; the freeze's deliverable (1), the fielded census counts c*=0 / c*>0, is NOT delivered. C3 proves the fielded modulus is not a function of the field-free class (M_a=e1e2^T and M_b=e1e3^T share M M^T=diag(1,0,0) yet have c*_a=0 and c*_b=1/2 at lambda^2=1/2), so the census needs the general fielded maximiser; named residue.
- the criterion discharged by: C1, C2, C3, C4 (symbolic)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C4 frozen; G3 artifacts/out/CENSUS_FIELD.json; G4 ar verify 4/4 verified, 0 failed; G5 review/REVIEW.md; G6 C1-C4; G7 OPEN (anchored criterion not discharged - the fielded census is the residue)

## What the run established

The fielded two-site drop modulus is not a function of the field-free spectrum class: at lambda^2=1/2 the data M_a=e1e2^T and M_b=e1e3^T share M M^T=diag(1,0,0) yet have c*=0 and c*=1/2; the lambda->0 slice reproduces the corrected census 1441=1+0+480+960 (NOT the stale 1921).
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
