# Run 2026-10-04-masa-m7-singlestring

| | |
|---|---|
| opened | 2026-10-04T07:54:16+08:00 |
| agent | trae |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/andy-lyu/TRAE/masa-selection-2026-09-20/records/m7-singlestring` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-10-04T07:58:47+08:00 |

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
- terminal reason: Two elementary M7 steps (the fixed-site reduction inequality and the rank-one single-string bound) are kernel-certified and independently re-read. It is PARTIAL, not SOLVED: the operator-norm identifications (||xy^T||=||x||||y||, sigma_max=||T||) are asserted not proved, and the other M7 items remain open.
- the criterion discharged by: Lean carrier lean/lean/ar-run-masa-singlestring/C1.lean, namespace AR, import Mathlib: (1) inner_fixed_site: for unit u, (inner u (T v))^2 <= ||T v||^2 (the <= half of the fixed-site reduction); (2) rank_one_perterm: for unit n1,n2 and any x,y, (inner n1 ((inner y n2) • x))^2 <= ||x||^2 ||y||^2 (the single-string sharp bound, rank-one coupling x y^T).
- gates and the evidence cited for each: kernel compile via 'cd /home/andy-lyu/lean-mathlib4 && lake env lean <carrier>' EXIT=0 with 0 warnings/errors/sorry (transcript compile.out.txt, self-check grep -c warning: = 0); #print axioms (audit) only propext/Classical.choice/Quot.sound, no added axiom; no sorry/axiom/native_decide/heartbeat override; independent audit PASS-WITH-CAVEATS (faithful types, non-vacuous, equality and no-unit counterexamples given); caveats folded

## What the run established

Second M7 carrier: the fixed-site reduction inequality and the rank-one (single-string) sharp bound -- the two elementary steps of the site-by-site elimination used by every 4.4 criterion run; bound via 'claims carried' to records/ladder-single-string, records/corner-criterion, records/general-bound. Lean 4/Mathlib v4.35.0-rc2, import Mathlib, no sorry/axiom. Independent semantic rereading PASS-WITH-CAVEATS; the operator-norm identification (sharpness) is an explicit boundary and the 'maximum' prose is corrected to the proved <=. No product edited; no push, no submission. Open: operator-norm identifications and the other M7 items.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
