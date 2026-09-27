# Run 2027-03-06-masa-oprh-conjunct-boundary

| | |
|---|---|
| opened | 2026-09-24T22:30:40+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-oprh-drop-conjunct-named` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T22:38:08+08:00 |

## The question, verbatim

> Row (FA) (run `ar-run-masa-opRH-assembled-statement`) names the single remaining unproved input of `(RH)` as "the drop conjunct on classes where the per-term charge is not available". Make that sentence actionable by deciding its boundary: on the factorising `K`-local class the per-term charge IS available (row (CP)'s route, row (BX)'s identity), so give the exact widest class on which the per-term charge exists --- a factorisation criterion on the interaction term, stated as a polynomial condition --- and either exhibit the exact datum just outside it together with what the drop inequality does there, or name the step at which the criterion fails. A named boundary and a named counterexample are equally complete.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the frozen question's own criterion is discharged by K1-K3 at symbolic scope: the boundary is the rank-one locus (all 2x2 minors), the datum just outside is exact, and the failing step is named
- the criterion discharged by: K1, K2, K3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 K1,K2,K3 frozen; G3 artifacts/out/CONJUNCT.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 K1,K2,K3; G7 ar anchor --met

## What the run established

the per-term charge of rows (CP)/(BX) is available exactly on the rank-one locus of the interaction coupling (all 2x2 minors vanish); just outside, the exact datum M0 = [[0,1,0],[1,0,0],[0,0,0]] has the nonzero minor -1 and the factorising-route substitute fails by 32/25; in d>=3 det=0 is not the criterion
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
