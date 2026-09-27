# Run 2027-09-14-masa-second-variation-pencil

| | |
|---|---|
| opened | 2026-09-25T13:24:26+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-second-variation-pencil-at-maximiser` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T13:28:15+08:00 |

## The question, verbatim

> FROZEN QUESTION — second-variation-pencil-at-maximiser
id: 2027-09-14-masa-second-variation-pencil
Lane: symbolic (frozen 2026-09-25 13:24 local, 15H WAVE 26 — an AIMED wave per `CAMPAIGN-15H.md` section 11).
Source: the NAMED REMAINDER of row (MB) — the run that took the (RH) slot located the obstruction exactly and then named, without certifying, what decides the rest. This is transcription of that shape, not a residue.

Moves distance row: 1 — "Decide the drop conjunct off the rank-one locus" (the distance file's largest single
move). Expected delta +6 to +12: the conjunct is still open, but its remainder is now a SINGLE declared finite
computation, which is why the interval is stated narrower than the item's full range. THIS IS THE (RH) SLOT.

WHY the remainder is small and exact: row (MB) showed, inside the obstruction, that (i) the maximiser is an
ISOLATED ALGEBRAIC point and the field point is NOT it; (ii) by the a<->b symmetry the maximum of F is attained at
a = b = n, hence is the maximum of G(n) = 4 n_x^2 n_y^2 + 2 (beta n_x + alpha n_z)^2; (iii) on the boundary
p^2 + q^2 = 1, G = 2 (beta p + alpha q)^2 while 2 (alpha^2 + beta^2)(p^2 + q^2) - 2 (beta p + alpha q)^2 is
IDENTICALLY 2 (alpha p - beta q)^2, so G <= 2 sigma there with equality EXACTLY at the field point, whence a maximum
above 2 sigma is INTERIOR; (iv) stationarity reduces to a CUBIC in u = p^2 (at (1/2,1): 128u^3 - 128u^2 + 26u - 1),
whose root at each of the four declared data is isolated to a rational interval of width 1e-18 and CERTIFIED above
2 sigma (2.5504 > 5/2, 2.3187 > 221/100, 2.3791 > 461/200, 2.4843 > 481/200); and (v) by row (LI) the drop IS the
non-degeneracy condition, so what remains is the SIGN STRUCTURE of a 4x4 second-variation pencil at that algebraic
maximiser. (MB) did NOT reduce those signs modulo the cubic, and named that as exactly the gap.

DELIVERABLES:
(1) Reduce the 4x4 second-variation pencil's sign structure MODULO the cubic and decide, for each declared datum
    inside the obstruction, whether c* > 0 — or exhibit a declared datum where it fails and the drop therefore
    fails. A negative outcome is first-class: it would put an exact counterexample class in the (RH) slot, which
    the distance file explicitly values.
(2) State the modulus at the maximiser for every datum you decide, as a RATIONAL or a certified interval, never as
    a floating-point value and never as a ratio at a point. A field-point ratio is not a modulus; the two data
    (1/2,1/2) and (1/2,1) have field-point ratios -1/2 and -7/20 and that is NOT a certificate of failure.
(3) MANDATORY CONTROLS (reproduce): the cubic 128u^3 - 128u^2 + 26u - 1 at (1/2,1) with its isolated root; the
    boundary identity 2 (alpha^2 + beta^2)(p^2 + q^2) - 2 (beta p + alpha q)^2 = 2 (alpha p - beta q)^2 and the
    four certified values above 2 sigma; the census 81 / 79 / 2; f1, f2 and the meeting point (1/sqrt2, 1/sqrt2);
    and min_i rho_i > 0 with row (FQ).
(4) CITE, DO NOT RE-DERIVE (a duplication check is deliverable (0) only if you can shorten it, so it is folded
    here): the identity F(u,u) - F(y) = sigma D + Phi^2 - P(y), the criterion "(u,u) is a maximiser iff
    S_centred <= sigma", the two-branch formula and the census are carried by
    `ar-run-masa-offlocus-drop-witness-modulus`, `ar-run-masa-offlocus-drop-failure-characterisation` and
    `ar-run-masa-offlocus-two-site-reduction`. Row (LB) was corrected once for re-deriving these; do not repeat it.

HONEST BOUNDARY: a declared family, a declared box and a declared sub-family strictly inside the obstruction;
several signs of the pencil may remain undecided and it is CORRECT to terminal PARTIAL and say which datum is
undecided and why; the engine terminal and the ledger terminal may disagree (row (MB) recorded exactly that, with
the engine reading SOLVED while the ledger read PARTIAL) and if they do, report BOTH rather than the flattering one;
never report min_i rho_i <= 0 as a failure of the drop; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the freeze is answered at symbolic scope and the answer is POSITIVE on the declared box: INSIDE THE OBSTRUCTION THE DROP HOLDS. The reduction that makes row (MB) remainder finite is two IDENTITIES: (R) because the sites are normalised, (a.b) = 1 - t^2 |u-v|^2/2 + O(t^4), so the displacement form D = 2(1-(a.b)^2) is EXACTLY 2|u-v|^2 at the order the pencil needs and is INDEPENDENT of the diagonal direction z = u+v; (Q) F = F0 + t^2 Q(u,v) + O(t^3) with Q a quadratic form on the 4-dimensional tangent space, so writing -Q = [[A,B],[B^T,C]] in (z,w) coordinates and minimising over z -- legitimate by (R) -- leaves the 2x2 SCHUR complement C - B^T A^{-1} B, and c* > 0 IFF A is positive definite AND that Schur complement is. THE DECISION: the test is satisfied at ALL FOUR declared data inside alpha in (9/20,1/2), beta in (19/20,1), with the four scalars taken at the WORSE of the two endpoints of a rational isolating interval of width 1e-18: (1/2,1) A00 = 0.424778, det A = 0.200161, Schur trace 1.196440, Schur det 0.331665; (9/20,19/20) 0.235190, 0.059006, 1.084151, 0.273202; (1/2,19/20) 0.378313, 0.141143, 1.116438, 0.285679; (9/20,1) 0.279765, 0.104333, 1.173172, 0.323160. Every margin is of order 1e-1 against endpoint discrepancies below 1e-15, so the signs are certified; and by row (LI) this IS the drop, because the maximiser is NON-DEGENERATE and no flat direction forces c* = 0. THE MODULUS, deliverable (2), per datum as a CERTIFIED INTERVAL from the eigenvalue formula with the discriminant identity (l1+l2)^2-4 l1 l2 = (l1-l2)^2 as its symbolic content: (1/2,1) c* in [0.21817385240492864534, 0.21817385240492864558]; (9/20,19/20) [0.19919865934297126592, 0.19919865934297126614]; (1/2,19/20) [0.19859626919027918575, 0.19859626919027918609]; (9/20,1) [0.22096832207955356831, 0.22096832207955356879] -- each of width about 1e-19, all strictly positive, the smallest about 0.1986. Never a floating-point value and never a ratio at a point: the field-point ratios -7/20 and -1/2 are reported only as the proxies they are and are explicitly NOT certificates of failure. CONTROLS recomputed with the older material CITED and not re-derived (rows (FQ)/(GY)/(FV) carry the identity, the criterion, the two-branch formula and the census, which is the correction row (LB) received): the cubic 128u^3-128u^2+26u-1 as the sextic in p; the boundary identity 2(alpha^2+beta^2)(p^2+q^2)-2(beta p+alpha q)^2 = 2(alpha p - beta q)^2 giving the boundary maximum 2 sigma AT the field point; the four certified values above 2 sigma; f1 and f2 with the meeting point (1/sqrt2,1/sqrt2); the census 81/79/2; and min_i rho_i > 0 with the two-data statement of row (FQ). BOUNDARY: the declared box is FOUR rational data inside a POSITIVE-MEASURE region, so the region is NOT decided and no modulus is claimed outside the box; the endpoint method certifies a SIGN rather than monotonicity, with eleven orders of magnitude of slack; the diagonal direction is irrelevant only AT SECOND ORDER, which is all the modulus sees; a general c* in (alpha,beta) is NOT claimed; min_i rho_i <= 0 is nowhere reported as a failure of the drop; thm:generic stays conditional on (RH); distance row 1 is moved on the declared box and NOT closed. BOTH TERMINALS AGREE on this run, unlike its predecessor (MB). All five claims passed the battery (verified=5 failed=0 open=0)
- the criterion discharged by: C1, C2, C3, C4, C5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C5 frozen; G3 artifacts/out/SVP.json; G4 ar verify verified=5 failed=0 open=0; G5 review/REVIEW.md; G6 C1-C5; G7 ar anchor --met

## What the run established

Row (MB) remainder is reduced to a 2x2 Schur test and DECIDED on the declared box: inside the obstruction the drop HOLDS, c* positive at all four data with certified intervals down to about 0.1986, because the maximiser is non-degenerate; the region itself is not decided and no modulus is claimed outside the box
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
