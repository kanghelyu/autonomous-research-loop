# Run 2027-08-03-masa-oriented-recount

| | |
|---|---|
| opened | 2026-09-25T11:04:21+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-oriented-census-recount` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T11:15:40+08:00 |

## The question, verbatim

> FROZEN QUESTION — oriented-census-recount
id: 2027-08-03-masa-oriented-recount
Lane: symbolic (frozen 2026-09-25 15:25, 15H WAVE 17).
Source: residue of run 2027-07-27-masa-audited-repair (note row (KI)).

WHY: row (KI) showed both canonicalisations discard the ray's ORIENTATION while both docstrings specify
W(M') = lambda W(M), lambda > 0 -- so EVERY published count of that cross-field census is the UNORIENTED one
and exactly half the oriented one (1204/1204 vs 2408/2408; 2376/2304 vs 4752/4608). The note still carries
several of those unoriented numerals, and only (JI)'s flag has been upgraded.

DELIVERABLES:
(1) Recount the whole census under the ORIENTED convention, and list every numeral of the note that changes,
    by row letter, with both values.
(2) Say exactly which rows may keep their numerals unchanged and why.
(3) MANDATORY CONTROLS: reproduce 1204/1204 and 2408/2408 on the rank-3 sub-box; 2376/2304 and 4752/4608 on S;
    the audited 337/328 and 594/519; and the audited S's NON-doubling 1173/1035 with its zero-ray fallback.

HONEST BOUNDARY: a recount under a declared convention, not a new theorem; do NOT edit the note -- report to
the orchestrator; report min_i rho_i <= 0 never as a failure of the drop.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the oriented recount reproduces every mandatory control and reports the oriented counts: the corrected cross-field census doubles exactly on R3Q (1204/1204 to 2408/2408) and on S (2376/2304 to 4752/4608), the audited R3Q doubles exactly (337/328 to 674/656), and the audited S does NOT (594/519 to 1173/1035, deficit 15/3) because its zero ray stops separating M from -M on 504 data
- the criterion discharged by: C1, C2, C3, C4, C5, C6, C7 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C7 frozen; G3 artifacts/out/ORC.json; G4 ar verify 7/7; G5 review/REVIEW.md; G6 C1,C2,C3,C4,C5,C6,C7; G7 ar anchor --met

## What the run established

the published cross-field census is the UNORIENTED count; the oriented counts are 2408/2408 and 4752/4608 (corrected) and the audited S does not double (1173/1035), and the note rows carrying the unoriented numerals are named by letter
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
