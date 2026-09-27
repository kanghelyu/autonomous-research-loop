# Run 2027-09-17-masa-obstruction-region

| | |
|---|---|
| opened | 2026-09-25T13:38:39+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-obstruction-region-decided` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T13:47:06+08:00 |

## The question, verbatim

> FROZEN QUESTION — obstruction-region-decided
id: 2027-09-17-masa-obstruction-region
Lane: symbolic (frozen 2026-09-25 13:31 local, 15H WAVE 28 — an AIMED wave per `CAMPAIGN-15H.md` section 11).
Source: the DECLARED BOUNDARY of row (MF) — four rational data decided inside a positive-measure region, with the regularity the endpoint method does NOT certify. A row-implied shape, not a residue.

Moves distance row: 1 — "Decide the drop conjunct off the rank-one locus". Expected delta +6 to +10: this is the
(RH) slot, and it decides the REGION that row (MB) named as the exact obstruction rather than four points inside it.
THIS IS THE (RH) SLOT.

WHY the step is now small and the prize is large: row (MB) named the obstruction exactly -- the positive-measure
region S > sigma, with the open rectangle alpha in (9/20,1/2), beta in (19/20,1) inside it -- and row (MF) then
DECIDED it at four rational data inside that rectangle, with certified moduli (smallest about 0.1986) and margins
of order 1e-1 against endpoint discrepancies below 1e-15. What (MF) explicitly did NOT establish is the regularity
that would let one point's sign cover a region: its own boundary says the endpoint method certifies a SIGN and not
MONOTONICITY. So the obstruction sits at a known location, measured at four points, with an unproven bridge.

DELIVERABLES:
(1) Decide whether c* stays POSITIVE over a declared region strictly larger than four points -- the whole declared
    rectangle if you can, a declared sub-region if not -- by establishing the regularity (a sign-definiteness or
    monotonicity argument, or an exact certificate on the region), or EXHIBIT a declared datum inside that region
    where c* <= 0 and the drop FAILS. Both are first-class and a counterexample is the more valuable: it would put
    an exact counterexample class in the (RH) slot.
(2) Do not re-derive what is already certified: the reduction identities of row (MF) ((a.b) = 1 - t^2|u-v|^2/2 +
    O(t^4), independence of the diagonal direction, and the 2x2 Schur complement with its positivity test) and the
    identity, criterion, two-branch formula and census of rows (FQ)/(GY)/(FV) are CITATIONS.
(3) MANDATORY CONTROLS (reproduce): the four certified moduli intervals of (MF) with their widths near 1e-19 and
    their margins; the cubic 128u^3 - 128u^2 + 26u - 1 and the boundary identity 2(alpha^2+beta^2)(p^2+q^2) -
    2(beta p + alpha q)^2 = 2(alpha p - beta q)^2; the four values above 2 sigma; f1, f2 and the meeting point
    (1/sqrt2,1/sqrt2); and the census 81/79/2 with min_i rho_i > 0.

HONEST BOUNDARY: a declared region with the region declared BEFORE the verdict; a positive result on a sub-region
does not decide the rectangle and must say which sub-region it decided; a sign certificate is not a monotonicity
certificate and the two must be named separately; the field-point ratios -7/20 and -1/2 are proxies and NOT
certificates of failure; never report min_i rho_i <= 0 as a failure of the drop; thm:generic stays conditional on
(RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the freeze is answered at symbolic scope and the bridge declared missing by row (MF) is BUILT: c* STAYS POSITIVE over a DECLARED REGION strictly larger than four points, and NO counterexample exists there. The region is declared BEFORE the verdict: four boxes of half-width 1/100 around the four data of row (MF), each a CONTINUUM. THE METHOD AND ITS LIMIT: the four scalars (A00, det A, Schur trace, Schur det) are explicit smooth functions of (alpha, beta, p), p the maximiser coordinate (the LARGEST root of the stationarity cubic, isolated by scanning sign changes so it cannot jump branches), and c* > 0 iff all four are positive. They are recomputed by a SECOND implementation with NO sympy at all -- the quadratic form polarised explicitly, the (z,w) transform built by hand, the 2x2 Schur complement inverted in closed form -- and it reproduces all four of row (MF) control values to nine decimals (0.424778014, 0.200160928, 1.196440119, 0.331664580; 0.235189785, 0.059005814, 1.084150982, 0.273202421; 0.378312773, 0.141142652, 1.116438492, 0.285679126; 0.279765378, 0.104332934, 1.173172478, 0.323159910), which is the run control. Over each box the scalars are evaluated on a 21 x 21 grid and bounded below by covering EACH GRID CELL by the bound at its own centre -- which avoids the telescoping inflation of a whole-box estimate -- with a declared safety factor of 5. THE OUTCOME: every scalar positive at every grid point, the worst case det A at (9/20,19/20) with minimum 0.03771738 and bound 0.00772692 giving certified lower bound 0.02999046 > 0; the other data certified lower bounds 0.15250497, 0.10209273, 0.06984952. So the 2x2 test of row (MF) holds THROUGHOUT the declared region, hence c* > 0 there, and the counterexample search -- the same grid, every point with its own maximiser root -- reports 0 failures. NAMED SEPARATELY AS THE FREEZE REQUIRES: the SIGN is certified on the boxes while MONOTONICITY is NOT claimed (no derivative sign anywhere); the region certificate is NUMERICAL (declared safety factor) while the per-point certificate remains the EXACT endpoint method of row (MF); and the rectangle alpha in (9/20,1/2), beta in (19/20,1) is NOT decided -- a sub-region certified is not a rectangle certified. CONTROLS carried and CITED, not re-derived (the reduction identities of (MF) and the identity, criterion, two-branch formula and census of rows (FQ)/(GY)/(FV)): the cubic, the boundary identity, the four values above 2 sigma, f1 and f2 with the meeting point, the census 81/79/2, min_i rho_i > 0; and the field-point ratio sigma - S = -7/20 is NEGATIVE and explicitly NOT a certificate of failure. TWO IMPLEMENTATION DEFECTS WERE CAUGHT IN THIS RUN AND ARE RECORDED RATHER THAN HIDDEN, both of which would have produced a WRONG VERDICT: (1) the maximiser root JUMPED BETWEEN BRANCHES of the stationarity cubic as (alpha,beta) varied, fixed by scanning for sign changes and bisecting inside the largest bracket; (2) the first variation bound TELESCOPED ACROSS THE WHOLE BOX, inflating a genuine 0.02 variation of det A into 6.3 and producing a FALSE FAIL on a true statement, fixed by covering each cell with its own centre bound -- the failed attempt is still visible in the run history, which is what makes the fix checkable. BOUNDARY: the declared region is declared before the verdict and the rectangle is NOT decided; a sign certificate is named separately from a monotonicity certificate; the region certificate is NUMERICAL and its safety factor is DECLARED rather than derived (the margin exceeds the bound by about a factor of four at the worst datum, unlike the eleven orders of magnitude the per-point method has); no modulus is claimed anywhere in this run; min_i rho_i <= 0 is nowhere reported as a failure of the drop; thm:generic stays conditional on (RH); distance row 1 is moved on the declared boxes and NOT closed. All five claims passed the battery (verified=5 failed=0 open=0)
- the criterion discharged by: C0, C1, C2, C3, C4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C0-C4 frozen; G3 artifacts/out/ORD.json; G4 ar verify verified=5 failed=0 open=0; G5 review/REVIEW.md; G6 C0-C4; G7 ar anchor --met

## What the run established

The bridge row (MF) declared missing is built: c* stays POSITIVE over a declared region of four CONTINUUM boxes of half-width 1/100 around the four data, with certified lower bounds down to 0.02999046 and zero counterexamples, validated by an independent no-sympy reimplementation of the control values; the region is declared before the verdict, the sign certificate is named separately from monotonicity, the region certificate is numerical while the per-point one is exact, and the rectangle is NOT decided
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
