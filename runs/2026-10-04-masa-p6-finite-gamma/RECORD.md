# Run 2026-10-04-masa-p6-finite-gamma

| | |
|---|---|
| opened | 2026-10-04T02:06:31+08:00 |
| agent | trae |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/andy-lyu/TRAE/masa-selection-2026-09-20/records/q6-noise-finite-gamma` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-10-04T02:15:58+08:00 |

## The question, verbatim

> Use Skill: autonomous-research-loop continue researching according to plan

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **PARTIAL**
- terminal reason: (not yet fixed)
- the criterion discharged by: P6 finite-resolution identifiability interface: ker L strictly inside ker D; alive modes drift at the exact P5 rates, frozen modes leak exactly zero; explicit resolution threshold Gamma >= J^2 T/eps (equal rates); the identifiable fixed set is ker L (non-maximal), so ker D is not identifiable as a fixed MASA at any finite Gamma
- gates and the evidence cited for each: exact SymPy kernels and K_eff rates + frozen-mode zero leakage; labelled numpy calibration for the exponential leakage, threshold and same-H discrimination; independent disjoint-session audit A,B,E proved as written, C,D,F with caveats, frozen zero leakage verified bit-exact

## What the run established

Closed the Q6 P3->P4->P5->P6 loop: the finite-resolution identifiable fixed algebra is ker L (not the MASA ker D), with an explicit resolution threshold and a falsifiable same-H discrimination; frozen modes leak exactly zero. Declared two-qubit model only. No manuscript change.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
