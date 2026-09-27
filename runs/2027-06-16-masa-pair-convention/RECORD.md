# Run 2027-06-16-masa-pair-convention

| | |
|---|---|
| opened | 2026-09-25T08:12:26+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-pair-criterion-zero-coupling-convention` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T08:16:53+08:00 |

## The question, verbatim

> FROZEN QUESTION — pair-criterion-zero-coupling-convention
id: 2027-06-16-masa-pair-convention
Lane: symbolic.

WHY: run 2027-06-09-masa-pair-census (note row (IQ)) censused the sharp-pair criterion of row (IH) over the
declared box and axis grid and got 3307 "both" data --- but it DECLARED, rather than decided, a convention:
M x_b = 0 makes c_a = m_a identically, and those data were counted as pairs, contributing 169 of the 3307.
The row's own boundary flags this, so the census is contingent on a convention that has never been justified.
A convention that silently includes a degenerate case is exactly how a count becomes a claim it cannot
support.

DELIVERABLES:
(1) Decide, from the criterion's own derivation (c_a constant in n_a iff M x_b parallel x_a, dually), whether
    M x_b = 0 should count as a pair --- and justify it, since the parallel condition is vacuous there.
(2) Give the census under BOTH conventions, with exact counts per stratum and per rank, so a reader can see
    exactly what the 169 data move and in which direction.
(3) MANDATORY CONTROLS: row (IQ)'s 3307/51316/51316/3220488 reproduced under its own declared convention;
    row (IH)'s 66/212/185/720 reproduced; and the single-matrix reading ("sharp for every axis pair" = the
    matrix M = 0) reproduced.

HONEST BOUNDARY: a census on the declared box and the declared axis grid ONLY --- the axis grid is the lever
that decides this, so state it explicitly and say whether the answer is grid-dependent; declaring a
convention is not deciding it, and this question exists because the earlier row declared one; no drop failure
is claimed; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the zero convention is FORCED by row (HA)'s derivation (cond_a is an equivalence about the constancy of c_a, and M x_b = 0 gives constancy); the declared-convention census 3307/51316/51316/3220488 and row (IH)'s 66/212/185/720 are reproduced exactly; the strict-convention census 1738/20944/20944/3282801 and the exact movement (1569 both-zero data out of both, 30372 one-zero data each side into neither) are given.
- the criterion discharged by: P1, P2, P3, P4 (symbolic)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 P1-P4 frozen; G3 artifacts/out/PAIRCONV.json; G4 ar verify 4/4 verified, 0 failed; G5 review/REVIEW.md; G6 P1-P4; G7 ar anchor --met

## What the run established

The sharp-pair census's zero-vector convention is forced by the criterion's own derivation (cond_a is an equivalence about constancy, and M x_b = 0 gives constancy), so row (IQ)'s 3307 stands as the criterion's count; under the strict reading the both stratum is 1738, and the exact movement (1569 both-zero and 30372 one-zero data per side) is identified.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
