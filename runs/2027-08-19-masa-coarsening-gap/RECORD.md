# Run 2027-08-19-masa-coarsening-gap

| | |
|---|---|
| opened | 2026-09-25T12:02:27+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-key-coarsening-gap` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T12:06:36+08:00 |

## The question, verbatim

> FROZEN QUESTION — key-coarsening-gap
id: 2027-08-19-masa-coarsening-gap
Lane: symbolic (frozen 2026-09-25 17:45, 15H WAVE 19).
Source: row (KS): (d, alpha) is coarser than (tr, s), a gap of 12 classes unoriented and 24 oriented..

WHY: row (KS) found that row (JB)'s key -- the pair (d, alpha), orientation kept -- reproduces 412/290 while
row (JX)'s (tr, s, Mw) gives 436/290 oriented, and attributed the difference to (d, alpha) being COARSER, with a
gap of 12 classes unoriented and 24 oriented. That gap is a stated numeral with no certificate.

DELIVERABLES:
(1) The exact classes merged by (d, alpha) that (tr, s) separates, named by their invariants, with the count 12
    certified -- and the oriented count 24 derived from it rather than asserted.
(2) Say whether the gap is stable across the declared boxes or varies, and if it varies, give the exact data on
    which it differs.
(3) MANDATORY CONTROLS: reproduce 206/145 and 412/290 under (d, alpha); 218/145 and 436/290 under (tr, s, Mw);
    and the disc = 0 explanation for the 480 data that separate 7536 from 7056.

HONEST BOUNDARY: a declared box and two declared keys; the gap is a claim about THOSE TWO keys and not about
all keys; report min_i rho_i <= 0 never as a failure of the drop.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the artifact certifies row (KS) gap 12 as SIX groups of exactly three (tr,s) classes (listed by their shared (d,alpha) image), derives the oriented gap 24 as twelve groups of three (groups_o = 2 x groups_u and gap_o = 2 x gap_u), returns the same numerals from a separate 7536-box pass that names the 480 disc=0 data out, exhibits all 480 as keyless, and reproduces 218/436 and 206/412 with real 145/290 under both data
- the criterion discharged by: C1,C2,C3,C4,C5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C5 frozen; G3 artifacts/out/KG.json; G4 ar verify 5/5; G5 review/REVIEW.md; G6 C1-C5; G7 ar anchor --met

## What the run established

row (KS) gap 12/24 is certified and given its shape: the (d,alpha) datum merges exactly SIX groups of THREE (tr,s) classes (12 = 6 x (3-1)), the oriented gap is DERIVED as 12 groups of three (24 = 2 x 12), the gap is stable across the declared boxes 7056 and 7536, and the 480 disc=0 data that separate them are keyless
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
