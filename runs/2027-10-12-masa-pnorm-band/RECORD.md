# Run 2027-10-12-masa-pnorm-band

| | |
|---|---|
| opened | 2026-09-25T19:47:02+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-math-pnorm-band` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T20:32:56+08:00 |

## The question, verbatim

> FROZEN QUESTION — math-pnorm-band
id: 2027-10-12-masa-pnorm-band
Lane: symbolic (numeric where it must be, with certified enclosures).  Scope: symbolic.
Moves: **companion B's norm boundary (note `2527-2533`) and the letter's part 5**: for `p > p*` the corner
reduction fails on a band `(a_p, sqrt(p-1))` whose UPPER end is proved norm-independent while the LOWER end
`a_p` is not determined, and `p* = 3.76897425990998` is quoted as a decimal with no characterisation.
Ledger check (§11.5): `grep math-pnorm-band $ARL/runs/registry.jsonl` -> 0 hits.

THE QUESTION. (a) Determine the lower end `a_p` of the failure band EXACTLY as a function of `p`, or prove a
certified enclosure sharp enough to decide the band's endpoint at the declared `p` values. (b) Characterise
`p*`: its defining equation, and its algebraic status — if algebraic, the minimal polynomial and degree; if
not, a certified proof of non-algebraicity of degree `<= N` — and state exactly what fails on each side.
(c) Decide whether the band is empty for some `p` (the upper end `sqrt(p-1)` holds for every real `p >= 1`,
odd included: already proved, reproduce it as a control).

DELIVERABLES. (1) `a_p` exactly, or the certified enclosure with the interval arithmetic that certifies it,
plus the criterion that identifies the endpoint. (2) `p*`'s defining equation and its algebraic status with
the certificate. (3) The two routes (criterion-level and definition-level) agreeing at every declared `p` in
a declared set. (4) Controls: the corner ratio `2^{(p-1)/p}` reproduced exactly (it is `1` at `p = 1` and
`2^{3/4}` at `p = 4`), and `sqrt(p-1)` reproduced as the upper end.

BOUNDARY. If `a_p` is only enclosed, the enclosure must be certified and its width stated; an enclosure is
not an equality, and the paper-facing sentence carries the interval.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 5 of 5 claims passed every channel (C2 at kernel strength, C1/C3/C4/C5 at symbolic strength), G7 discharged by all five, and the anchored criterion's clauses are each carried by a verified claim
- the criterion discharged by: C1, C2, C3, C4, C5 (C2 kernel; C1, C3, C4, C5 symbolic)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C5 frozen; G3 artifacts/out/{BAND,PSTAR,EMPTY,CE_BAND,CE_EMPTY}.json; G4 ar verify verified=5 failed=0 open=0; G5 review/REVIEW.md; G6 C1-C5; G7 ar anchor --met --claims C1,C2,C3,C4,C5

## What the run established

At every declared p the two-site p-norm failure band's lower end a_p is determined by two independent routes agreeing to 4e-41, exactly (an explicit integer elimination polynomial with an exact Sturm isolation) at each declared integer p and as a certified interval of width under 1e-40 elsewhere; the upper end reproduces sqrt(p-1); the corner ratio reproduces 2^((p-1)/p); p* is the unique root of 2^(p*-1) = (p*-1)^(p*/2), enclosed in an interval of width 7.3e-41, non-rational by an elementary descent and non-algebraic by the cited Gelfond-Schneider step; and emptiness is decided at each declared p with interval-certified witnesses, on a declared box.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
