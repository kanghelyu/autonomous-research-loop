# Run 2027-04-26-masa-dichotomy-n3

| | |
|---|---|
| opened | 2026-09-25T02:26:46+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-offlocus-dichotomy-n3` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T02:31:55+08:00 |

## The question, verbatim

> On two-site pure couplings the campaign has a dichotomy, at symbolic and now at kernel grade: a positive drop modulus exists exactly when sigma_1 > sigma_2, and then it equals (sigma_1^2 - sigma_2^2)/2 (rows (FT), (GA), and the kernel theorem of (GM) on the diagonal class); rows (GO) and (GP) then showed that the failure locus is the repeated-top-singular-value variety {sigma_1 = sigma_2}, which is why "off the rank-one locus" splits into isolated (generic) / bisector (degenerate) / rank-one locus (always degenerate). Question: DOES THE DICHOTOMY SURVIVE THREE SITES? Declare the box explicitly -- three sites, each with its own coupling term, beginning with one three-site term of the declared kind and then with a declared per-pair coupling set -- and decide, per datum, whether a positive modulus exists at some maximiser and its exact value. Report the per-datum verdicts as a machine-readable table, the exact counts stratified by (coupling rank, multiplicity pattern of the top singular value, maximiser-set dimension), and NAME the first datum at which the two-site law fails, if there is one, with both of its moduli. Mandatory controls: the two-site dichotomy must be reproduced as the restriction to two active sites; the rank-one class must reproduce the campaign's positive result (c* = t/2); and a three-site analogue of the M0 shape, if the box contains one, must give c* = 0 with a positive-dimensional maximiser set. A REFUTATION -- the dichotomy failing at three sites, with an exact datum and both exact moduli -- is as complete as a confirmation and must carry the datum. Deliverable: the declared box, the per-datum table, the exact counts, the first-departing datum or an explicit statement that there is none in the box, and the three controls.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the two-site dichotomy is tested at three sites on a declared chain box: the continuous maximum is max_q(a_q^2+b_q^2) (derived), the discrete modulus vanishes exactly at the 294 multi-attaining data and is positive at the other 435 with the law c*_disc = 0 iff multi-attaining, the naive extension departs first at a=(0,1,2) b=(0,2,1) with 0 against 3/2, and since c*_cont <= c*_disc the 294 are confirmed drop failures; the modulus convention is filed as a question-layer ISSUE
- the criterion discharged by: N1, N2, N3 (symbolic scope; PARTIAL on the continuous moduli)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 N1,N2,N3 frozen; G3 artifacts/out/DICHOTOMY_N3.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 N1,N2,N3; G7 ar anchor --met

## What the run established

Three-site test of the two-site drop dichotomy: exact discrete census 729 = 294 + 435 with the law zero iff multi-attaining, the first departure named with both moduli, the M0 and free-site controls, and the discrete/continuous convention issue filed.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
