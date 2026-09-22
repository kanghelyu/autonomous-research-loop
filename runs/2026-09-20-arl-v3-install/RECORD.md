# Run 2026-09-20-arl-v3-install

| | |
|---|---|
| opened | 2026-09-20T17:36:15+08:00 |
| agent | unknown |
| host | Anlab |
| engine run directory | `E:/arl/runs/arl-v3-acceptance-fixture` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-09-20T17:38:03+08:00 |

## The question, verbatim

> Install autonomous-research-loop v3.0.1 from github.com/kanghelyu/autonomous-research-loop onto this Windows host, attach every agent skills directory to the one canonical workspace, and run the repository's own acceptance test (install/install-check.sh) to its stated Definition of Done.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **PARTIAL**
- terminal reason: The installation is complete and every part of it that can be verified on this host is verified: the workspace is a clean clone at 0cc891a, all four agent skills directories point at it (check_shared.py exit 0), the ledger is complete, and the launcher resolves and drives the engine end to end (init, status, and run --fixture exhausted reaching terminal=EXHAUSTED with deliverable_checks=[PASS, PASS]). The repository's own acceptance test does NOT reach its stated Definition of Done: install-check.sh reports 13 passed, 3 failed. One failure is an engine defect that is reproducible on any Windows host (check_docs.py, ISSUE-1) and one is an engine defect triggered by spawning sh from native CPython (ISSUE-2). The third is this session's shell being unable to create a directory under /tmp, which makes the fixture fall back to a POSIX path the native interpreter resolves to C://Windows//... (ISSUE-5). The defects are recorded in the issue ledger; this run does not hold and may not land engine or workflow fixes.
- the criterion discharged by: (not yet discharged)
- gates and the evidence cited for each: install-check.sh 13/16 green; check_shared.py exit 0; ledger.py check exit 0

## What the run established

Installed v3.0.1 and attached the one canonical workspace; the acceptance test is blocked by three defects, all recorded.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
