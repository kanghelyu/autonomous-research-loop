# Run 2027-10-11-masa-exception-orbit

| | |
|---|---|
| opened | 2026-09-25T19:46:57+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-math-exception-orbit-n` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-09-25T20:08:50+08:00 |

## The question, verbatim

> FROZEN QUESTION — math-exception-orbit-n
id: 2027-10-11-masa-exception-orbit
Lane: symbolic.  Scope: symbolic.
Moves: **companion A, the exceptional-set classification (note `2512-2520`)** — the note calls the `n > 2`
case open in as many words.
Ledger check (§11.5): `grep math-exception-orbit-n $ARL/runs/registry.jsonl` -> 0 hits.

THE QUESTION, two parts, both decidable. (a) At the Ising chain's critical ratio the maximiser multiplicity
is 2 at `n = 2`; for `n > 2`, is that multiplicity AGAIN a two-orbit failure — do the maximisers fall into
exactly two orbits under the symmetry group of `V`? (b) At `n > 2`, is the exceptional set STILL exactly the
critical ratio `|J|/|h| = sqrt(n/(n-1))`, or does new exceptional structure appear?
Compute the orbit structure exactly at `n = 3, 4, 5` (further if a pattern demands it), with the symmetry
group of `V` ENUMERATED rather than assumed, and decide each question for all `n` or exhibit the first `n`
where the expected answer fails.

DELIVERABLES. (1) The exact maximiser sets at the critical ratio for `n = 3,4,5`, as OBJECTS (not as counts
of samples), with the two routes agreeing. (2) The symmetry-orbit decomposition of each maximiser set, with
the group written down. (3) A verdict per part at each `n`: two-orbit failure yes/no; exceptional set =
critical ratio yes/no. (4) The `n = 2` case of the note (Remark `rem:hadamard`) reproduced as the control.

BOUNDARY. A failure of the expected answer at ONE `n` is a result about that `n` and is reported as such; it
is not a refutation of the note's `n = 2` statement, and no claim may widen beyond the declared `n` and the
declared coupling family.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **PARTIAL**
- terminal reason: 4 of 5 claims verified and the anchored criterion discharged by O1,O2,O3,O4 at symbolic scope; O5 open, because a standalone falsification claim declares no channel in verify.py INDEPENDENT and the only repair would fit a criterion to the result after the freeze (engine ISSUE-1)
- the criterion discharged by: O1,O2,O3,O4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 O1-O5 frozen; G3 artifacts/out/OGAP.json,OCEN.json,OGRP.json,OEXC.json,OCE.json; G4 ar verify 4 verified 1 open; G5 review/REVIEW.md; G6 O1-O4 and review/POSITIONING-RECHECK.md; G7 ar anchor --met by O1-O4

## What the run established

At the constant-field Ising chain critical ratio the maximiser set is the two extremes for n = 2,3,4,5 with two routes agreeing; the stabiliser is {1,P,rho,P rho} of order 4 with both maximisers fixed, so the multiplicity is again a two-orbit failure and the orbit count is 2 for every declared n; the exceptional set is exactly the criterion (n-1) r^2 = n, whose unique positive root is sqrt(n/(n-1)); n = 2 is the control of Remark rem:hadamard
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
