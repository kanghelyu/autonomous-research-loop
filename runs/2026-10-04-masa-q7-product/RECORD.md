# Run 2026-10-04-masa-q7-product

| | |
|---|---|
| opened | 2026-10-04T02:48:07+08:00 |
| agent | trae |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/andy-lyu/TRAE/masa-selection-2026-09-20/records/q7-operational-product` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-10-04T02:51:54+08:00 |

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
- terminal reason: Submission gates 2 and 3 are discharged (a new, built, rendered product with per-claim sha256 pins and the n>2/general-generator boundaries at the point of use). It is PARTIAL, not SOLVED, because this is not submission readiness: the venue/length/figure work and the author's submission decision remain, and no new mathematics was created. The plan's other obligations (Q3/M3 wall slice, Q5/M4, Q2, Q8/P7, the 34 formalisation items) are untouched.
- the criterion discharged by: Q7/W operational paper product: papers/operational-noise-determination/{main.tex,main.pdf,PROVENANCE.md} carrying Lemma 1 and Props 1-9/Cor 1 of the operational claim map, with the literature gate's verdict applied (N1, PKP=0 mechanism and identifiability failures as cited background; new core = exact datum kernels + exact K_eff + Duhamel window + finite-resolution threshold)
- gates and the evidence cited for each: 3 pdflatex passes, exit 0, 0 errors, 0 undefined refs, main.pdf 4 pages with all 8 sections and Appendices A/B; every claim pinned by full sha256 re-verified in-run; independent audit PASS-WITH-CAVEATS with two real overclaims found and fixed and no strengthening elsewhere; papers/letter, companion-a, companion-c and hook verified untouched today; no push, no submission

## What the run established

Built the operational (noise-determination) paper as a real product, closing the second and third named submission gates. The product binds only already-certified records, marks the calibrated parts (alive-mode leakage, threshold) explicitly, and restates the n>2/general-Lindblad/nonnormal boundaries at the point of use. The independent audit found two overclaims in the abstract and in the finite-resolution proposition (calibrated content presented as proved); both were fixed and the product rebuilt. No existing manuscript was edited.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
