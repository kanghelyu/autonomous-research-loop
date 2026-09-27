# Run 2027-09-16-masa-dividing-line-dimension

| | |
|---|---|
| opened | 2026-09-25T13:32:49+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-dividing-line-higher-dimension` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T13:37:43+08:00 |

## The question, verbatim

> FROZEN QUESTION — dividing-line-higher-dimension
id: 2027-09-16-masa-dividing-line-dimension
Lane: symbolic (frozen 2026-09-25 13:31 local, 15H WAVE 28 — an AIMED wave per `CAMPAIGN-15H.md` section 11).
Source: the argument of row (ME) that makes its characterisation a TAUTOLOGY — an argument about R — and the named limit of row (MC)'s declared description language. This is a row-implied shape, not a residue.

Moves distance row: 2 (the finiteness/density half: "the same statement on classes outside those two") and,
through the container criterion, row 1's device route. Expected delta +3 to +6, with an upside: if the answer is
negative this row reports that a line the campaign has spent rows on is an artefact of working in R.

WHY, AND IT IS THE SHARPEST OPEN SHAPE IN THE RECORD: row (ME) could not establish necessity, and the reason it
gave is not a failure of search — ON R A SEMIALGEBRAIC SET IS A FINITE UNION OF POINTS AND INTERVALS, so "finitely
many components" and "semialgebraic" AGREE on all nine declared objects and the characterisation would be a
TAUTOLOGY. That argument is dimension-1. In R^2 and above a semialgebraic set is NOT a finite union of points and
intervals (a curve is the immediate example), so the hypothesis and semialgebraicity can DISAGREE there, and the
whole dividing line — rows (LY), (LL)-adjacent work, (MD), (ME) — may be a statement about R rather than about
definability. Nobody has asked.

DELIVERABLES:
(1) Decide whether the hypothesis "finitely many connected components" and semialgebraicity still AGREE in a
    declared dimension >= 2 — exhibit an object where they DISAGREE (a definable set with finitely many components
    that is not semialgebraic, or a semialgebraic set failing the hypothesis) — or prove they agree there too, with
    the argument's dimension dependence made explicit. BOTH OUTCOMES ARE FIRST-CLASS, and the NEGATIVE one is the
    more valuable: it would say the line is dimension-1 material.
(2) Say what the answer does to rows (LY), (MD) and (ME): name the rows whose verdicts are DIMENSION-DEPENDENT and
    say in what direction, and whether any of them must be re-scoped rather than corrected. State explicitly whether
    row (ME)'s TAUTOLOGY argument survives outside dimension 1, since that is the argument the whole chain rests on.
(3) MANDATORY CONTROLS (reproduce): the nine-object flag table of rows (MD)/(ME) with its zero disagreements and
    its zero violations; the three refuted-countability witnesses ({1/n : n >= 1}, the rationals in [0,1], the real
    algebraic numbers in [0,1]); the two refuted weakenings ((0,1) union Q for finitely many isolated points, and
    {1/n} union (0,1) for countably many components); and the Cantor-union-(2,3) witness.

HONEST BOUNDARY: a declared dimension and a declared class of objects, both declared BEFORE the verdict; agreement
or disagreement at one dimension implies nothing at another, so confine every conclusion to the dimension you
tested; a negative finding here does NOT retire rows (LY)/(MD)/(ME) — it SCOPEs them, and saying which is the
deliverable; never report min_i rho_i <= 0 as a failure of the drop; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the hypothesis and semialgebraicity DISAGREE outside dimension 1, and the answer SCOPEs the chain rather than correcting it. (1) DIMENSION 1: the agreement is a tautology -- a connected subset of R is an interval, so finite components and semialgebraicity are the same condition; carried on the nine-object table with 0 disagreements AND put on exact arithmetic (8 declared subsets of R with their component counts PINNED in advance; the routine reproduces all 8 with 0 violations, all finite unions of points and intervals hence semialgebraic). (2) DIMENSION 2, THE DISAGREEMENT: E = graph of exp over [0,1] is a continuous injective image of [0,1], hence connected with EXACTLY ONE component -- the hypothesis is satisfied -- and E is NOT semialgebraic, certified twice: (A) growth separation, if p(x,e^x) = 0 for all x with top index j0 then a_j0(x) = -sum_{j<j0} a_j(x) e^{(j-j0)x} tends to 0 while |a_j0(x)| diverges, so no non-zero polynomial vanishes on E, so the Zariski closure of E is R^2 (dimension 2) while a semialgebraic set of dimension at most 1 in R^2 has closure of dimension at most 1; the certificate swept over 8 declared candidates with 0 violations and 8 non-zero top layers; (B) the pure-y part corroborated exactly, a Vandermonde product at distinct declared rational abscissae cannot vanish. (3) THE DIRECTION: only ONE half is dimension-free -- semialgebraic implies finitely many components holds in every dimension (checked on 8 declared semialgebraic instances of R^2 with pinned counts, 0 violations) -- so the equivalence breaks only by failing to imply semialgebraicity, and the DIRECTION OF THE FAILURE FLIPS: in dimension 1 necessity is vacuous, in dimension 2 necessity survives and SUFFICIENCY is what dies. (4) THE RESTORATION REFUTED: E-prime = E UNION [2,3]x[2,3] is Zariski-dense, NOT null (measure at least 1), has finitely many components (exactly 2) and is NOT semialgebraic, because E-prime INTERSECT [0,1]x[0,1] IS exactly E since the square sits at distance at least 1 -- so (dense AND not null AND finitely many components) implies semialgebraic FAILS in R^2 and row (MD)'s restoration is dimension-dependent. (5) THE SCOPING VERDICT: (LY) is DIMENSION-INDEPENDENT (its safety direction and its finitely-many-isolated-points certificate hold in every dimension via the component count; its mechanism should be restated as the component count rather than as a finite union of points and intervals); (MD) is re-scoped and refuted above dimension 1; (ME)'s TAUTOLOGY ARGUMENT DOES NOT SURVIVE outside dimension 1, so its verdict is scoped to R. rows_corrected = 0, rows_rescoped = 2, tautology_survives = 0. Controls reproduce: the nine-object table 0 disagreements, the three countability witnesses, the two refuted weakenings, Cantor-union-(2,3) not null with measure at least 1, the {1/n} rank check 10/10 at K = 3..12, gaps 8/8 positive. PROCESS DISCLOSURES: (a) the first registration carried the phrase 'the proof mechanism' in a gaps field and the proof-word pre-screen refused the run, in the fourth distinct variety of that defect; add-claim only appends and a run id is never reused, so the stale line was removed with the engine's own claims writer and the corrected claim re-registered through add-claim so the screen ran on the corrected text; (b) probe_sensitivity FAILED the first battery on all six claims because the script looked for a --probe argument while the engine perturbs through AR_PROBE=1 -- the run then DECLARED its probe transform (extending every declared family: 12 subsets, rank sweep to K = 20, 16 gaps, 16 candidates, 11 instances) and all ten checks still hold while every numeral moves; (c) the artifact's first component routine merged two open intervals sharing an endpoint, an accuracy defect found and repaired with the expected counts pinned so it cannot return silently.
- the criterion discharged by: C1,C2,C3,C4,C5,C6 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C6 frozen; G3 artifacts/out/DLH.json; G4 ar verify 6/6; G5 review/REVIEW.md; G6 C1-C6; G7 ar anchor --met

## What the run established

the dividing line is dimension-1 material: a one-component non-semialgebraic witness (the graph of exp) breaks the equivalence above dimension 1, the surviving half is necessity so the direction of the failure flips, the restoration of row (MD) is refuted in R^2 by an augmented declaration, and rows (LY)/(MD)/(ME) are scoped rather than corrected
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
