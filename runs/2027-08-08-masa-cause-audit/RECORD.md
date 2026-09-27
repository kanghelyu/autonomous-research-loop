# Run 2027-08-08-masa-cause-audit

| | |
|---|---|
| opened | 2026-09-25T12:20:30+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-cause-sentence-audit` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T12:24:11+08:00 |

## The question, verbatim

> FROZEN QUESTION — cause-sentence-audit
id: 2027-08-08-masa-cause-audit
Lane: symbolic (frozen 2026-09-25 16:35, 15H WAVE 18).
Source: the (JI) misdiagnosis, corrected by run 2027-07-08-masa-field-aware-fp (note row (KO)).

WHY: row (JI) had every NUMERAL right and its CAUSE wrong -- it said the fingerprint's over-merging was
field-blindness, and the run that tested it measured the field tag as removing ZERO merges and located the
cause in the MISSING CANONICAL LINE, excluding field-blindness exactly (Q(sqrt d1) cap Q(sqrt d2) = Q for
distinct squarefree d1, d2 > 1). The wrong cause had propagated into the freeze's own WHY. No row of this
window has ever had its EXPLANATORY sentences checked against whether a run tested them.

DELIVERABLES:
(1) Enumerate every sentence in the note that states a CAUSE, reason, mechanism or diagnosis (as opposed to a
    numeral or a scope statement), by row letter, and classify each as TESTED BY A RUN (naming it) or UNTESTED.
(2) For each UNTESTED cause, say whether it is decidable from the artefacts on disk, and if so whether it is
    true -- by re-deriving it from the definitions rather than from the sentence.
(3) MANDATORY CONTROLS: reproduce the (JI)/(KO) instance (field tag removes 0 merges, 79 -> 79; whole key 328;
    the exact exclusion of field-blindness) and at least two causes that ARE tested, with the run named.

HONEST BOUNDARY: an audit of explanatory sentences, not a new theorem; "untested but true" and "not decidable
from the record" are both acceptable verdicts; do NOT edit the note -- report to the orchestrator.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the artifact classifies six of the note cause sentences, each quoted from a note snapshot with its sha256 recorded; five are TESTED with their run named and one is TESTED AND REFUTED (row JI original cause, field-blindness); the JI/KO control is recomputed from the matrices on R3Q with line 34 ray 79 whole key 328 and the field TAG giving 79 to 79 while adding the eigenvalue would give 82; and the field-blindness exclusion holds over the six declared pairs with no square products
- the criterion discharged by: C1,C2,C3,C4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C4 frozen; G3 artifacts/out/CSA.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 C1-C4; G7 ar anchor --met

## What the run established

the note explanatory sentences that state a cause are classified for the first time: six declared causes, five tested with their runs named and ONE refuted (row JI field-blindness, replaced by the missing canonical line); the JI/KO control reproduces exactly (34/79/328, the field TAG removing zero merges 79 to 79) and the field-blindness exclusion is exact over the six declared pairs
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
