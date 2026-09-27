# Run 2027-10-16-masa-lean-core

| | |
|---|---|
| opened | 2026-09-25T19:49:34+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-math-lean-core` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T20:11:29+08:00 |

## The question, verbatim

> FROZEN QUESTION — math-lean-core
id: 2027-10-16-masa-lean-core
Lane: symbolic with Lean (`AR_LAKE`/`AR_MATHLIB` must be exported; a `SKIP` is not a pass).
Scope: kernel where the statements allow it.
Moves: **companion C and the note's formal coverage** (note `2534-2543`, Remark `rem:leancoverage`): of the
four headline results NONE is formalised as a whole in the generality in which it is stated, above two sites
the general two-local case is open with the missing step named, and two cited steps — the soft argument
(implicit function theorem plus compactness) and the Tarski-Seidenberg use — are not discharged.
Ledger check (§11.5): `grep math-lean-core $ARL/runs/registry.jsonl` -> 0 hits.

THE QUESTION. Formalise in Lean 4 + Mathlib, in the order that closes the most: (a) the soft argument the
note cites for separation and the floor in `lem:separating` step (a) — finiteness is the HYPOTHESIS and must
not be smuggled in; (b) ONE headline theorem end to end in the generality in which the note STATES it, with
the reduced formulations already on record cited rather than redone; (c) either discharge the
Tarski-Seidenberg citation where it is used or replace it with a proved substitute and say exactly what
changed.

DELIVERABLES. (1) Compiling Lean sources in the run's `lean/` directory, with the build run inside the run
and its output recorded. (2) For each formalised statement, the note's label it corresponds to and the exact
list of hypotheses carried, including the implicit ones. (3) The missing step for the general two-local case
named precisely, as a Lean statement that is not yet discharged. (4) An honest per-statement status —
kernel / only-statement / not-attempted — with the failing goal printed for anything not kernel.

BOUNDARY. Statement-level formalisation is NOT a proof: every claim carries its kernel status, and `sorry` is
never silent — it is reported with its count and its location.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: five claims passed every Lean channel (lean_kernel, lean_statement_fidelity, lean_obligations) at kernel scope, verified=5 failed=0 open=0; the sources compile inside the run with 0 warnings by grep -c 'warning:' and 0 sorry/admit/axiom by scripts/hypotheses.py
- the criterion discharged by: C1, C2, C3, C4, C5 (kernel scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1--C5 frozen; G3 artifacts/out/HYPOTHS.json; G4 ar verify 5/5; G5 review/REVIEW.md; G6 C1--C5; G7 ar anchor --met

## What the run established

The soft argument of lem:separating step (a) is kernel with finiteness carried as a hypothesis and with a kernel refutation that compactness does not supply it; the implicit-function half is kernel via Mathlib's inverse function theorem; thm:isingchain is kernel end to end at its reduced formulation with the on-record reductions cited; the Tarski-Seidenberg use is replaced by a proved substitute with the change stated exactly; and the general two-local missing step is named as a Lean Prop that is not discharged.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
