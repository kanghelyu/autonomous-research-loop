# Run 2027-05-03-masa-pointer-recheck

| | |
|---|---|
| opened | 2026-09-25T02:25:58+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-note-pointer-repair-recheck` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T02:30:34+08:00 |

## The question, verbatim

> FROZEN QUESTION — note-pointer-repair-recheck
id: 2027-05-03-masa-pointer-recheck
Lane: trust line. This rechecks the REPAIRS applied after ar-run-masa-note-pointer-coverage-audit.

WHY: that audit returned 16 in-place pointers of six forms in 14 host rows -- 12 supported, 1 over-broad
((BU) flag from (GN), quoting 15471 which the audited run does not carry) and 3 unsupported (the (EW)/(FE)/(FO)
pointers labelled "corrected by (FJ)", whose target run ar-run-masa-klocal-k-laws-proof is PARTIAL). The note
writer repaired all four in place afterwards: the three labels now read "corrected by (FJ) (whose backing run is
PARTIAL: the corrective authority is (FO), which rebuilt the ladder independently --- see (GZ))", and the
over-broad flag carries a narrowing clause naming the three numerals the audited run does carry. The audit
verdict describes the PRE-repair state; this run re-derives the verdict on the repaired note.

DELIVERABLES:
(1) Re-enumerate the in-place pointers on the CURRENT note: count by form, and verify each resolves to an
    existing target row and to a cited run directory on disk (as in that audit Z1).
(2) For each of the four repaired pointers, verify the repair states what the audit requires: the three (FJ)
    labels name (FO) as the corrective authority AND record (FJ) PARTIAL; the (BU) flag names 247590, 188568
    and 108 and no longer asserts 15471.
(3) Re-verify the facts the repairs depend on: the terminal of run ar-run-masa-klocal-k-laws-proof is PARTIAL in
    BOTH its run.json and the ledger record/close events; 15471 is ABSENT from the registered claim statements
    of ar-run-masa-note-margin-consistency-audit while 247590, 188568 and 108 are PRESENT.
(4) VERDICT: is the pointer set now entirely supported, or does a residue remain? Name any residue.

MANDATORY CONTROL: the pre-repair verdict must be reproducible (3 unsupported / 1 over-broad) -- the audit
finding is thereby confirmed, not merely superseded.
HONEST BOUNDARY: state what is not decided -- in particular whether non-pointer prose in the host rows is
likewise unsupported; that belongs to a property audit, not this one.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the repaired note rechecks as 0 unsupported (was 3) and 2 over-broad (was 1) over 18 in-place pointers in 16 host rows plus 4 quotations inside row (GZ); all three (FJ) labels now record PARTIAL and name (FO) as the corrective authority, the (BU) flag names 247590/188568/108 with an explicit narrowing, and the facts re-verify (klocal-k-laws-proof PARTIAL in run.json and in both ledger events; 15471 absent from (GN) claims while the other three are present); the mandatory control reproduces the pre-repair verdict as exactly 3 unsupported and 1 over-broad by reconstructing the pre-repair note (no git history) and re-deriving from scratch
- the criterion discharged by: RC1, RC2, RC3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 RC1,RC2,RC3 frozen; G3 artifacts/out/PTRECHECK.json; G4 ar verify verified=3 failed=0 open=0; G5 review/REVIEW.md; G6 RC1,RC2,RC3; G7 ar anchor --met

## What the run established

A trust-line recheck of the note pointer repairs: the repaired note carries 18 in-place pointers in 16 host rows plus 4 quotations inside row (GZ), and rechecks as 0 unsupported (was 3) with 2 over-broad (was 1) -- the three (FJ) labels now disclose PARTIAL and name (FO) as the corrective authority, while the (BU) flag numeral 15471 remains unbacked by any cited run and is disclosed in place rather than corrected. The pre-repair verdict reproduces as exactly 3 unsupported and 1 over-broad by reconstruction, so the audit is confirmed rather than superseded.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
