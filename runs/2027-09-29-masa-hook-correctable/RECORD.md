# Run 2027-09-29-masa-hook-correctable

| | |
|---|---|
| opened | 2026-09-25T17:45:17+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-hook-correctable-masa` |
| status | open |
| terminal state | (not yet fixed) |
| closed | (not yet closed) |

## The question, verbatim

> FROZEN QUESTION — hook-correctable-masa
id: 2027-09-29-masa-hook-correctable
Lane: symbolic (frozen 2026-09-25 15:55; **REVISED 16:40** after the author's pre-check).
Scope: symbolic; finite-dimensional, exact.
Moves: **the letter**, and only in the gap named below. Expected delta: smaller than first stated, and it says
below why.

**THE NESTING, STATED FIRST, because the first version of this freeze misrepresented it.** The noiseless question
(`hook-dfs-selection-coincidence`) and this one are **NESTED, not two independent routes**: a YES to the former
implies a YES here trivially, with the identity as the recovery map. So **two YESes must never be reported as
mutual corroboration**, and this run must state the implication and refuse to double-count it.

**What makes the question worth a run is therefore exactly the gap.** Correctability is *weaker* than
noiselessness, so the informative cases are the ones the first question cannot see: **a MASA that is NOT noiseless
but IS correctable for the declared channel family, with a NON-IDENTITY recovery map.** If the campaign finds
those, the hook acquires the form the three PRL precedents used (correctable subalgebras, not merely untouched
ones); if it finds none on the certified classes, that is a clean boundary statement -- *no correctable MASA here
is invisible to the noiseless test* -- and it belongs in the letter's boundaries.

DELIVERABLES:
(1) For a declared noise family and a declared code dimension `d_code >= 1`, decide by the Knill-Laflamme
    conditions `P E_i^dagger E_j P = lambda_ij P` on the declared projector `P` whether the criterion's selected
    MASA supports a correctable code -- **and report separately whether that case is already covered by the
    noiseless test.**
(2) When the answer is YES **and the recovery is not the identity**, write the recovery map out explicitly (a
    described recovery is not a deliverable) and say which Kraus pairs become proportional on `P`, with their
    `lambda_ij`.
(3) When the answer is NO, exhibit the exact failure: the pair `(i,j)` and the entries of
    `P E_i^dagger E_j P` that decide it is not proportional to `P` on the selected MASA.
(4) MANDATORY CONTROLS: (a) the nesting control -- take one case where the MASA is noiseless and show that the
    identity recovery satisfies the KL conditions, so the implication is demonstrated rather than asserted;
    (b) a textbook code against the declared family (the repetition code, or the collective-dephasing DFS) so that
    a YES and a NO are both calibrated on a case that is not the question; (c) reproduce the candidate maximiser
    from the family's own exact solution rather than by re-deriving it -- and where the candidate is extremal, the
    search must be criterion-driven, never by sampling (a measure-zero extremal object is found with probability
    zero; the author's own first attempt scored 0 that way).
(5) The same novelty duty as the noiseless question: name the reference the note already carries as [LUC17] and
    say what is not in it.

HONEST BOUNDARY: a declared family, a declared code dimension, a declared projector. "Correctable here" is not
"correctable in general"; a NO here does not touch the selection results; and a YES that is merely the noiseless
case re-stated is not new evidence. `thm:generic` stays conditional on `(RH)`. Report `min_i rho_i <= 0` never as
a failure of the drop.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **(not yet fixed)**
- terminal reason: (not yet fixed)
- the criterion discharged by: (not yet discharged)
- gates and the evidence cited for each: (to be filled in)

## What the run established

One paragraph, in the run's own words, stating what the verified claims show -- and, if
the terminal state is `PARTIAL`, which part of the criterion was never discharged.

## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
