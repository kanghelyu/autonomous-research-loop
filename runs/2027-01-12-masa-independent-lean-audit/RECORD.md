# Run 2027-01-12-masa-independent-lean-audit

| | |
|---|---|
| opened | 2026-09-24T18:19:36+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-independent-lean-audit` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-09-24T18:31:16+08:00 |

## The question, verbatim

> Audit the two KERNEL runs of this window by reading, not by trusting. For `ar-run-masa-klocal-product-class-drop` (claims D1--D4, S1--S2) and `ar-run-masa-drop-half-unconditional` (claims U1--U5): (a) re-compile each `lean/round1/C1.lean` with `flock /tmp/masa-lean.lock lake env lean` and report the exact error and `warning:` counts; (b) for every claim, compare the claim's registered `original_nl` with the Lean declaration's actual statement as written in the file, and report any claim whose prose asserts more than its declaration (for example a term-level bound described as a per-site modulus, or a datum-level decision described as a class-level theorem); (c) check that no declaration is a restatement of a weaker neighbouring lemma under a new name. Report the exact discrepancies, or state explicitly that you found none, listing the declaration-by-declaration comparison you performed.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **PARTIAL**
- terminal reason: the audit itself is complete (both files re-compile with 0 errors and 0 warnings; all 11 registered statements equal the declarations in the files; no duplicate declarations; the clause-by-clause prose comparison names one real gap at S1 and the declaration-asserts-more cases at D4/D1/D2) but the engine could not reach a terminal state: claim ids A1 and A2 were each registered twice by interrupted pipeline attempts, add-claim accepts the duplicate, and no claim-removal command is available, so the battery leaves all six registered ids open and G4/G7 stay unmet
- the criterion discharged by: A1-A4 (artifacts/out/AUD.json decisions, now named A1-A4; the registered duplicate ids block the battery)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 A1-A4 frozen; G3 artifacts/out/AUD.json; G4 blocked by the duplicate claim registrations; G5 review/REVIEW.md; G6 A1-A4; G7 blocked with G4

## What the run established

reading audit of the two kernel runs of the window: 0 errors and 0 warnings on both files (the audit's own counts), all 11 claims' registered statements equal the declarations extracted from the files (0 mismatches), 0 declarations coincide after normalisation, and the clause-by-clause prose comparison finds one real gap (S1's family-level constancy clause, which no declaration states) plus a declaration stating more than its prose (D4's strict-witness conjunct) and two general-setup prose sentences matched by their declarations; the specialisation pairs D2/D1 and S2,U5/S1,U4 are named and reviewed
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
