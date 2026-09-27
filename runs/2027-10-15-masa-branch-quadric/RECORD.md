# Run 2027-10-15-masa-branch-quadric

| | |
|---|---|
| opened | 2026-09-25T19:56:41+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-math-branch-quadric` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T20:07:34+08:00 |

## The question, verbatim

> FROZEN QUESTION — math-branch-quadric
id: 2027-10-15-masa-branch-quadric
Lane: symbolic.  Scope: symbolic.
Moves: **the note's own proof hygiene** at `lem:separating` part (e), as repaired by run
ar-run-masa-lemma-5-14e-repair (note row (MR)): the repair introduced ONE named hypothesis — the corrected
quadric `q_ij` is not the zero form when the pair's first-order coefficients coincide — and the alternative
was named and NOT excluded. Two exact questions follow.
Ledger check (§11.5): `grep math-branch-quadric $ARL/runs/registry.jsonl` -> 0 hits.

THE QUESTIONS. (a) Can `q_ij` vanish identically while `c_i ≡ c_j`? Decide it: exhibit such a datum (with its
declared box and exact coefficients), or prove it cannot happen on a named class. (b) Does a datum exist with
`2 <= m < infinity` (finitely many maximisers, at least two) and ALL maximisers non-degenerate? The repair
run searched a declared box, found none, and reported that as a declared-box negative — never as
non-existence. Decide it, or extend the box with an exact maximiser-count certificate.

DELIVERABLES. (1) A verdict per question: existence with its datum, or a theorem on a named class.
(2) For (b), an exact maximiser count per datum (a certificate, never a sampling result) and the Hessian
non-degeneracy checked exactly at every maximiser. (3) Controls: the repair run's declared box reproduced
(same counts), and its recorded flat-circle datum reproduced as the infinite-`m` control.

BOUNDARY. A declared-box negative is reported as a declared-box negative with its exact counts; "no
counterexample found" is never a result, and `(RH)` is not touched by this question.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: three claims verified at symbolic scope, no gate unmet, and the anchored criterion discharged by A, B and C: the pair condition c_i = c_j and the vanishing of the corrected branch quadric are one condition, holding exactly on the site-wise sign orbit, and a datum with two maximiser classes, all non-degenerate, is exhibited with an exact count
- the criterion discharged by: A, B, C (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 A,B,C frozen; G3 artifacts/out/QCTRL.json,QBRANCH.json,QMAX.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 A,B,C; G7 ar anchor --met

## What the run established

the repaired hypothesis of lem:separating part (e) is vacuous on the product-MASA count and false on the raw count, and a two-maximiser non-degenerate datum is exhibited with an exact count certificate
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
