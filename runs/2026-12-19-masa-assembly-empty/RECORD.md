# Run 2026-12-19-masa-assembly-empty

| | |
|---|---|
| opened | 2026-09-24T16:58:23+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-assembly-empty-general` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T17:05:38+08:00 |

## The question, verbatim

> Row `assembly-regime-thin` proves the assembly regime is EMPTY on the certified graph family. Is it empty on arbitrary graph data -- arbitrary `N`, arbitrary edge set `E`, arbitrary positive couplings `c_e`, arbitrary uniform field with `beta/alpha > 3/4` -- or does leaving the certified datum create a non-empty assembly regime? Declare the box or the full parameter domain first, then decide it exactly (not by sampling): give the exact boundary of the assembly regime in the data, or the theorem that the regime is empty on the domain stated.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertions (A1,A2,A3) passed every verification channel at symbolic strength; the frozen question's dichotomy is answered on the declared box: the assembly regime is exactly the coupling origin, graph-independently, so leaving the certified datum creates no non-empty regime, and the single escape alpha = 0 is outside the box
- the criterion discharged by: A1, A2, A3 (symbolic scope; exact-rational channel scripts/asm_check.py)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 A1,A2,A3 frozen; G3 artifacts/out/ASM.json; G4 ar verify 3/3 verified at symbolic; G5 review/REVIEW.md; G6 A1,A2,A3; G7 ar anchor --met

## What the run established

On the declared box (arbitrary N, arbitrary edge set E, positive couplings, uniform field (beta,0,alpha) with beta/alpha > 3/4, rank-one zz edges) the assembly regime is exactly the coupling origin {c : sum_e c_e^2 = 0}: the first conjunct is psi(field tuple) = zeta^4 sum_e c_e^2 with zeta^2 = alpha^2/(alpha^2+beta^2) > 0, so every c_e must vanish, graph-independently; the origin is in the regime because conjunct (ii) holds trivially at c = 0 and conjunct (iii) holds on the whole box, since c* - (alpha^2+beta^2) = -(3alpha-4beta)(28alpha-171beta)/384 with the cleared quadratic (4t-3)(171t-28) whose roots are exactly 3/4 and 28/171. The only escape is alpha = 0 (field along the coupling axis), which the box excludes
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
