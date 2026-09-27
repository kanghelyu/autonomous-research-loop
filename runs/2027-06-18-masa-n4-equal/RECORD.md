# Run 2027-06-18-masa-n4-equal

| | |
|---|---|
| opened | 2026-09-25T07:54:35+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-n4-all-equal-spectra` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T07:56:28+08:00 |

## The question, verbatim

> FROZEN QUESTION — n4-all-equal-spectra
id: 2027-06-18-masa-n4-equal
Lane: symbolic.

WHY: run 2027-05-26-masa-n4-general (note row (IO)) decided the four-site modulus with a general pair
coupling as c*_4 = min((s1^2 - s2^2)/2, |h3|^2, |h4|^2) exactly, and its own stated boundary EXCLUDES the
all-equal spectra (s1 = s2 = s3) --- the one degenerate corner where the pair block's own modulus is 0 for
every axis pair and the minimum is decided by the fields alone. Row (HT)'s M0 box is exactly a bisector case
(s1 = s2), so the campaign already knows the boundary's importance; the all-equal corner is the one it has
never entered.

DELIVERABLES:
(1) Decide c*_4 on the declared n4 box restricted to all-equal spectra s1 = s2 = s3, with fields on sites 3
    and 4 and zero fields on the pair, and state whether the assembly law
    min(pair block modulus, |h3|^2, |h4|^2) still holds there.
(2) Give the exact counts for that corner (how many data, how many vanishing, how many positive) and name any
    datum where the assembly law FAILS, if it does.
(3) MANDATORY CONTROLS: row (IO)'s c*_4 = min((s1^2 - s2^2)/2, |h3|^2, |h4|^2) reproduced on the
    non-degenerate spectra; row (HT)'s six M0 data reproduced (c*_4 = 0, F4 = 1,2,3,3,3,17/13, dimensions
    5,3,1,1,1,1); and the witness spectrum (2,1,0) with h3 = h4 = e_z reproduced at c*_4 = 1.

HONEST BOUNDARY: a declared box with spectrum-declared coupling and declared field patterns; zero fields on the
pair; this corner is a DEGENERATE case and a degenerate case deserves its own row, not a silent merge into
the general one -- so state explicitly which of the general row's counts change; no drop failure is claimed;
thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the three claims passed every channel (verified=3 failed=0 open=0) and the anchored criterion is discharged: the corner pair-term vanishing with its exact witness, the assembly law with the corner counts, and the three controls
- the criterion discharged by: A1, A2, A3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 A1,A2,A3 frozen; G3 artifacts/out/N4EQ.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 A1,A2,A3; G7 ar anchor --met

## What the run established

on the all-equal corner the pair term vanishes for every axis pair, so row (IO) assembly law holds with c*_4 = 0 at all 21 declared data (21 vanishing, 0 positive) and the fields cannot repair the corner
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
