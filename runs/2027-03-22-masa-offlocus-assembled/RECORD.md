# Run 2027-03-22-masa-offlocus-assembled

| | |
|---|---|
| opened | 2026-09-25T01:25:12+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-offlocus-drop-assembled` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T01:29:20+08:00 |

## The question, verbatim

> The window's capstone, in the register of row (FA). Row (FG) (run ar-run-masa-oprh-drop-conjunct-named) turned the campaign's remaining unproved input into a criterion: the per-term charge exists if and only if every 2x2 minor of the coupling matrix vanishes, so the input is the drop conjunct OFF the rank-one locus, stated as a condition on the interaction matrix. Question: assemble the window's own off-locus results into one sentence with its exact declared ladder, and state precisely what would have to be proved for (RH) to lose its remaining input. The sentence must name, for each class on which the off-locus drop is now decided (or refuted), the class, the exact modulus or the exact failure, and the claim ids that carry it; it must NOT claim the general off-locus statement, and it must NOT write thm:generic unconditional. Where the window's evidence is a declared box, say box; where a maximal modulus is only approached, say approached; where a datum fails, say fails and name the datum. The deliverable is the sentence, the list of classes with their exact verdicts, the residual gap named as a single condition on the coupling matrix, and -- if this run can reach it -- a second, independent check that the residual condition is not vacuous off the locus (one exact off-locus datum is enough). Deliverable: the assembled sentence, the class table with exact verdicts and claim ids, and the named residual.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the windows off-locus half is assembled into one sentence with an exact eleven-class ladder whose claim ids are read from the cited runs own claims.jsonl, the residual is named as the single condition that every 2x2 minor vanishes, and the run own exact checks show the residual is not vacuous off the locus (M0 has one non-zero minor, value -1) and is FALSE there
- the criterion discharged by: A1, A2, A3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 A1,A2,A3 frozen; G3 artifacts/out/OFFLOCUS_ASSEMBLED.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 A1,A2,A3; G7 ar anchor --met

## What the run established

Capstone assembly of the window s off-locus results: eleven classes with exact verdicts and machine-derived claim ids, the residual named as a single coupling-matrix condition, and the honest conclusion that the residual is false at M0 so the drop half survives only on the rank-one locus.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
