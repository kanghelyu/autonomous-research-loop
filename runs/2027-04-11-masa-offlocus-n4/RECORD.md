# Run 2027-04-11-masa-offlocus-n4

| | |
|---|---|
| opened | 2026-09-25T02:24:55+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-offlocus-drop-n4-site` |
| status | closed |
| terminal state | **EXHAUSTED** |
| closed | 2026-09-25T06:25:35+08:00 |

## The question, verbatim

> The off-locus drop has been examined at two sites (row (FG), run ar-run-masa-oprh-drop-conjunct-named). Question: does the off-locus structure survive at n = 4 sites -- i.e. with two extra sites carrying fields, on a declared box? Take the campaign's exact off-locus datum M0 = [[0,1,0],[1,0,0],[0,0,0]] on the pair (1,2) and a declared field pattern on sites 3 and 4 (begin with zero fields, then uniform axis-aligned fields of declared magnitude), decide for every datum of the declared box whether the drop conjunct holds at the maximiser with a positive modulus, and compare against the n = 2 verdict: does adding sites make the drop easier, harder, or leave it unchanged? Give the exact maximal modulus at every datum and the maximiser set, and state whether the n = 2 modulus is reproduced as a specialisation when the extra fields are switched off (a control that must hold). Report the exact counts, the box, and the tie rule. Deliverable: the n = 4 box, per-datum exact moduli, the maximiser sets, the n = 2 control's reproduction, and the comparison verdict.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **EXHAUSTED**
- terminal reason: wall-clock budget exhausted (240.44m): the run stalled at 02:26 after a host crash with the artifact and all three claims complete; on resume the CE-channel teeth schema was repaired and the battery re-verified 3/3 with every gate G0-G7 closed
- the criterion discharged by: W1,W2,W3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 W1,W2,W3 frozen; G3 artifacts/out/N4SITE.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 W1,W2,W3; G7 ar anchor --met

## What the run established

n=4 off-locus box: c*=0 at every declared datum by the (1,2) family displacement; the n=2 control is reproduced; adding field-carrying sites leaves the n=2 verdict UNCHANGED
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
