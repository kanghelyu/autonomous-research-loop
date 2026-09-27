# Run 2027-08-12-masa-quartic-degeneracy

| | |
|---|---|
| opened | 2026-09-25T11:49:12+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-quartic-degeneracy-locus` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T11:52:00+08:00 |

## The question, verbatim

> FROZEN QUESTION — quartic-degeneracy-locus
id: 2027-08-12-masa-quartic-degeneracy
Lane: symbolic (frozen 2026-09-25 16:35, 15H WAVE 18).
Source: residue of run 2027-08-01-masa-offaxis-family (note row (KJ)).

WHY: row (KJ)'s stationarity quartic W(r) = lambda^2(c+sv r)(sv-cr)(1+r^2) + r(s1+s3 r^2)(s3-s1) has a
VANISHING r^2 coefficient, which is why the anti-parallel family reduces as cleanly as it does. That vanishing
has never been explained as a property -- it is stated as a computed fact about one datum's polynomial.

DELIVERABLES:
(1) Say exactly WHY the r^2 coefficient vanishes, from the definitions of the anti-parallel family, and whether
    it vanishes identically or only on a sub-locus of the declared box.
(2) If only on a sub-locus, give that locus exactly and the count of declared data on it.
(3) Say what the vanishing buys: whether it is what makes the degree-4 minimal polynomials of row (KN) take the
    form they do, or whether the two facts are independent.
(4) MANDATORY CONTROLS: reproduce W(r) with its vanishing coefficient and its -(1/25) Q relation at row (JZ)'s
    witness; reproduce F(v,v) = F(-v,v); reproduce row (KN)'s four polynomials.

HONEST BOUNDARY: a declared family and box; "the two facts are independent" is an acceptable answer; report
min_i rho_i <= 0 never as a failure of the drop.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the freeze is answered at symbolic scope: the r^2 coefficient of the anti-parallel stationarity quartic W is the ZERO POLYNOMIAL in (c, sv, s1, s3, lambda^2) -- an identity of the family, not a sub-locus condition -- with mechanism P_0 = -P_2 for the field factor (c+sv r)(sv-c r) and an odd second summand, and companion identity w_4 + w_0 = 0; and the declared mu experiment shows W + mu r^2 keeps Res_r(W, fn - t fd) of degree 4 and irreducible in all four off-axis directions for mu in {0, 1, 1/7, -1, 2/3}, so the vanishing is NOT what makes row (KN) minimal polynomials take that form -- the two facts are independent in that structural sense. All five claims passed the battery (verified=5 failed=0 open=0)
- the criterion discharged by: C1, C2, C3, C4, C5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C5 frozen; G3 artifacts/out/QDL.json; G4 ar verify verified=5 failed=0 open=0; G5 review/REVIEW.md; G6 C1-C5; G7 ar anchor --met

## What the run established

The vanishing r^2 coefficient of the anti-parallel quartic W is an identity in the parameters (mechanism: the two field factors are reverses, so P_0 = -P_2 and P(r)(1+r^2) loses r^2; the other summand is odd), with w_4 = -w_0; and it is NOT what makes row (KN) minimal polynomials degree 4 -- the declared mu experiment keeps degree 4 and irreducibility for every mu != 0
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
