# Run 2027-03-25-masa-klaws-audit

| | |
|---|---|
| opened | 2026-09-25T00:36:45+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-vline-klocal-ladder-audit` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T00:39:31+08:00 |

## The question, verbatim

> Independent recomputation of the K-ladder, from the definitions, for the campaign's oldest honesty item in that lane. Run ar-run-masa-klocal-k-laws-proof (PARTIAL) verified the K = 1..7 ladder by brute-force enumeration of the 3^K axis tuples per datum; an UNRECORDED second route (a certificate check: upper bound F(v) <= m^2*K + [a = all-sigma] plus attainment of the claimed argmax) was run in a scratch directory after that run had closed, and reproduced the K = 7 counts (42 and 6561) with zero certificate failures on every rung. Question: re-derive the ladder FROM THE DEFINITION in an independent run whose script may not import, source or copy the audited run's script, by the certificate route or a third route (exact eigenvalue, or symbolic elimination), and report per-rung agreement or disagreement against the two laws as they are actually written -- including the exponent question: the note writes the non-positive-margin law as 3^(K-1) in one row's prose while its numeral at K = 6 is 2187 = 3^7 = 3^(K+1), so state which exponent your rungs reproduce. Per-rung agreement/disagreement must be stated with exact integers; a disagreement is the deliverable, not a failure. Deliverable: the independent route, the per-rung table (K = 1..7) with both laws' values as recomputed, the exponent verdict, and every disagreement.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the K = 1..7 ladder is re-derived independently by the certificate route with zero certificate failures, agreement against brute force on K = 1..5, field-by-field agreement with the audited claims at K = 7 and no disagreements; the exponent 3^(K+1) is reproduced at every rung and 3^(K-1) refuted by the factor 9
- the criterion discharged by: V1, V2, V3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 V1,V2,V3 frozen; G3 artifacts/out/KLADDER_AUDIT.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 V1,V2,V3; G7 ar anchor --met

## What the run established

Independent certificate-route recomputation of the K = 1..7 klocal ladder: 6K no-positive-modulus and 3^(K+1) non-positive margin at every rung, a recorded second route reaching K = 6 and 7 without enumeration, and zero disagreements with the audited run.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
