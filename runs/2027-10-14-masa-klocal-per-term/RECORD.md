# Run 2027-10-14-masa-klocal-per-term

| | |
|---|---|
| opened | 2026-09-25T19:49:19+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-math-klocal-per-term-charge` |
| status | open |
| terminal state | (not yet fixed) |
| closed | (not yet closed) |

## The question, verbatim

> FROZEN QUESTION — math-klocal-per-term-charge
id: 2027-10-14-masa-klocal-per-term
Lane: symbolic.  Scope: symbolic.
Moves: **companion A's general `K`-local hole** (note `2485-2496`, row (BP) L3): a general two-site term has
NO per-site factorisation, and the surviving route is the PER-TERM charge — a Frobenius-norm charge of
square-root order (row (L2)) — on which no theorem has been landed.
Ledger check (§11.5): `grep math-klocal-per-term-charge $ARL/runs/registry.jsonl` -> 0 hits.

THE QUESTION. On the surviving route, establish the per-term charge's law for a general `K`-local term on
the declared class: state the normal form, the modulus it produces, and its exactness (the sharp constant) —
or exhibit the exact obstruction that prevents the law, with its declared box and counts. Row (BP)'s L3
obstruction must be reproduced as the control: the factorisation route FAILS for a general two-site term, so
a claim that silently assumes factorisation is dead on arrival.

DELIVERABLES. (1) The normal form of the per-term charge as a proposition, with the class named. (2) The
sharp constant (or the exact obstruction), with the two routes agreeing on a declared box. (3) Controls:
row (L2)'s Frobenius-norm charge reproduced at its declared datum, and row (BP)'s L3 reproduced as the
negative control (the route that fails must be SEEN to fail here, by criterion, not by sampling).
(4) A statement of what the law gives at `K = 2` that the landed `K`-local results already give, so the
overlap is visible rather than double-counted.

BOUNDARY. `K > 2` is the target; the `K = 2` case is on record and is cited, not re-claimed.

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
