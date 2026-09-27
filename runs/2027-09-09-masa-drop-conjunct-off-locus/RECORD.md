# Run 2027-09-09-masa-drop-conjunct-off-locus

| | |
|---|---|
| opened | 2026-09-25T13:07:39+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-drop-conjunct-off-rank-one` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-09-25T13:19:38+08:00 |

## The question, verbatim

> FROZEN QUESTION — drop-conjunct-off-rank-one
id: 2027-09-09-masa-drop-conjunct-off-locus
Lane: symbolic (frozen 2026-09-25 13:10 local; RE-SOURCED 13:20 after a pre-release check, see the notice; 15H WAVE 24 — an AIMED wave per `CAMPAIGN-15H.md` section 11).
Source: row (LB) — the newest drop row, landed this hour — and the landed `offlocus-drop-*` and maximiser-structure runs. NOT the leverage list: see the notice.

Moves distance row: 1 — "Decide the drop conjunct off the rank-one locus". Expected delta +10 to +18 (stated
conservatively; the distance file's own estimate is +12 to +18). THIS IS THE (RH) SLOT.

*** NOTICE ON THE SOURCE LINE, RECORDED BECAUSE IT WAS WRONG FIRST. *** This freeze was first written with the
source "DISTANCE-TO-GOAL-2026-09-24.md leverage list item 1". That was the RESIDUE ERROR `CAMPAIGN-15H.md`
section 11 names: the leverage list is a snapshot, and the record already carries EIGHT `offlocus-drop-*` runs plus
a maximiser-structure line (`offlocus-maximiser-structure`, `maximiser-family-classification`,
`margin-at-true-maximiser`, `offlocus-maximiser-dimension-d3`, `tilt-maximiser-status`), all note-cited. Asking a
lane to "decide the drop conjunct off the rank-one locus" on a snapshot's authority alone risks repeating work the
record may already contain. The question was therefore NOT released as first written: DELIVERABLE (0) below makes
the duplication check part of the run, so the risk is discharged inside the run rather than guessed at outside it.

WHY the question is live anyway: row (LB) — landed this hour — is explicit that the family it declares is NOT
decided, and it names the reason exactly. In the family n=2, J=M0, h=(beta,0,alpha) it derived the field-point
identity c* = sigma - S from the definitions and wrote the field-point failure locus as exactly {f1=0} union {f2=0}
(f1 = (alpha^2+beta^2)^2 - 2beta^2 on alpha <= beta, f2 = 2alpha^2 - 1 on alpha >= beta; codimension 1, proper; f1
irreducible over Q and splitting over Q(sqrt2); components meeting at (1/sqrt2,1/sqrt2)). But the identity
determines the modulus ONLY where the field point IS a maximiser, and the positive-measure region S > sigma, where
it is not, is named the EXACT OBSTRUCTION — the open rectangle alpha in (9/20,1/2), beta in (19/20,1) lying
entirely inside it. (LB) also states that the box's two such data, (1/2,1/2) and (1/2,1), are exactly the two row
(FQ) records as having no positive modulus. That obstruction is the target, and (LB) is one hour old, so a question
built on it cannot be a residue of an older snapshot.

DELIVERABLES:
(0) FIRST, AND IT IS NOT OPTIONAL — THE DUPLICATION CHECK. On a declared list of the landed runs named above,
    determine FROM THEIR OWN ARTIFACTS whether the S > sigma region (or the equivalent "field point is not a
    maximiser" region) is already decided, and REPORT THE VERDICT EVEN IF THE VERDICT IS "ALREADY DECIDED". A
    negative result here is a FIRST-CLASS OUTCOME and saves the campaign a run; cite the deciding run and stop.
    Do not assume either way, and do not treat "no row says so" as evidence that no run did it.
(1) Only if (0) leaves it open: decide the conjunct on a declared family reaching INSIDE the obstruction — a proof
    that the drop holds there, or an EXACT COUNTEREXAMPLE CLASS drawn from the S > sigma region, stated by its
    parameters and not by a plot. A counterexample is first-class and takes points away from row 1 while
    strengthening the paper's honesty.
(2) State the modulus at the MAXIMISER, not at a point: a ratio evaluated at a single datum is NOT an infimum over
    maximisers. Row (LB)'s first draft would have reported a codimension-0 refutation by making exactly that
    substitution, and its own freeze boundary caught it BEFORE any artifact existed.
(3) MANDATORY CONTROLS (reproduce): f1 and f2 with f1's irreducibility over Q and its split over Q(sqrt2) and the
    meeting point (1/sqrt2,1/sqrt2); the 81-data box with 79 decided and c* > 0 at each; the two non-positive data
    (1/2,1/2) and (1/2,1) with field-point ratios sigma - S = -1/2 and -7/20; and the declared check that
    min_i rho_i > 0 together with row (FQ)'s two-data statement.

HONEST BOUNDARY: a declared family and a declared box, with the family declared BEFORE its verdict; the obstruction
region is positive-measure, so deciding it on the box does not decide it in general and any general claim must name
the extra hypothesis it needs; deliverable (0) may legitimately return "already decided", in which case the run's
contribution is that verdict and its citation; thm:generic stays conditional on (RH) whatever this returns.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **PARTIAL**
- terminal reason: THE ENGINE SAYS SOLVED AND THE LEDGER SAYS PARTIAL, AND THE REASON IS DELIVERABLE (1) OF THE FREEZE. The engine reports verified=5 failed=0 open=0 with every gate met, because all five claims of this run passed every channel. But the freeze clause -- decide the conjunct inside the S > sigma obstruction, or exhibit an exact counterexample class by its parameters -- is UNDELIVERED: the second-variation definiteness test that decides it was named and NOT certified, so the conjunct remains OPEN and no modulus is claimed anywhere inside the obstruction. Stating that is the point of this record. DELIVERABLE (0), WHICH THE FREEZE RANKS ABOVE THE MATHEMATICS, IS DELIVERED IN FULL and its verdict is SPLIT: ALREADY CARRIED by the landed runs own artifacts are the identity F(u,u)-F(y) = sigma D + Phi^2 - P(y), the criterion (u,u) is a maximiser iff S_centred <= sigma, the two-branch field-point formula S = 2 beta^2/sigma on alpha <= beta and sigma/(2 alpha^2) on alpha >= beta, and the 81-data census of 79 field-point maximisers with c* > 0 and 2 without -- in ar-run-masa-offlocus-drop-witness-modulus (ledger id 2027-03-12-masa-offlocus-witness, whose declared box IS this family), ar-run-masa-offlocus-drop-failure-characterisation and ar-run-masa-offlocus-two-site-reduction, three runs. So the premise of the freeze, that a question built on row (LB) cannot be a residue, is TRUE OF THE RECTANGLE ONLY: row (LB) identity, criterion, formula and census are a year-old re-derivation. NOT DECIDED by any of them: the MODULUS AT THE TRUE MAXIMISER inside the region. WHAT THIS RUN DID ESTABLISH EXACTLY: by the a<->b symmetry the maximum of F is attained at a = b = n, so it is the maximum of G(n) = 4 n_x^2 n_y^2 + 2(beta n_x + alpha n_z)^2 on the unit sphere; on the boundary p^2+q^2 = 1 one has G = 2(beta p + alpha q)^2 <= 2 sigma BY AN IDENTITY, 2(alpha^2+beta^2)(p^2+q^2) - 2(beta p + alpha q)^2 = 2(alpha p - beta q)^2, with equality EXACTLY at the field point; so any maximum strictly above 2 sigma is an INTERIOR critical point, and the interior stationarity system reduces to a single CUBIC in u = p^2 -- for (alpha,beta) = (1/2,1) it is 128u^3 - 128u^2 + 26u - 1. At each of the four declared data the critical point is isolated to a rational interval of width 10^-18 by exact root isolation and its value is CERTIFIED to exceed 2 sigma (2.5504 > 5/2, 2.31866 > 221/100, 2.37910 > 461/200, 2.48425 > 481/200), reproducing the older census ratio 2/81 from the definitions. Hence the field point is NOT a maximiser there and THE MAXIMISER IS ISOLATED: the pure-coupling mechanism that forces c* = 0 through a positive-dimensional maximiser set DOES NOT APPLY inside the obstruction. WHAT DECIDES THE REST, NAMED AND NOT CERTIFIED: by row (LI) the drop IS the non-degeneracy condition, so c* > 0 at the isolated maximiser iff the second variation there is negative definite modulo the displacement direction -- a 4x4 pencil on the tangent space of S^2 x S^2 whose entries are rational functions of the degree-3 algebraic coordinate; reducing those signs modulo the cubic is NOT done here. CONTROLS recomputed: f1 and f2 with their meeting point (1/sqrt2,1/sqrt2); the 81-data census 79/2; the field-point ratios sigma - S = -7/20 at (1/2,1) and -1/2 at (1/2,1/2), BOTH NEGATIVE and NEITHER a certificate of drop failure, since c* lives at a maximiser and the maximiser there is an interior point strictly above 2 sigma; and min_i rho_i > 0 with the two-data statement of row (FQ). BOUNDARY: the declared box is FOUR rational data inside alpha in (9/20,1/2), beta in (19/20,1); the obstruction has positive measure, so deciding data does not decide it in general; the isolation is per datum; no modulus is claimed; distance row 1 is NOT moved by this run and the reason is recorded; thm:generic stays conditional on (RH); the note is NOT edited.
- the criterion discharged by: C1, C2, C3, C4, C5 (symbolic scope; note that the engine verdict on these claims is SOLVED while the freeze clause is undelivered)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C5 frozen; G3 artifacts/out/DCO.json; G4 ar verify verified=5 failed=0 open=0; G5 review/REVIEW.md (re-set after returning to REVIEW: the roles must be dispatched IN the phase that asks for them); G6 C1-C5; G7 ar anchor --met

## What the run established

Deliverable (0) SPLIT: the obstruction is identified by three year-old runs (cite them, do not re-derive), while the decision inside it is open; and inside the obstruction the maximiser is an ISOLATED ALGEBRAIC point given by a cubic in u = p squared with a certified value above 2 sigma, so the flat-circle mechanism does not apply. Deliverable (1) NOT delivered: the conjunct stays open, no modulus is claimed, hence the PARTIAL terminal
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
