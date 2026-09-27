# Run 2027-04-22-masa-drop-failure-set

| | |
|---|---|
| opened | 2026-09-25T01:59:28+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-offlocus-drop-failure-characterisation` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T02:17:10+08:00 |

## The question, verbatim

> THREE LANDED ROWS NOW BOUND THIS OBJECT AND THEIR EXACT RELATION IS UNDECIDED. Row (FQ) (run ar-run-masa-offlocus-drop-witness-modulus): at M0 = [[0,1,0],[1,0,0],[0,0,0]] with no field, c* = 0 at every maximiser (the maximiser set is exactly the circle {(a, sigma_x a)}), and with the certified field shape h = (beta,0,alpha) the drop is repaired exactly for c* > 0 iff [alpha<=beta and sigma>sqrt2 beta] or [alpha>=beta and alpha>1/sqrt2], with c* = sigma - S, S = 2beta^2/sigma or sigma/(2 alpha^2). Row (FT) (run ar-run-masa-offlocus-drop-census-rank2): on the declared PURE-COUPLING boxes the positive modulus exists exactly when sigma_1 != sigma_2 (box A 64 pass / 17 fail, box B 17762 / 1921, the rank-2 count 7536 reproducing row (FG)); rank-one control c* = sigma_1^2/2 = t/2; and BEYOND its verified claims its REVIEW.md records c* = max(0,(sigma_1^2-sigma_2^2)/2) exactly and attained, which would tighten its own enclosure sigma_1(sigma_1-sigma_2)/2 <= c* <= (sigma_1^2-sigma_2^2)/2 to an equality. Row (FU) (run ar-run-masa-offlocus-substitute-sharp): at the ASSEMBLY's object A(M,h) = sup_y [Psi_M(y)-Psi_M(u,u)]/D(u,y) with u = h/|h|, the sharp substitute is the field strength sigma = |h|^2 with closure iff S(M0) <= sigma, the closure set in (sigma_1,sigma_2) is EMPTY, and -- decisively -- THE SPECTRUM DOES NOT DECIDE CLOSURE: M0 = [[0,1,0],[1,0,0],[0,0,0]] and M1 = [[0,0,1],[0,0,0],[1,0,0]] have the same singular values (1,1,0) and the same ||M||_F^2/2 = 1, yet S(M0) is finite while S(M1) = +infinity.

Question: decide the relation of these three exactly, and CLAIM every statement you use (an unclaimed observation is not evidence). (i) In the pure-coupling case, decide whether c* = max(0,(sigma_1^2-sigma_2^2)/2) exactly and with attainment, as a claimed result -- including the maximiser's dimension, the minimising y, and the tie rule; the census's enclosure must be either tightened to that equality or refuted by an exact datum. (ii) With the certified field switched on, decide the exact closure condition on the declared box, saying explicitly which of the three inputs -- the spectrum (sigma_1,sigma_2), the alignment u^T M u, and the field strength sigma = |h|^2 -- enter it, and reproduce the same-spectrum pair M0 (closes) against M1 (does not) as a control. (iii) State the exact relation of the two objects: name the functional each statement is about (the pure-coupling modulus at a maximiser, versus the assembly's sup-ratio), and say of each pair whether one implies, contradicts, or is INDEPENDENT of the other -- an explicit verdict, not a reconciliation by prose. (iv) Close the census's own named issue by censusing the FIELD box: rerun the two declared boxes with the certified field shape switched on and report the pass/fail counts against the pure-coupling counts, so that "off the rank-one locus" and "the drop fails" are separated by counts and not only by a condition. Mandatory controls: M0 must give c* = 0 in the pure case and closure iff sigma >= S with the field; the rank-one class must give c* = sigma_1^2/2 = t/2; the same-spectrum pair must reproduce finite versus infinite. Deliverable: the claimed pure-coupling law with its attainment, the field closure condition, the exact relation of the two objects as an explicit verdict, the field census with its counts, and the three controls.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: all five claims passed every verification channel: the pure law c* = max(0,(sig1^2-sig2^2)/2) with attainment; the field closure criterion A(M,h) <= sigma with its three inputs separated; the INDEPENDENT verdict between c*_pure and A with two exact witnesses; the field census counts; and the corrected box-B pure count 18242/1441 with the witness datum MSTAR (c* = 1)
- the criterion discharged by: Y1, Y2, Y3, Y4, Y5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 Y1-Y5 frozen; G3 artifacts/out/DROPSET.json; G4 ar verify 5/5; G5 review/REVIEW.md; G6 Y1-Y5; G7 ar anchor --met

## What the run established

the pure-coupling modulus equals max(0,(sigma_1^2-sigma_2^2)/2) exactly and is attained; the field closure condition is A(M,h) <= sigma with the alignment u^T M u deciding finiteness and the spectrum deciding nothing; c*_pure and A(M,h) are INDEPENDENT; the field census gives 18948 obstruction / 735 stationary / 7 aligned in box B; and row (FT)'s box-B failure count is corrected from 1921 to 1441
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
