# Run 2027-08-10-masa-lean-claims

| | |
|---|---|
| opened | 2026-09-25T12:13:27+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-lean-audit-claims` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T12:16:28+08:00 |

## The question, verbatim

> FROZEN QUESTION — lean-audit-claims
id: 2027-08-10-masa-lean-claims
Lane: symbolic (frozen 2026-09-25 16:35, 15H WAVE 18).
Source: ISSUE-1 of run 2027-07-29-masa-repair-locate (note row (KK)).

WHY: row (KK) surfaced that `ar-run-masa-independent-lean-audit` is recorded PARTIAL in the ledger while its
own run.json has terminal null and phase PAPER, with claims A1--A4 OPEN and EMPTY CHANNELS -- never run through
the battery at all -- and they are the second-largest block of the 18 unrepaired targets. Four claims exist on
disk that no verification channel has ever touched. That is the one thing this campaign's apparatus exists to
prevent, and it is still true.

DELIVERABLES:
(1) Read A1--A4 from that run's own claim records and decide each: TRUE, FALSE, or not decidable -- re-deriving
    the mathematics from the claim's statement, NOT by running the original's channels.
(2) For each that is TRUE, give the repaired sympy block (every identifier of sympy.lhs/rhs listed in
    sympy.free; params/columns names repeated there) and show BOTH channels passing.
(3) MANDATORY CONTROLS: reproduce row (KK)'s sweep numerals that touch this run (25 targets, 18 unrepaired, and
    this run's contribution to them); and reproduce the ledger-vs-run.json mismatch itself (ledger PARTIAL,
    run.json terminal null, phase PAPER).

HONEST BOUNDARY: the deliverable is the STATUS of four named claims; "not decidable from the record" is an
acceptable verdict for any of them; do NOT edit the note or the ledger -- report to the orchestrator.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the artifact decides each of A1-A4 from its own statement by this run own text scans: A2 TRUE (0 statement mismatches over the 11 audited claims), A3 TRUE (0 coincident declaration pairs over the 8 and 6 declarations, with the 2 named specialisation pairs verified unequal), A4 TRUE (exactly 1 discrepancy, at S1), and A1 recorded NOT DECIDABLE FROM THE RECORD with its reason (its evidence is a compile, not a numeral); the ledger-vs-run.json mismatch reproduces (last terminal PARTIAL vs terminal null, phase PAPER, G7 unmet)
- the criterion discharged by: C1,C2,C3,C4,C5,C6 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C6 frozen; G3 artifacts/out/LAC.json; G4 ar verify 6/6; G5 review/REVIEW.md; G6 C1-C6; G7 ar anchor --met

## What the run established

three of the four A1-A4 claims are re-derived TRUE by independent text scans and each now carries a verified sympy block (A2 zero statement mismatches, A3 zero coincident declarations with the specialisation pairs unequal, A4 exactly one prose discrepancy at S1); A1 is recorded NOT DECIDABLE from the record because its evidence is a compile rather than a numeral and Lean compiles are the kernel lanes discipline; the ledger-vs-run.json mismatch reproduces
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
