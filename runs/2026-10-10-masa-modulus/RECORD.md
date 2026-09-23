# Run 2026-10-10-masa-modulus

| | |
|---|---|
| opened | 2026-09-23T08:17:57+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-modulus` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-23T08:17:57+08:00 |

## The question, verbatim

> For the graph model of the note's arbitrary-graph theorem --- V = sum_{(ij) in E} J_ij sigma_z^(i) sigma_z^(j) + sum_i h_i sigma_x^(i), with reduced functional F = sum_{(ij)} J_ij^2 z_i^2 z_j^2 + sum_i h_i^2 x_i^2 read in the per-site variables x_i^2 + z_i^2 <= 1 and vertex functional W(S) = sum_{(ij), i,j in S} J_ij^2 - sum_{i in S} h_i^2 --- make the drop modulus at the vertex point EXPLICIT, replacing the compactness argument that run 2026-10-08-masa-rh-graph used to obtain it: (M1) a multilinear-to-vertex bound whose ceiling is a parameter, so that a face of the cube can be given a strictly smaller ceiling; (M2) the face ceiling for a site of the vertex maximiser S, where the face with no z-mass at that site has no vertex of S in it and its ceiling is the full ceiling minus the vertex gap; (M3) the face ceiling for a site outside S, where removing that site's field from the cube function drops the ceiling by the vertex gap, because a zero-one point of the face either contains the site, and so is not S, or omits it and so misses its field; (M4) the sharpness ceiling: any admissible modulus is bounded by the smallest ratio of a vertex gap to the size of the symmetric difference, evaluated at the vertex point of another set; (M5) the modulus at a site of S --- the drop at the vertex point is at least the vertex gap times the tangential displacement at that site. Boundary: the model is the graph model (rank-one zz couplings plus transverse fields), not a general two-local V; M5 is proved at a site of S, and for a site outside S the peeling runs in the x-coordinate whose displaced face is not inside the cube, so the general statement drop >= c0 * total displacement is NOT claimed here even though the numeric channel finds it true; nothing is claimed about the classification of the exceptional set or about necessity of the regime.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 5 assertion(s) passed every verification channel
- the criterion discharged by: claims M1,M2,M3,M4,M5
- gates and the evidence cited for each: G0-G6 true; G7 derived (anchor discharged)

## What the run established

The drop modulus at the vertex point of the graph model is made EXPLICIT: M1 is the multilinear-to-vertex bound with a PARAMETER ceiling; M2 and M3 are its two face versions, where the ceiling drops by exactly the vertex gap (a site of the maximiser, and a site outside it with its field removed); M4 is the sharpness ceiling on any modulus; M5 is the modulus at a site of the maximiser. No compactness, no feasible-set minimisation. The run's honest boundary: the general statement drop >= c0 * total displacement is TRUE on all 115 sampled instances (worst ratio 1.0000007) and is NOT proved, because at a site outside the maximiser the peeling's aligned face leaves the cube; recorded as the run's principal negative finding.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
