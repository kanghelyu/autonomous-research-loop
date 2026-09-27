# Run 2027-03-26-masa-klaws-k7

| | |
|---|---|
| opened | 2026-09-25T01:31:03+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-klocal-k7-structural` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T01:39:42+08:00 |

## The question, verbatim

> The K-ladder's two laws were confirmed at K = 6 by exact census (row (FE), run ar-run-masa-klocal-k6) and at K = 7 by brute force in a later run, and the note's row (FJ) gives the K = 6 closed forms BY STRUCTURE: the margin test coef = 1 and m = 1, and the multi-point condition that exactly K-1 components of the direction tuple lie on the field axis, whence the count. Question: push the structural characterisation to K = 7 and K = 8 without brute force -- derive the two counts from the structure alone (the tie-set description and the margin test as a function of (coef, m)), state the exact integers, and check them against the brute-force values where those exist (K = 7). Report the exact datum-level description of the multi-point set at K = 7 and K = 8, the count, and whether the per-K multi-point count follows a law (arithmetic, geometric, or neither) -- the campaign has already refuted monotonicity once in a neighbouring ladder (row (FI): per-|E| minimum not monotone), so a non-law is a legitimate answer and must be stated with its exact sequence. Deliverable: the structural derivation, the exact counts at K = 7 and K = 8, the agreement check at K = 7, and the sequence's law or its refutation.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: both K-ladder counts derived from the structure of F and computed exactly at K = 7 and K = 8 (42/48 and 6561/19683), with the K = 7 pair reproduced by this run own literal vertex enumeration (histogram 1:26202, 2:42) and by the independent brute force of run 2027-03-09-masa-klocal-k-laws
- the criterion discharged by: Y1, Y2, Y3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 Y1,Y2,Y3 frozen; G3 artifacts/out/KLAWSK78.json; G4 ar verify verified=3 failed=0 open=0; G5 review/REVIEW.md; G6 Y1,Y2,Y3; G7 ar anchor --met

## What the run established

On the declared one-term K-ladder box the two counts are structural: 6K multi-maximiser data (42 at K = 7, 48 at K = 8; tie-set {sigma^K, a}, multiplicity exactly 2) and 3^(K+1) non-positive-margin data (6561 at K = 7, 19683 at K = 8); both per-K sequences are laws (arithmetic step 6, geometric ratio 3) with no exceptional small K.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
