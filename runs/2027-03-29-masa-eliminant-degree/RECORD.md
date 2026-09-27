# Run 2027-03-29-masa-eliminant-degree

| | |
|---|---|
| opened | 2026-09-25T00:39:53+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-eliminant-degree-general-coupling` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T00:47:56+08:00 |

## The question, verbatim

> On the zz slice of the certified graph family the eliminant is degree ONE in the coupling (this is exactly the correction row (BO) exists to record), and the general two-body coupling's eliminant degree is the concrete open object of the thinness half (DISTANCE-TO-GOAL-2026-09-24.md item 2). Question: compute the eliminant's degree for a general traceless two-body coupling on a declared box. Set up the elimination explicitly (which polynomial system is eliminated, over which ring, with which resultant or Groebner basis, and with which ordering), produce the eliminant, and state its degree -- or refute any proposed degree by exhibiting two declared data whose eliminants have different degrees, with both eliminants. The degree must be checked against the known slice value (degree one) as a specialisation, and against the campaign's degeneracy polynomial P = 12 b^2 - 25 a b - 12 a^2 where the two objects coincide. Report the exact degree, the leading coefficient's factorisation, and the declared box. A negative answer (there is no single degree; the degree is a function of the datum) is a complete delivery and must carry the exact function or the two witnesses. Deliverable: the elimination setup, the eliminant, its exact degree or its two-degree refutation, and the slice specialisation check.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the elimination is explicit (resultant with its sign plus a principal Groebner elimination), the eliminant is monic of degree 3 in gamma^2 and of total degree 12 in the entries via an identity on the leading form, and the two-degree refutation is delivered: degree 6 in J on the rank-one zz slice and degree 8 against 12 along two declared scaling rays
- the criterion discharged by: D1, D2, D3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 D1,D2,D3 frozen; G3 artifacts/out/ELIMINANT_DEGREE.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 D1,D2,D3; G7 ar anchor --met

## What the run established

Makes the elimination for a general traceless two-body coupling explicit and decides the degree: 3 in gamma^2, 12 in the entries as an identity, 6 in J on the rank-one zz slice, 8 against 12 along declared rays, and the degree-one object is the stationarity polynomial not the eliminant.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
