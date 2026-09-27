# Run 2026-10-25-masa-note-audit

| | |
|---|---|
| opened | 2026-09-23T13:12:18+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-note-audit` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-23T13:30:59+08:00 |

> **Correction (appended, 2026-09-23T13:30+08:00).** The table row above is wrong and is kept
> as written: `ar init` was called with the run directory under the shared engine repository
> (`$ARL_WORKSPACE/workspace-6ab0d4b1a90d7a89d0792494/...`), where the tree must stay clean.
> The engine run directory of this run is
> `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-note-audit`
> -- the `workspace-6ab0d4b1a90d7a89d0792494` tree that is a sibling of `ARL/`, not a child of it.
> The initialized state was moved there and the stray
> `ARL/workspace-6ab0d4b1a90d7a89d0792494/` tree was removed. The `open` event in
> `runs/registry.jsonl` still carries the old path, which is what the ledger's `run_dir` column
> for this run reads; the file-backed authority is this line and the corrected path above.
>
> **Second correction (appended, 2026-09-23T13:33+08:00).** The `terminal state` table row above
> was filled by `scripts/ledger.py record`, and that command also rewrote the `engine run
> directory` row to the corrected
> `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-note-audit`
> path, so the row and the correction above now agree. The first correction is left in place as
> the record of the move. The one stale copy of the old path that remains is the `open` event in
> `runs/registry.jsonl`, which is not edited by hand; the audit's own resolver handles it, because
> it falls back to the basename of a recorded run directory that does not exist.

## The question, verbatim

> Audit the note's machine-verification material against the ledger: (1) does every ARL run the note cites exist in runs/registry.jsonl with the terminal state the note states, and do the note's asserted run and claim counts match the ledger's counts; (2) does every claim id the note attributes to a run exist in that run's claims.jsonl with the verdict the note states; (3) is the note's identification, in the squared components, of the reduced functional of a general two-local interaction with the sum-of-squares form h^2 u + J^2 uu true for a general two-site coupling matrix, checked by computing Phi_V(C)/2^n from the 4x4 matrices and traces?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertion(s) passed every verification channel
- the criterion discharged by: A1,A2,A3
- gates and the evidence cited for each: G0,G1,G2,G3,G4,G5,G6

## What the run established

Every run and claim identifier the note cites is resolved against the ledger: of 33 distinct cited runs, 31 resolve and 2 (ar-run-masa-uniqueness, ar-run-k1-uniqueness) are absent from the ledger; 0 terminal-state mismatches; of 118 cited claim-id pairs, 0 are absent from their run's claims.jsonl and 0 verdicts or verified counts disagree, while 15 recorded ids are never cited. The note's count sentence is measured against the ledger's own counts: 118 claims live in the workspace's 32 run directories, and the ledger's 31 claim-bearing runs carry 115. The note's sum-of-squares identification of a general two-local reduced functional is refuted by machine: Phi_V(C)/2^n = 4 against the reading's 1 at n1 = n2 = (1,1,0)/sqrt2 with J = [[1,1,0],[1,1,0],[0,0,0]], and the axis family of that coupling is capped at 1, while for a single Pauli product the two coincide.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
