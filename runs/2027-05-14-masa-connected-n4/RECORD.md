# Run 2027-05-14-masa-connected-n4

| | |
|---|---|
| opened | 2026-09-25T06:13:24+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-connected-four-site-case` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T06:17:00+08:00 |

## The question, verbatim

> FROZEN QUESTION — connected-four-site-case
id: 2027-05-14-masa-connected-n4
Lane: symbolic (kernel only if a Lean identity is reachable; declare which).

WHY: Run `2027-04-15-masa-adversary-offlocus-n4` declared the campaign's first four-site box and found
140 of 192 drop-failure witnesses, but the box is DECOUPLED BY DECLARATION (J_13 = J_14 = J_23 = J_24 = 0),
so every witness is a LIFT of a block witness and the product identity c* = min_k c*_k FAILS in the
connected case. The connected four-site case is the run's own named residual, not a new invention here.

DELIVERABLES:
(1) On a declared CONNECTED four-site box (at least one of J_13, J_14, J_23, J_24 non-zero), decide
    exactly whether drop-failure witnesses still exist, with the exact counts over the box.
(2) Decide where the product identity c* = min_k c*_k fails, and give the exact datum witnessing the
    failure (not merely that it must fail structurally).
(3) MANDATORY CONTROLS: the decoupled box's 192 = 140 + 52 reproduced as the J_off = 0 slice; the
    two-site M0 witness of row (FQ).
HONEST BOUNDARY: a box statement is a box statement; if the connected case is decidable only on a
sub-box, name the sub-box and the excluded directions.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 4 claims verified at symbolic scope: the connected four-site box has witnesses at all 64 data and the product identity is decided as value-protected, structure-failing
- the criterion discharged by: N1,N2,N3,N4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 N1-N4 frozen; G3 artifacts/out/CONNECTED_N4.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 N1-N4; G7 ar anchor --met

## What the run established

Connected four-site path box (J_12=l1M0, J_23=l2M0, J_34=l3M0, 64 data): the plateau circle (a,sx a,a,sx a) gives F=(l1+l2+l3)^2 constant, so c*=0 at all 64 data (displacement 64/25, ratio 0); the product identity holds in value but fails in structure
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
