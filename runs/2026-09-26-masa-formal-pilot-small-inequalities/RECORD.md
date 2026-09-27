# Run 2026-09-26-masa-formal-pilot-small-inequalities

| | |
|---|---|
| opened | 2026-09-26T10:14:09+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-formal-pilot-small-inequalities` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-26T10:14:10+08:00 |

## The question, verbatim

> Raise a hand-picked subset of the 81 tier-B formalisation candidates (universal statements, no declared box, no `formal` declaration) to kernel grade, and MEASURE the real cost per candidate. The gap is measured at assessments/FORMALISATION-GAP-2026-09-26.md; the four substance sentences S1--S4 are in tooling/freeze/formal-pilot-small-inequalities.txt, which is the first freeze in this campaign to carry them. Criterion: 5 declarations in lean/PilotSmall.lean with sorry=admit=axiom=0, a compile with exit 0 and no output, the measured wall clock, and an explicit statement of what the pilot does not establish.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: all four deliverables produced: the Lean file compiles clean with 5 declarations and sorry=admit=axiom=0; the compile exit 0 with no output; the cost is measured (5 s cold, 4 s warm, 1 of 5 proofs needing one fix); and the four things the pilot does not establish are stated in the freeze and in the report. The frozen criterion demanded no more than a measured cost and a working path, and both are in hand
- the criterion discharged by: lean/PilotSmall.lean (5 declarations, kernel channels), with the cost measured in assessments/FORMALISATION-PILOT-2026-09-26.md
- gates and the evidence cited for each: light-process; the four substance sentences S1--S4 are carried by the freeze file and were verified present by tooling/check-substance.py --strict (1 covered, 0 missing, rc=0). NOTE the four headlines' C1--C5 do not apply: this pilot formalises 5 of 81 candidates and says so

## What the run established

The binding cost of raising a tier-B candidate is NOT the proof assistant: Mathlib is prebuilt and the whole file compiles in 4-5 s. The cost is (a) pinning the statement faithfully and (b) the proof search - and (a) is the one the campaign's fidelity channel has already caught 6 times (too_weak). Recommendation: raise the candidates whose statement the campaign already pins verbatim, keep the fidelity round-trip mandatory, and leave the 519 declared-box censuses alone. This is the first run whose freeze carries S1--S4 and therefore the first that reaches SOLVED under the reading WORKFLOW.md states.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
