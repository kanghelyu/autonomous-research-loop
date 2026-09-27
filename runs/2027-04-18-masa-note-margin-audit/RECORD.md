# Run 2027-04-18-masa-note-margin-audit

| | |
|---|---|
| opened | 2026-09-25T01:51:37+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-note-margin-consistency-audit` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T01:54:35+08:00 |

## The question, verbatim

> The campaign has filed the same class of defect at least five times: a note row whose margin constant, incident-term definition or claimed count is convention-dependent, so a reader takes a convention-free integer that is not convention-free (ISSUE-1 of ar-run-masa-vline-audit-r5, of -r7, of -r8, of -klocal-k5, of -adversary-k4-margin; rows (CK), (EW), (DS), (EQ)). Question: audit EVERY note row that mentions a margin, a modulus, a non-positive stratum or an incident-coupling sum, against ONE stated convention (rho_i = A_i^2 - (2*sqrt(2)-1) * S_i with S_i the incident squared-coupling sum over the declared term set, plus the tie rule the row itself declares), and produce for each such row: the row label, the quoted phrase, the convention it implies, whether it is consistent with the stated convention, and -- where it is not -- the exact corrected integer under the stated convention with the recomputation that produces it. The audit must report how many rows were checked, how many are convention-free as written, how many are convention-dependent, and how many are inconsistent; each inconsistency must name the exact substitution that turns the row's numeral into the other reading's numeral. Do not edit the note (the orchestrator owns it): deliver the list, the corrected numerals, and the convention paragraph the note should carry. Deliverable: the script, its output keyed by row label, the counts, the per-row convention classification, and the exact corrected numerals.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: every note row mentioning a margin, a modulus, a non-positive stratum or an incident-coupling sum is audited against ONE stated convention: 98 rows checked, 83 convention-free, 8 convention-dependent, 7 inconsistent, each inconsistency carrying its exact substitution with its kind (margin form, tie rule, sign rule, slice reading), plus the convention paragraph the note should carry; the note is only read; 3/3 claims verified
- the criterion discharged by: N1, N2, N3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 N1,N2,N3 frozen; G3 artifacts/out/MARGINAUDIT.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 N1,N2,N3; G7 ar anchor --met

## What the run established

whole-note margin census 98/83/8/7 with the seven exact substitutions and kinds, and the convention paragraph for the orchestrator to insert
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
