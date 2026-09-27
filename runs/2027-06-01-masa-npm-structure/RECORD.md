# Run 2027-06-01-masa-npm-structure

| | |
|---|---|
| opened | 2026-09-25T06:53:32+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-npm-sequence-structure` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T07:04:58+08:00 |

## The question, verbatim

> FROZEN QUESTION — npm-sequence-structure
id: 2027-06-01-masa-npm-structure
Lane: symbolic (declared finite ladders; exact integer arithmetic).

WHY: Row (HW) proved the margin law 3^{Kn+1} N_n on the declared (K,n) box (N_n = 1,3,8,20 for n = 1..4) and
proved that the no-positive-modulus count does NOT extend (HM)'s 6K, with the exact obstruction at
K = 1, n = 2 (multiplicity 3). Its own residue is the structure of those counts: the N_n sequence and the npm
census are the new objects for later (K,n) work.

DELIVERABLES:
(1) Decide the structure of N_n: is 1,3,8,20 a named sequence (its recurrence, generating function or closed
    form), and does it continue to n = 5 at the next declared rung?
(2) Decide the structure of the multiplicity: the exact multiplicity law of the tie data in (K,n) -- explain
    the value 3 at K = 1, n = 2 and give the general multiplicity as a function of (K,n,c,d) or name the exact
    obstruction with its datum.
(3) MANDATORY CONTROLS: (HW)'s rungs reproduced (npm(K,1) = 6,12,18,24,30; npm(K,2) = 42,360,1818,7584;
    npm(K,3) = 234,8028,137382; N_n = 1,3,8,20); (HM)'s n = 1 case 6K and 3^{K+1}; the K = 1 hand case 36/6/9.
HONEST BOUNDARY: a formula fitted to rungs is a conjecture with evidence and must be written as such, with the
rung list; do not state it as proved for all (K,n) unless it is; min_i rho_i <= 0 is never a drop failure.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: both residues of row (HW) are decided: N_n is the derived closed form 2^(n+1) - n(n+1)/2 - 2 from the exact admissibility thresholds, and the multiplicity is the attaining count among sigma^K and the active direction tuples, with the named signature obstruction
- the criterion discharged by: S1, S2, S3, S4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 S1,S2,S3,S4 frozen; G3 artifacts/out/NPM.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 S1,S2,S3,S4; G7 ar anchor --met

## What the run established

N_n = 2^(n+1) - n(n+1)/2 - 2 (1,3,8,20,47,105,226,474 for n=1..8) is DERIVED from the exact thresholds C>=1 for m=1 and C>=3 for m=2; the maximiser set of a tie datum is exactly the attaining subset of {sigma^K} u {distinct active d_i}, so the multiplicity is that attaining count (values 2..5 on the ladder); and the multiplicity is NOT a function of (K,n,C,m,#active), the obstruction being the signature (2,2,2,1,2) with multiplicities {2,3}
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
