# Run 2027-03-07-masa-k-site-tau-kernel

| | |
|---|---|
| opened | 2026-09-24T22:38:31+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-k-site-tau-kernel` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T22:43:56+08:00 |

## The question, verbatim

> Row (FB) (run `ar-run-masa-drop-char-k-site-kernel`) lifts the `k`-site characterisation to an ARBITRARY number of sites at kernel scope: two declarations carry the AM-GM compensation inequality and the per-site quantitative drop, quantified over the site index, and the third claim stays symbolic. Close the remaining gap by making the third claim kernel: state the `tau`-dependent conclusion (the admissible set as an `IsGreatest` with greatest element `(25 + tau)/k`, and the radius `(25 + tau)/2`) for arbitrary `k` and arbitrary `tau >= 0`, and either prove it, or state the exact missing Mathlib lemma as a `question`-layer issue with the evidence that it is missing (a grep of the Mathlib source is part of the deliverable). Do not widen the claim to cover it.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the tau-dependent k-site conclusion is kernel for arbitrary k and tau >= 0 (fresh import-Mathlib file, 0 errors 0 warnings), and the one auxiliary Mathlib lacks is named with grep evidence and proved in-file, so no question-layer issue is needed
- the criterion discharged by: C1, C2, C3 (kernel scope), C4 (declared-box)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1,C2,C3,C4 frozen; G3 artifacts/out/KSITETAU.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 C1,C2,C3,C4; G7 ar anchor --met

## What the run established

the tau-dependent k-site conclusion (IsGreatest with greatest element (25+tau)/k, radius (25+tau)/2) is kernel for arbitrary k and tau >= 0; the signed-product AM-GM corner bound Mathlib lacks is proved in-file, so no question-layer issue is required
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
