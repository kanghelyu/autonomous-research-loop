# Run 2026-12-01-masa-multicoupling-ladder

| | |
|---|---|
| opened | 2026-09-24T14:11:17+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-multicoupling-ladder` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T14:14:36+08:00 |

## The question, verbatim

> Widen the ladder: for the two-site system with a general coupling, does the per-site domination of `2026-11-23-masa-twosite-general-coupling` survive at `n = 3` sites with two independent general couplings `J_12`, `J_23` (a path) and arbitrary local fields, with the same modulus construction `ρ_i = γ_i − Σ_{e∋i} κ_e`, and what is the exact locus of `min_i ρ_i ≤ 0` there?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertion(s) passed every verification channel: the two-edge assembly and the per-edge charging step kernel-carried, and an exhaustive exact-integer enumeration of the declared family with the structural channels passing and the site-one gap closed form independently recomputed
- the criterion discharged by: D1, D2 (kernel scope), D3 (finite scope); the per-edge construction, the gap's closed form and the obstruction to the strict form of H* are cited from 2026-11-23-masa-twosite-general-coupling-b
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 D1,D2,D3 frozen (re-frozen at VERIFY, see ISSUE-4); G3 artifacts/out/LADDER.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 D1,D2,D3; G7 ar anchor --met

## What the run established

On the three-site path with two independent couplings the per-site domination survives the widening with the same edge-by-edge charging, and the ladder's new content is the middle site: its margin carries the SUM of its two incident coupling scales, so it fails in 89775 of the 112500 declared data against 64500 for each end, and in 13159 data it fails while both ends are safe. All declared data are certified unique maximisers, the exact locus is the cleared triple A^2 <= (2 sqrt2 -1) p1^2, B^2 <= (2 sqrt2 -1)(p1^2+q1^2), C^2 <= (2 sqrt2 -1) q1^2, every sign is an integer comparison, and the drop side is reported as what was checked: the largest rational pool constant is positive at every inspected datum and the naive margin is violated 360 times, so the coupling correction is load-bearing.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
