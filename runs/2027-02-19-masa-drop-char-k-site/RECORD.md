# Run 2027-02-19-masa-drop-char-k-site

| | |
|---|---|
| opened | 2026-09-24T19:12:03+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-drop-char-multisite-general` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T20:52:55+08:00 |

## The question, verbatim

> Row (DE) (run `ar-run-masa-drop-char-quantitative`) proves `c_opt(x) = gamma` exactly for a single site with openness radius `c_opt/2`, and row (D-adjacent) `drop-char-multisite` extends the construction to two sites. Give the GENERAL `k`-site form: for a conditional functional that is a sum of `k` site forms coupled by terms with support up to `k`, give the exact `c_opt` as a function of the conditional type's spectrum, the exact openness radius, and the exact datum at which the radius is attained. Prove the radius's scaling law in `k` (is it always `c_opt/2`, or does it degrade with `k`), and give the exact `k` at which the single-site law first fails if it does.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 6/6 claims verified at kernel scope by a single Lean 4 + Mathlib file (0 error, 0 warning, no sorry, no axiom); the anchored kernel criterion is discharged
- the criterion discharged by: C1,C2,C3,C4,C5,C6 (kernel; IsGreatest, radius sign, and the iff at k=1)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1..C6 frozen; G3 lean/round1/C1.lean; G4 ar verify 6/6 verified scope=kernel; G5 review/REVIEW.md; G6 C1..C6; G7 ar anchor --met

## What the run established

General k-site drop law with a FULL-support coupling: c_opt^(k) = (25 + tau)/k as an IsGreatest, openness radius (25 + tau)/2 independent of k, and the single-site radius law radius = c_opt/2 fails first at k = 2 -- all kernel-checked.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
