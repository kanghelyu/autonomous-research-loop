# Run 2027-10-13-masa-thinness-general

| | |
|---|---|
| opened | 2026-09-25T19:49:19+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-math-thinness-general` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T20:02:12+08:00 |

## The question, verbatim

> FROZEN QUESTION — math-thinness-general
id: 2027-10-13-masa-thinness-general
Lane: symbolic.  Scope: symbolic.
Moves: **companion A, its largest hole** (`workspaces/companion-a-selection-machinery/REPORT.md` open item
1): thinness is proved on the `zz` slice and in the axis model, and open for a general two-body coupling;
the eliminant's degree there is undetermined (note `2497-2511`).
Ledger check (§11.5): `grep math-thinness-general $ARL/runs/registry.jsonl` -> 0 hits.

THE QUESTION. (a) State and decide the corrected thinness statement for a GENERAL traceless two-body
coupling — the degeneracy locus is thin, the failure region is open — on a declared class strictly larger
than the `zz` slice. (b) Compute the eliminant's degree on that class exactly, or bound it with a certified
argument, and say which of the two it is.

DELIVERABLES. (1) The corrected statement, the class named by its defining inequalities. (2) The eliminant's
degree, COMPUTED (not quoted), with the route described and its agreement with the `zz`-slice value already
on record. (3) A criterion route and a definition-level route that agree at every member of the declared box.
(4) Controls: the `zz`-slice result reproduced by the same code path (a generalisation that cannot reproduce
its own special case is wrong), and the axis-model thinness reproduced at a declared member.

BOUNDARY. "Open region" is a statement about the declared class at the declared tolerance; if the statement
holds only outside a named exceptional set, that set is part of the statement, not a footnote.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: The corrected thinness half is decided on the chamber-free class (C1)-(C6), the eliminant degree is computed with its certificate, and the two routes agree at every member of the declared box: verified=4 failed=0 open=0 at symbolic scope, gates G0-G7 closed, anchor discharged.
- the criterion discharged by: A1, A2, A3, A4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 A1-A4 frozen; G3 artifacts/out/THINNESS_GENERAL.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 A1-A4; G7 ar anchor --met

## What the run established

On a chamber-free two-site class with an arbitrary real 3x3 coupling: Z(Phi) is thin, the failure set is closed with non-empty interior and not thin (exact ball), the eliminant has degree 3 in gamma^2 and exactly 12 in the eleven declared data with the degree-12 part g^3 nonzero, and 6 in J on the zz slice, reproduced by the same code path.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
