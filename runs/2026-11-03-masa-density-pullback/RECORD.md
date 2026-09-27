# Run 2026-11-03-masa-density-pullback

| | |
|---|---|
| opened | 2026-09-23T18:19:38+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-density-pullback` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-23T18:30:23+08:00 |

## The question, verbatim

> does the thinness/density statement about the exceptional set survive the change of coordinates from the squared data back to the interaction data -- i.e. is the preimage of a dense (respectively nowhere dense, measure-zero) set under the coordinate map (h, J) -> (h², J²) again dense (respectively nowhere dense, measure-zero) on the relevant orthant?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertion(s) passed every verification channel
- the criterion discharged by: C1 coord_homeo_transfer, C2 pullback_density_transfer, C3 pullback_interior_transfer (all kernel)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1,C2,C3 frozen; G3 artifacts/out/PULLBACK.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 C1,C2,C3; G7 ar anchor --met

## What the run established

The coordinate gap of the base run's ISSUE-2 is closed: the squaring map (h, J) |-> (h^2, J^2) is proved to be a homeomorphism of the non-negative orthant onto itself with the square root as continuous inverse (C1), the base file's density of the non-vanishing set is pulled back to the interaction data (C2), and empty interior is transferred to the preimage (C3). All three are kernel-checked in lean/round1/C1.lean with 0 errors and 0 warnings; the numeric channel artifacts/out/PULLBACK.json corroborates them in exact rational arithmetic and its load-bearing tooth shows the map is two-to-one on all of the line, which is why the orthant must be named.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
