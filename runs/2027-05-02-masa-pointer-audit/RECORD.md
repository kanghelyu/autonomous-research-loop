# Run 2027-05-02-masa-pointer-audit

| | |
|---|---|
| opened | 2026-09-25T02:13:53+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-note-pointer-coverage-audit` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T02:19:52+08:00 |

## The question, verbatim

> The note carries IN-PLACE POINTERS of the forms "corrected by (X)", "refined by (X)", "extended by (X)", "narrowed by (X)" --- and two audit-supplied flags, "flag from (X)" and "supplied by (X)" --- inserted by the orchestrator (its only writer) as later runs narrowed, corrected or extended earlier rows. Nothing has ever checked whether those pointers are TRUE. Question: AUDIT EVERY POINTER IN THE NOTE. For each one, resolve and decide: (a) does the target row (X) exist in the table; (b) does the run cited by the pointer exist, and is its terminal SOLVED; (c) does the pointer's assertion MATCH what that run's own registered claims actually say --- not what its summary or its lane's message says --- including whether the specific numeral or class named in the pointer appears in those claims; and (d) is the pointer's DIRECTION right, i.e. is (X) genuinely a correction, refinement, extension or narrowing of the host row's own statement rather than an unrelated result wearing that label? Report every pointer as a machine-readable table (host row label, line number, pointer form, target label, cited run, verdict supported / unsupported / over-broad, and the exact mismatch where there is one), and give the verdict counts. Name every pointer that OVER-CLAIMS, with the exact sentence and the exact claim text that fails to support it. Boundary and red line: this run audits the orchestrator's own editorial insertions, so it must NOT read the orchestrator's summary files (STATUS/HANDOFF/CAMPAIGN) as evidence, and must not edit the note. Mandatory controls: pointers known to the campaign to be correct must come out supported; and the two audit-supplied flags inserted into rows (BU) and (EW) must resolve to (GN) with (GN)'s own numerals (247590/188568 in (BU), 63 in (EW)). Deliverable: the per-pointer table with verdicts, the counts, every over-broad pointer named with its mismatch, and the two controls.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: every in-place pointer in the note enumerated and resolved (16 pointers, 14 host rows) with machine verdicts 12 supported / 1 over-broad / 3 unsupported; the three unsupported ones cite the PARTIAL run 2027-03-09-masa-klocal-k-laws and two quote numerals its claims do not carry, and the over-broad (BU) flag from (GN) quotes 15471 absent from (GN) claims; all mandatory and known-correct controls reproduced
- the criterion discharged by: Z1, Z2, Z3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 Z1,Z2,Z3 frozen; G3 artifacts/out/PTRAUDIT.json; G4 ar verify verified=3 failed=0 open=0; G5 review/REVIEW.md; G6 Z1,Z2,Z3; G7 ar anchor --met

## What the run established

The note carries 16 in-place pointers; 12 are supported by the cited run own registered claims, 1 is over-broad (the (BU) flag from (GN) quotes 15471 absent from (GN) claims) and 3 are unsupported because they cite row (FJ) whose run 2027-03-09-masa-klocal-k-laws is terminal PARTIAL, two of them also quoting per-rung numerals absent from its claims.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
