# Run 2027-07-23-masa-axisgrid-rest

| | |
|---|---|
| opened | 2026-09-25T10:06:49+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-axisgrid-remaining-claims` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T10:11:46+08:00 |

## The question, verbatim

> FROZEN QUESTION — axisgrid-remaining-claims
id: 2027-07-23-masa-axisgrid-rest
Lane: symbolic (frozen 2026-09-25 12:35, 15H WAVE 15).
Source: residue of run 2027-07-17-masa-rescreen (note row (JS)).

WHY: row (JS) repaired the at-risk records, including S1 of ar-run-masa-pair-locus-finer-axis-grid, but noted
that that run ALSO carries S2, S3 and S4 NEVER DECIDED -- so repairing S1 does not close it, and its terminal
cannot be rewritten after the freeze. The three undecided claims are the question.

DELIVERABLES:
(1) Decide S2, S3 and S4 of that run FROM ITS OWN CLAIM STATEMENTS, or state exactly why each is not decidable
    from its recorded artefacts -- "not decidable from the record" is an acceptable verdict for any of them.
(2) For each claim that IS true, give the repaired sympy block (every identifier of sympy.lhs/rhs listed in
    sympy.free; params/columns names repeated there) and show BOTH channels passing.
(3) MANDATORY CONTROLS: reproduce S1's repaired form passing both channels, and the three duplicated records
    of S1 in that run (the ISSUE-1 duplication).

HONEST BOUNDARY: the deliverable is the STATUS of three named claims, not a re-registration -- the run's
terminal stays as recorded and the orchestrator owns any note change; never turn a parse artefact into a
mathematical verdict; report min_i rho_i <= 0 never as a failure of the drop; thm:generic stays conditional
on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the target run's six records are surveyed exactly; none of its three S1 records passes as recorded, and the repair is the free list recorded as C10 of ar-run-masa-at-risk-claim-rescreen, which passes both channels on both recorded rows; S2, S3 and S4 are each decidable from their own statements and each identity is true, so the recorded open status is bookkeeping; the target's terminal is left as recorded
- the criterion discharged by: U1, U2, U3, U4, U5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 U1-U5 frozen; G3 artifacts/out/AXGRID.json; G4 ar verify 5/5; G5 review/REVIEW.md; G6 U1-U5; G7 ar anchor --met

## What the run established

The status of S2, S3 and S4 of ar-run-masa-pair-locus-finer-axis-grid: each is decidable from its own statement and true, and the target's open status is bookkeeping. The S1 repair is the free list, recorded as C10 of ar-run-masa-at-risk-claim-rescreen; none of the target's three S1 records passes as recorded.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
