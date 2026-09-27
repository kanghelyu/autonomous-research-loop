# Run 2027-09-26-masa-ladder-closed-form

| | |
|---|---|
| opened | 2026-09-25T14:58:13+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-klocal-ladder-closed-forms` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T15:17:41+08:00 |

## The question, verbatim

> FROZEN QUESTION — klocal-ladder-closed-forms
id: 2027-09-26-masa-ladder-closed-form
Lane: symbolic (frozen 2026-09-25 15:02 local, 15H WAVE 36 — an AIMED wave per `CAMPAIGN-15H.md` section 11).
Scope: symbolic (combinatorial). Kernel grade is a bonus; declare what the claims actually reach.
Moves distance row: 1 as the margin half's completion (row (FA) assembles the drop half from the ladder), and
it is the weakest component of the distance table's row 4 (general `K`-local) at 40%. Expected delta +4 to +6.
Source: lane L1's draft D5 in `assessments/NEXT-WINDOW-QUESTIONS-L1.md`, from runs `2027-03-24-masa-klaws-general`
(that lane) and the one-term `klocal-k-laws-proof`. Frozen as drafted.

WHY: the margin half is already structurally solved for `n <= 3` and several `K`, and what stands between that
and a general statement is the two closed forms -- a binomial count for the non-positive-margin family, and a
tie classification for the no-positive-modulus family. A closed form is what turns an enumerated ladder into a
theorem at every `n`, and the value here is structural rather than numeric: a count decided by enumeration at
six rungs is exactly the shape of claim that looks proved and is not.

DELIVERABLES:
(1) The exact closed form of the **non-positive-margin** count. The census says it is
    `3^{Kn} * 3 * #{(m,coef) : m^2 <= (2sqrt2 - 1) * sum(coef)}` -- a binomial count. Decide it in closed form,
    and say what the `3^{Kn}` factor counts and why the multiplier is `3`.
(2) The exact closed form of the **no-positive-modulus** count, together with the tie classification it needs
    (the census suggests it depends on the coefficient multiset and on the coincidence pattern of the direction
    tuples -- state the dependence exactly, or exhibit the pair of ladders whose counts differ with equal
    multisets).
(3) MANDATORY CONTROLS: reproduce the enumerated counts at every rung the two runs computed (`n = 1, 2, 3` and
    the several `K`); reproduce the earlier ladder identities the two runs established; and state for each
    formula the first rung at which it is checked beyond the rungs used to guess it -- a closed form fitted to
    the same data it is checked against is not a check.

HONEST BOUNDARY: a declared ladder -- declared `K`, declared coefficient multisets, declared direction tuples --
not all `K`-local terms. A closed form that holds on the enumerated rungs and is not proved for general `n`
must be reported as a conjecture with its evidence, never as a theorem. `thm:generic` stays conditional on
`(RH)`. Report `min_i rho_i <= 0` never as a failure of the drop.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 5 of 5 registered claims passed every channel the engine offers at symbolic scope; the frozen criterion is discharged
- the criterion discharged by: F1,F2,F3,F4,F5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 F1-F5 frozen; G3 artifacts/out/MARGIN_CF.json + N1_CONTROL.json + NPM_N2.json + TIE_CENSUS.json; G4 ar verify verified=5 failed=0; G5 review/REVIEW.md; G6 F1-F5; G7 ar anchor --met

## What the run established

The (K,n) K-ladder's margin count is closed: margin = 3^(Kn+1) N_n with N_n = 2^(n+1)-2-n-C(n,2); the n=2 tie count is 6K(4*3^K-K-4) as a tested conjecture; the tie count is not decided by (K,n) and the coefficient multiset, witnessed by the equal-multiset pair 0/3 vs 2/6.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
