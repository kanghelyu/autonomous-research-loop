# Run 2027-05-02-masa-census-audit

| | |
|---|---|
| opened | 2026-09-25T02:21:05+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-offlocus-census-correction-audit` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T02:25:19+08:00 |

## The question, verbatim

> FROZEN QUESTION — offlocus-census-correction-audit
id: 2027-05-02-masa-census-audit
Lane: trust line. Do NOT import, source or read the script or artifacts of
ar-run-masa-offlocus-drop-failure-characterisation; compare against its registered claims (Y1--Y5) only.

WHY: row (GY) corrects row (FT)'s box-B counts from 17762/1921 to 18242/1441, on the ground that (FT)'s
degeneracy helper tested "the characteristic polynomial of M M^T has a repeated root" (a repeated singular
value OF ANY RANK) rather than sigma_1 = sigma_2. A correction found by one lane must be confirmed by
another: this run audits BOTH the corrected counts AND the error mechanism independently.

DELIVERABLES:
(1) Recompute by an independent exact-integer route (discriminant of the cubic characteristic polynomial of
    M M^T together with a test that the double root is the LARGEST) the count over {-1,0,1}^{3x3} of
    {sigma_1 = sigma_2}: expect 1441 = 960 rank-3 + 480 rank-2 + 1 rank-0, hence 18242 pass / 1441 fail.
    Box A's 64/17 must be reproduced.
(2) REPRODUCE THE ERROR, not only the correction: the predicate "some singular value repeats" must give
    exactly 1921 fail / 17762 pass (MANDATORY CONTROL), and the difference set of the two predicates must be
    reported: expect exactly the 480 rank-3 data with sigma_1 > sigma_2 = sigma_3.
(3) The witness datum M* = [[-1,-1,-1],[-1,-1,1],[-1,1,0]] must have spectrum (2, sqrt2, sqrt2) and c* = 1
    at the attainment datum y = (u_2, v_2), with Phi = sqrt2 and D = 2 exactly.
(4) Test c* = max(0, (sigma_1^2 - sigma_2^2)/2) at declared data of BOTH boxes by an independent route -- it
    tightens (FT)'s enclosure to an equality; a counterexample WOULD BE the deliverable.
(5) Reproduce the field census at (alpha,beta) = (1,3): box B 18948 obstruction / 735 stationary / 7
    aligned; box A 76 / 5 / 3 -- and state any disagreement with (GY).

MANDATORY CONTROLS: the 1921/17762 error mechanism (item 2); M* giving c* = 1 (item 3); box A 64/17.
HONEST BOUNDARY: state what is not decided -- in particular whether a third predicate of yet another shape
re-derives the corrected counts. A disagreement is the deliverable, not a nuisance: this is a TRUST run and
the audited run's artifacts are to be left untouched.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: independent exact-integer recomputation confirms the corrected counts (box B 1441 = 960+480+1 so 18242/1441, rank strata 1/338/7536/11808 with 7536 reproducing row (FG); box A 64/17 = 1+16) and reproduces the witness M* with spectrum (2, sqrt2, sqrt2) and c* = 1; the error predicate shape is pinned: Delta = 0 gives 2259 while Delta = 0 with rank != 1 gives the row own 1921 = 2259 - 338, the 338 being exactly the rank-1 zero-pair data, so the difference set is the 480 rank-3 data
- the criterion discharged by: K1, K2, K3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 K1,K2,K3 frozen; G3 artifacts/out/CENSUSAUDIT.json; G4 ar verify verified=3 failed=0 open=0; G5 review/REVIEW.md; G6 K1,K2,K3; G7 ar anchor --met

## What the run established

An independent cubic-discriminant route confirms the corrected off-locus census (box B 18242/1441 with strata 960+480+1 and rank-2 total 7536; box A 64/17=1+16) and the witness M* (spectrum (2, sqrt2, sqrt2), c* = 1), and pins the error predicate shape: Delta = 0 alone gives 2259 while Delta = 0 with rank != 1 gives the row own 1921 = 2259 - 338, the 338 being exactly the rank-1 data whose repeated singular value is the zero pair.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
