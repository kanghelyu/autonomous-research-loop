# Run 2027-06-24-masa-resolvent-audit

| | |
|---|---|
| opened | 2026-09-25T08:22:08+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-resolvent-factor-selection-audit` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T08:28:36+08:00 |

## The question, verbatim

> FROZEN QUESTION — resolvent-factor-selection-audit
id: 2027-06-24-masa-resolvent-audit
Lane: symbolic (trust / V-line).

WHY: the SAME resolvent-factor selection trap has now been hit TWICE in the rank-3 track. Run
2027-06-11-masa-rank3-minpoly (note row (IP)) warns that selecting the factor of Res_y(p(y), p(y+x)) by "the
largest difference" returns lambda_1 - lambda_3 instead of lambda_1 - lambda_2; and run
2027-06-15-masa-rank3-radical (note row (IV)) then found that the trap was in fact ENTERED in (IP)'s own
artefact on three classes. Row (IP) now says the trap is "confirmed empirically", which makes it a pattern
rather than an anecdote -- and nothing has yet checked whether any OTHER run's polynomial-selection column
fell into it.

DELIVERABLES:
(1) Audit every run artefact in the campaign that records a polynomial obtained by selecting an irreducible
    factor of a resolvent or resultant, and for each such column verify by an EXACT test (non-zero remainder)
    that the recorded polynomial actually vanishes at the intended quantity.
(2) List every mis-selection found, with the class, the recorded polynomial, the intended quantity, and the
    true polynomial; state explicitly which rows of the note, if any, carry a numeral derived from a
    mis-selection.
(3) MANDATORY CONTROLS: the three known mis-selections reproduced as found objects -- x^3-7x-7, x^3-21x-7 and
    x^2-8 for the classes (5,6,1), (6,5,1), (6,10,4), where the true minimal polynomials of lambda_1-lambda_2
    are x^3-7x+7, x^3-21x+7 and x^2-2; and (7,7,1) reproduced correctly as x^2-4x-4 for delta = 2+2 sqrt2.

HONEST BOUNDARY: this is an audit of RECORDED SELECTIONS, not a new computation of the mathematics --
recompute the verification from the definitions and do not import an audited run's script; classification is
not refutation, and a mis-selected factor that no note numeral depends on must be reported as harmless; state
which artefacts you could not audit and why; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the resolvent-factor selection trap is audited across every candidate recorded polynomial column: with the intended quantity delta = 2c* = lambda_1 - lambda_2 recomputed from the definitions, row (IP)'s minpoly_of_delta column has exactly THREE failing entries ((5,6,1) x^3-7x-7, (6,5,1) x^3-21x-7, (6,10,4) x^2-8, each with a non-zero remainder and each equal to the minimal polynomial of lambda_1 - lambda_3), while row (IV)'s column (16 entries), the bottom-repeat table (10) and the sub-box ordering sweep (15) are clean; the degree-8 artefact records a verified exact factorisation of its resolvent cubic and the eliminant artefacts record closed forms and a value, none of which is a selection. A separate record defect is reported: the bottom-repeat table's declared columns are shifted (the c_star field holds delta = 2c*).
- the criterion discharged by: R1, R2, R3, R4 (symbolic)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 R1-R4 frozen; G3 artifacts/out/RESAUDIT.json; G4 ar verify 4/4 verified, 0 failed; G5 review/REVIEW.md; G6 R1-R4; G7 ar anchor --met

## What the run established

The resolvent-factor selection trap is entered in exactly one recorded column -- row (IP)'s minpoly_of_delta, on three classes (5,6,1), (6,5,1), (6,10,4) -- and nowhere else in the campaign's audited artefacts; no note numeral is derived from a mis-selection, and the trap's arithmetic is isolated: the recorded polynomials are the lambda_1 - lambda_3 minimal polynomials x^3-7x-7, x^3-21x-7, x^2-8 against the true x^3-7x+7, x^3-21x+7, x^2-2.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
