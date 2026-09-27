# Run 2027-08-29-masa-clause-rescope

| | |
|---|---|
| opened | 2026-09-25T12:30:57+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-fielded-counts-clause-rescope` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T12:32:59+08:00 |

## The question, verbatim

> FROZEN QUESTION — fielded-counts-clause-rescope
id: 2027-08-29-masa-clause-rescope
Lane: symbolic (frozen 2026-09-25 12:46 local, 15H WAVE 22 -- an AIMED wave, `CAMPAIGN-15H.md` section 11).
Source: the THREE-PARTIAL pattern of the same clause, named by run 2027-08-16-masa-fielded-critical-gen (row (LL)) -- not a landed row's residue in the residue-loop sense.

Moves distance row: 2 (the finiteness/density half, 15% weight, 80% complete), with a secondary effect on row 1
through the fielded line. Expected delta +3 to +5, and the delta is mostly RECOVERED RATHER THAN ADDED: the same
clause has now consumed three runs for the same undelivered numeral.

WHY: the clause "the general per-datum fielded counts at lambda^2 in {1/4,1/2,1}" is recorded PARTIAL THREE
TIMES -- runs 2027-07-04-masa-fielded-at-lambda (slug fielded-census-counts-at-lambda, row (KG)),
2027-08-06-masa-fielded-critical (slug fielded-critical-set, row (KU)) and 2027-08-16-masa-fielded-critical-gen
(slug fielded-critical-general-computation, row (LL), this window) -- and each time the SAME
obstruction is named: per datum, the global maximiser of F on P^2 x P^2. The last of the three made that
obstruction ACTIONABLE (the inner step is an explicit 2x2, so the residue is a ONE-dimensional elimination in v,
not an open two-dimensional search) and added an exact degeneracy criterion, but the numeral is still not
delivered. *** A CLAUSE THAT DRAWS THREE PARTIALS WITH AN UNCHANGING OBSTRUCTION IS EVIDENCE ABOUT THE CLAUSE,
NOT ONLY ABOUT THE RUNS. *** Deciding that here is cheaper than a fourth attempt.

DELIVERABLES:
(1) Decide whether the clause as written is ACHIEVABLE with the machinery the campaign has, and say so
    explicitly -- YES, NO, or NOT DECIDABLE FROM THE RECORD with the reason.
(2) If it is not achievable as written, state the CLAUSE THAT IS: the strongest deliverable the three runs'
    machinery actually reaches (for instance a criterion, a certified bound, or counts on a declared sub-box),
    with its exact scope, and say what would have to be added to reach the original clause.
(3) Reconcile the accounting: say exactly what rows (KG), (KU) and (LL) each delivered, what remains, and
    whether the repeated PARTIAL should be recorded as one open item or three.
(4) MANDATORY CONTROLS (reproduce): the field-free critical set 1441 = 1+0+480+960 against 18242; the rank split
    19683 = 1+338+7536+11808; the M0 slice max(1, 2 lambda^2) switching at lambda^2 = 1/2; M_a/M_b sharing
    diag(1,0,0) with maxima 1 and 3/2; and the exact degeneracy criterion NOT(|Mv|^2 = lambda^2 AND (Mv)_3 = 0).

HONEST BOUNDARY: this is a question about the SCOPE OF A CLAUSE, not a new theorem, and "the clause is not
achievable, here is what is" is a COMPLETE answer; do NOT edit the note, the freeze files or the queue -- report
to the orchestrator, since retiring or narrowing a clause is the orchestrator's call; never report
min_i rho_i <= 0 as a failure of the drop; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the artifact recomputes the five mandatory controls (rank split, 1441 = 1+0+480+960 against 18242, the M0 slice, M_a/M_b, and the degeneracy criterion re-verified on declared triples with 0 violations), reads the ledger last terminal for each of the three runs (all PARTIAL) and their own claim ids (15 between them), and states the three verdicts with their reasons: the clause as written is NOT achievable with the campaign declared machinery, the achievable clause is the field-free counts plus the criterion plus the bound with sub-box counts reachable by exact root isolation, and the three PARTIALs should be recorded as ONE open item
- the criterion discharged by: C1,C2,C3,C4,C5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C5 frozen; G3 artifacts/out/FCR.json; G4 ar verify 5/5; G5 review/REVIEW.md; G6 C1-C5; G7 ar anchor --met

## What the run established

the three-PARTIAL clause is decided as a clause: it is NOT achievable with the campaign machinery (3 runs, 1 unchanged obstruction, 0 devices built), the achievable clause is named with its exact scope (field-free counts + criterion + certified bound; a per-datum elimination is what is missing), and the three partials are reconciled as ONE open item carrying 15 delivered claims
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
