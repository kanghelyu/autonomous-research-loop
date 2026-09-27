# Run 2027-05-17-masa-kn-closed

| | |
|---|---|
| opened | 2026-09-25T06:26:39+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-klocal-general-kn-closed-form` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T06:33:11+08:00 |

## The question, verbatim

> FROZEN QUESTION — klocal-general-kn-closed-form
id: 2027-05-17-masa-kn-closed
Lane: symbolic (declared finite box; exact integer / rational arithmetic).

WHY: Row (HM) recomputed the K-ladder's two laws from the definitions at n = 1 (one-term box) and wrote the
general (K,n) form as a CONJECTURE WITH EVIDENCE at the enumerated rungs. The window's exponent item is
decided (3^{K+1}, factor 9); the general (K,n) closed form is the residue (HM) itself names.

DELIVERABLES:
(1) Prove or REFUTE the general (K,n) closed form for the no-positive-modulus count, including the tie
    classification in (K,n) (the frozen text's hypothesis is 3^{Kn} * 3 * #{(m,coef) : m^2 <= (2 sqrt2 - 1) coef}).
(2) Decide that closed form for general n, or name the exact obstruction (a datum whose tie pattern is not
    described by any (K,n) formula) with its counts.
(3) MANDATORY CONTROLS: every enumerated rung reproduced (12,18,24,30,36,42 and 27,81,243,729,2187,6561);
    the K = 1 hand case 36 / 6 / 9; the n = 1 admissible set being the single pair (1,1).
HONEST BOUNDARY: a closed form verified only on computed rungs is a conjecture with evidence and must be
written as such, with the rung list; do not state it as proved for all (K,n) unless it is.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the frozen (K,n) hypothesis is confirmed as the margin law 3^(Kn+1) N_n at every declared rung, and the no-positive-modulus count is shown not to extend 6K, with the multiplicity-3 obstruction named exactly
- the criterion discharged by: W1, W2, W3, W4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 W1,W2,W3,W4 frozen; G3 artifacts/out/KN_LADDER.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 W1,W2,W3,W4; G7 ar anchor --met

## What the run established

the frozen (K,n) hypothesis closes the MARGIN count: 3^(Kn+1) N_n with N_n = 1,3,8,20 for n=1..4, confirmed at every declared rung; the no-positive-modulus count does not extend 6K (n=2: 42,360,1818,7584; n=3: 234,8028,137382) and the obstruction is a tie of multiplicity 3
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
