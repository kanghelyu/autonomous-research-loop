# Run 2027-08-06-masa-fielded-critical

| | |
|---|---|
| opened | 2026-09-25T11:43:58+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-fielded-critical-set` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-09-25T11:50:53+08:00 |

## The question, verbatim

> FROZEN QUESTION — fielded-critical-set
id: 2027-08-06-masa-fielded-critical
Lane: symbolic (frozen 2026-09-25 15:25, 15H WAVE 17).
Source: residue of run 2027-07-04-masa-fielded-at-lambda (note row (KG)), its undelivered freeze clause (a).

WHY: row (KG) is PARTIAL in the ledger because freeze clause (a) -- the EXACT per-datum fielded counts at
lambda^2 in {1/4, 1/2, 1} -- was undelivered. It DID supply the two datums that move the counts (M = I
vanishing field-free yet giving 2 at lambda^2 = 1/2; and M_a = e1 e2^T against M_b = e1 e3^T sharing
M M^T = diag(1,0,0) with maxima 1 and 3/2), which is the shape of the critical set but not the set.

DELIVERABLES:
(1) The exact fielded counts at lambda^2 in {1/4, 1/2, 1}, per datum or per class, with the counting rule
    stated -- or the exact obstruction.
(2) The critical set: EVERY datum whose fielded verdict differs from its field-free verdict, named exactly.
(3) MANDATORY CONTROLS: reproduce 19683 = 1+338+7536+11808; c* = 0 at 1441 = 1+0+480+960 and positive 18242;
    the M0 slice F_max = max(1, 2 lambda^2) with c* = max(0, lambda^2 - 1/2) switching at lambda^2 = 1/2; and
    the two moving datums above.

HONEST BOUNDARY: a declared box and three declared field strengths; if the exact counts cannot be certified,
say so and give the certified BOUND instead of a numeric guess; report min_i rho_i <= 0 never as a failure of
the drop.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **PARTIAL**
- terminal reason: the engine reports SOLVED on all five claims (verified=5 failed=0) and every mandatory control reproduces, but the freeze's clause (a) -- the general per-datum fielded counts at lambda^2 in {1/4,1/2,1} -- is UNDELIVERED and named as its exact obstruction (the global maximiser of F on P^2 x P^2 and the sign of its second variation), which is the freeze's own permitted alternative; the run therefore records PARTIAL, exactly as row (KG) did
- the criterion discharged by: C1,C2,C3,C4,C5 (symbolic scope); clause (a) named as the exact obstruction
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C5 frozen; G3 artifacts/out/FCS.json; G4 ar verify 5/5; G5 review/REVIEW.md; G6 C1-C5; G7 ar anchor --met

## What the run established

the field-free critical set is characterised exactly as sigma_1 = sigma_2, reproducing 1441 = 1+0+480+960 against 18242 with the discriminant predicate 2259 and 40 classes; the M0 slice, the two moving datums and M = I reproduce exactly; the general fielded counts remain the named residue
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
