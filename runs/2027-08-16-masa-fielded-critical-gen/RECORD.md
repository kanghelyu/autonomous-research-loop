# Run 2027-08-16-masa-fielded-critical-gen

| | |
|---|---|
| opened | 2026-09-25T12:25:20+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-fielded-critical-general-computation` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-09-25T12:27:44+08:00 |

## The question, verbatim

> FROZEN QUESTION — fielded-critical-general-computation
id: 2027-08-16-masa-fielded-critical-gen
Lane: symbolic (frozen 2026-09-25 17:45, 15H WAVE 19).
Source: the undelivered clause (a) common to rows (KG) and (KU) -- the GENERAL per-datum fielded counts at lambda^2 in {1/4,1/2,1}..

WHY: two runs of this window are PARTIAL in the ledger for the SAME missing clause: the general per-datum
fielded counts at lambda^2 in {1/4,1/2,1}. Row (KG) named it and row (KU) named its exact obstruction -- the
per-datum global maximiser of F on P^2 x P^2, inner step the top eigenvalue of (Mv)(Mv)^T + lambda^2 e_z e_z^T,
plus the sign of the second variation -- and neither delivered it. It is the single most-repeated open clause in
the campaign and it is now well specified.

DELIVERABLES:
(1) The general per-datum fielded counts at lambda^2 in {1/4,1/2,1}, by class or per datum, with the counting
    rule stated -- or the exact obstruction where an individual datum resists.
(2) The critical set: EVERY datum whose fielded verdict differs from its field-free verdict, named exactly, and
    its count.
(3) Check the rule of quotation row (KU) states: that no fielded numeral may be quoted without its lambda^2.
(4) MANDATORY CONTROLS: 19683 = 1+338+7536+11808; c*(M,0) = 0 iff sigma_1 = sigma_2 with 1441 = 1+0+480+960
    against 18242; the M0 slice max(1,2 lambda^2) switching at lambda^2 = 1/2; and M_a/M_b sharing
    diag(1,0,0) with maxima 1 and 3/2.

HONEST BOUNDARY: a declared box and three declared field strengths; if the exact counts cannot be certified,
give the certified BOUND instead of a numeric guess; report min_i rho_i <= 0 never as a failure of the drop.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **PARTIAL**
- terminal reason: the engine reports SOLVED on all five claims (verified=5 failed=0), but the freeze's clause (1) -- the general per-datum fielded COUNTS at lambda^2 in {1/4,1/2,1} -- is undelivered: they need, per datum, the global maximiser of F on P^2 x P^2. What IS delivered is the exact obstruction made actionable (the inner maximisation as an exact Rayleigh quotient of A^T A with the exact simplicity criterion NOT(|Mv|^2=lambda^2 and (Mv)_3=0), verified on 38 declared triples), a certified bound F <= sigma_1^2 + 2 lambda^2 verified on 54 declared pairs, the field-free critical set exactly (1441 = 1+0+480+960 against 18242), row (KU) rule of quotation checked, and all four controls -- so the ledger records PARTIAL for the same clause as rows (KG)/(KU), honestly, a third time
- the criterion discharged by: C1,C2,C3,C4,C5 (symbolic scope); clause (1) named as the exact obstruction plus criterion plus bound
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C5 frozen; G3 artifacts/out/FCG.json; G4 ar verify 5/5; G5 review/REVIEW.md; G6 C1-C5; G7 ar anchor --met

## What the run established

the campaign most-repeated open clause is advanced but not closed: its obstruction is now exact and actionable (inner step a Rayleigh quotient with an exact simplicity criterion) and carries a certified bound, while the counts stay a named residue; all four controls reproduce
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
