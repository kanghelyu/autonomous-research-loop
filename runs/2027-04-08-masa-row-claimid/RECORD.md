# Run 2027-04-08-masa-row-claimid

| | |
|---|---|
| opened | 2026-09-25T01:19:39+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-note-row-claimid-audit` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T01:24:42+08:00 |

## The question, verbatim

> The campaign's cascade audits have twice found the same defect class: a note row's claims X--Y clause naming claim ids its cited run never registered -- 15 rows in the first audit, 5 in the second, and in four of those five the quoted ids belonged to a DIFFERENT run. The 8h window's fix was a generator (`sh tooling/claimids.sh <slug>`), but no run has yet audited the note's whole machine-verified table against the runs' own claims.jsonl. Question: resolve EVERY `claims X--Y` clause in the note's machine-verified table (rows (BS) through (FL), and the earlier rows if cheap) against the cited run's own claims.jsonl, and list every row whose clause names an id its run never registered, together with the generated replacement clause. The audit must say which rows were checked, how many ids were resolved, how many failed, and the exact failure mode of each failure (id absent; id belongs to another run; range endpoints inverted; range is a superset that includes another run's id). Report the check as a script with its recorded output, keyed by row label, so that a later reader can re-run it. Do not edit the note (the orchestrator owns it): deliver the list and the replacements. Deliverable: the script, its output, the counts (rows checked / ids resolved / failures), the per-failure list with its exact mode, and the generated replacement clause for each failing row.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the notes whole verified table is swept: 154 clauses carrying a cited run, 527 ids, all 527 resolved, 0 failing rows and an empty failure-mode census; the two clauses with no cited run are row (EY)s quotations and are reported rather than dropped; the known historical defect row (DW) is confirmed repaired; the audit also records its own coverage bug (uppercase slugs) and its repair
- the criterion discharged by: K1, K2, K3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 K1,K2,K3 frozen; G3 artifacts/out/CLAIMID_AUDIT.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 K1,K2,K3; G7 ar anchor --met

## What the run established

Whole-table audit of the notes claims X--Y clauses: 154 clauses and 527 ids resolved against the cited runs with zero failures, the two unpaired clauses identified as quotations, the historical defect confirmed repaired, and the audit own coverage bug recorded.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
