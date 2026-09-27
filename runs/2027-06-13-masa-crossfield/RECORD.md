# Run 2027-06-13-masa-crossfield

| | |
|---|---|
| opened | 2026-09-25T07:44:59+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-cross-field-normalised-count` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T07:54:09+08:00 |

## The question, verbatim

> FROZEN QUESTION — cross-field-normalised-count
id: 2027-06-13-masa-crossfield
Lane: symbolic (trust/V-line).

WHY: run 2027-06-06-masa-family-normalised (row (IJ)) shrank its own claim honestly to
11139 <= #N <= 12291 and NAMED the obstruction exactly: the exact route gives the upper bound 12291, the
numeric route gives 11139, and the difference is exactly the pairs sharing a NORMALISED family across two
DIFFERENT number fields. That is a precisely stated gap with a named cause, so it is a question -- and it is
the only place in the campaign where a count is bounded rather than decided.

DELIVERABLES:
(1) Decide whether the obstruction is real: exhibit at least one pair of data whose normalised families
    coincide ACROSS two different number fields, or prove that no such pair exists on the declared box --
    either way the inequality collapses to a single number.
(2) If the obstruction is real, give the exact count of such cross-field pairs and state the corrected exact
    value of #N; if it is not real, say which route was wrong and why.
(3) MANDATORY CONTROLS: the two routes reproduced at their recorded values (exact 12291, numeric 11139); the
    unnormalised count 12323 of row (IJ) reproduced independently; and the D1 control 72/72 in BOTH readings.

HONEST BOUNDARY: the normalised reading is sigma_1-free and strictly COARSER than the unnormalised one -- the
two numbers must never be mixed, and this question is about the NORMALISED count only; a numeric route may
never be promoted to a verdict, so any collapse of the interval must come with an exact certificate, not a
floating-point agreement; the box is the declared one; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the four claims passed every channel (verified=4 failed=0 open=0) and the anchored criterion is discharged: the merge-class identity, the rational-eigenspace reduction, the exact census of 32 merge classes and the collapse of the count to 12291 with the numeric excess quantified
- the criterion discharged by: W1, W2, W3, W4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 W1,W2,W3,W4 frozen; G3 artifacts/out/XFNORM.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 W1,W2,W3,W4; G7 ar anchor --met

## What the run established

the cross-field obstruction of row (IJ) is real and exactly 32 merge classes large; every merge has a rational top eigenspace; the normalised count collapses to 12323-32=12291 and the numeric 11139 is the erring route, 1120 of its 1152 excess unexplained by the obstruction
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
