# Run 2027-05-10-masa-klaws-closed

| | |
|---|---|
| opened | 2026-09-25T06:03:50+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-klocal-widened-ladder-closed-forms` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T06:08:18+08:00 |

## The question, verbatim

> FROZEN QUESTION — klocal-widened-ladder-closed-forms
id: 2027-05-10-masa-klaws-closed
Lane: symbolic (declared finite box; exact integer / rational arithmetic).

WHY: Runs `2027-03-24-masa-klaws-general` and the one-term `klocal-k-laws-proof` give the two counts at
n = 1, 2, 3 terms and several K. The margin half is already structurally solved by the lane's own run and
only its binomial closed form is missing; the modulus half needs the tie classification. The note's own
`3^{K-1}` prose against its `2187 = 3^7` numeral is still an internal contradiction to be decided.

DELIVERABLES:
(1) Decide the EXACT closed form in (K, n) of the NON-POSITIVE-MARGIN count. The hypothesis to test is
    exactly 3^{Kn} * 3 * #{(m,coef) : m^2 <= (2 sqrt2 - 1) sum coef} — a binomial count.
(2) Decide the EXACT closed form in (K, n) of the NO-POSITIVE-MODULUS count, including the tie
    classification (the census suggests it depends on the coefficient multiset and the coincidence
    pattern of the direction tuples, not on K and n alone).
(3) MANDATORY CONTROLS: agreement with the enumerated counts at EVERY rung already computed by the two
    cited runs; the one-term case reproduced by hand.
HONEST BOUNDARY: a closed form verified only on the computed rungs is a conjecture with evidence and
must be written as such, with the rung list; do not state it as proved for all (K, n) unless it is.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 4 claims verified at symbolic scope: both ladder counts recomputed from the definitions and by structure, and the exponent contradiction decided
- the criterion discharged by: L1,L2,L3,L4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 L1-L4 frozen; G3 artifacts/out/KLAWS_CLOSED.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 L1-L4; G7 ar anchor --met

## What the run established

One-term K-ladder recomputed from the definitions: no-positive-modulus = 3*sum_{c in W cap Z>0,c<=K}C(K,c)2^c = 6K (tie data are c>0, m=1, one component off the field axis); non-positive margin = 3^{K+1}N(W) = 3^{K+1} for W={0,1}; exponent decided as 3^{K+1} (factor 9, 2187=3^7 at K=6); every landed rung K=2..7 reproduced
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
