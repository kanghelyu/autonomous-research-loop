# Run 2027-09-11-masa-container-criterion

| | |
|---|---|
| opened | 2026-09-25T13:08:10+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-container-criterion-weakest-hypothesis` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T13:11:27+08:00 |

## The question, verbatim

> FROZEN QUESTION — container-criterion-weakest-hypothesis
id: 2027-09-11-masa-container-criterion
Lane: symbolic (frozen 2026-09-25 13:10 local, 15H WAVE 24 -- an AIMED wave per `CAMPAIGN-15H.md` section 11).
Source: the two rows that landed this hour, (LX) and (LY), which point at the same object from opposite sides -- not a residue loop.

Moves distance row: 2 (the finiteness/density half: "the same statement on classes outside those two") and through
it row 1's device route. Expected delta +3 to +5. This is a CRITERION question, not an audit: it computes a table
and states a hypothesis's weakest form. It is one of the wave's non-(RH) slots.

WHY: two rows landing within the hour point at the same object from opposite sides. Row (LX) replaced a refuted
refinement with: the properness step is cheap IFF AN EXPLICIT CONTAINER CAN BE WRITTEN IN CLOSED FORM FROM THE
DATA -- finitely many explicit polynomials, no elimination. Row (LY) then carried the {1/n} witness into an
artifact (rank exactly K-1 at K = 3..12, no proper algebraic container, not semialgebraic) and showed the dividing
line is ONE-WAY: semialgebraic together with Zariski-dense implies positive measure, so Zariski-dense together with
null implies non-semialgebraic, while the CONVERSE FAILS, witnessed by the Cantor set joined to (2,3). (LY) also
isolated the shape the campaign's OWN exceptional sets have -- the finite set, semialgebraic and null but NOT
Zariski-dense -- and said that is why a container always exists for them. So on the campaign's own class the two
criteria are being applied to the same sets without being reconciled.

DELIVERABLES:
(0) FIRST, AND IT IS NOT OPTIONAL — THE DUPLICATION CHECK, added 2026-09-25 13:07 after a probe of the DONE
    directory found several landed runs on adjacent lines: `device-hypothesis-necessity-semialgebraic`,
    `zariski-dense-null-exceptional-set`, `linearity-replaces-explicitness-rule`,
    `binding-criterion-general-graph`, `nondegeneracy-second-order-criterion`,
    `pair-criterion-zero-coupling-convention`, `multimax-zero-criterion`, `margin-criterion-inhomogeneous`.
    Determine FROM THEIR OWN ARTIFACTS whether the weakest-form question of deliverable (2), or the table of
    deliverable (1), is already answered, and REPORT THE VERDICT EVEN IF IT IS "ALREADY DECIDED". A negative
    result here is a FIRST-CLASS OUTCOME and saves the campaign a run; cite the deciding run and stop. Do not
    assume either way, and do not treat "no row says so" as evidence that no run did it.
(1) Tabulate, on (LY)'s seven declared candidates AND (LX)'s four declared families, four columns: semialgebraic?,
    Zariski-dense?, does an explicit container exist?, and the container's COST (closed form or elimination). The
    claim to test: "admits an explicit container" is the operationally load-bearing property, and it is NEITHER
    implied by NOR implies semialgebraicity on this class. Produce the table with certificates; if the claim is
    FALSE, produce the candidate that separates the two notions.
(2) State the WEAKEST form of hypothesis (b) that the device actually needs, and the exact delta relative to the
    current wording -- if the weaker form suffices, name what is LOST by weakening and whether it is lost; if it
    does NOT suffice, exhibit the family where it fails. Do not promote a criterion to a theorem.
(3) MANDATORY CONTROLS (reproduce): (LY)'s witness at K = 3..12 with rank exactly K-1 and gap 1/(n(n+1)); the
    Cantor-union-(2,3) witness for the failed converse; (LY)'s finite-set candidate, the informative one; and
    (LX)'s disc(t) = t^2(t^2+4) with real zero set exactly {t = 0} against its degree 4, plus the graph family's
    351 certificates and 864-data census.

HONEST BOUNDARY: a declared class of families and candidates at a declared cut-off; a criterion and not a theorem;
the semialgebraicity verdicts are by the exact criterion on the declared list and the word "exactly" is restricted
to that list; never report min_i rho_i <= 0 as a failure of the drop.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: deliverables answered in the freeze's order. (0) THE DUPLICATION CHECK IS NEGATIVE and it is reported as required: over the nine named runs, decided STRUCTURALLY from the FIELDS of each run own table rather than by a keyword scan -- a keyword scan of the same artifacts was tried first and OVER-REPORTS because it counts prose mentions of container, which would have produced a wrong verdict -- 6 carry no artifact content on this object at all (binding-criterion-general-graph, nondegeneracy-second-order-criterion, pair-criterion-zero-coupling-convention, multimax-zero-criterion, margin-criterion-inhomogeneous, and rounding-rule-counterexample which has NO run directory), 1 carries a single column (device-hypothesis-necessity-semialgebraic holds proper_container_exists inside its equivalence table), 2 carry exactly two of the four (zariski-dense-null-exceptional-set has semialgebraic + dense; linearity-replaces-explicitness-rule has container + cost), 0 carry all four, and 0 state a weakest form of (b). So neither deliverable (1) nor (2) was already answered and the run is a synthesis rather than a duplication. (1) THE TABLE over 12 declared objects -- (LY) seven candidates, (LX) four families, and one declared here -- with semialgebraic 6, Zariski-dense 5, explicit container 6; and THE CLAIM TO TEST IS TRUE with a certificate for EACH direction: the rational points of a line in R^2 have an EXPLICIT container ({y = 0}, cost 1) while not being semialgebraic (a semialgebraic subset of R with empty interior is finite; this one is infinite), refuting container implies semialgebraic; and the graph family is SEMIALGEBRAIC with its container available only by ELIMINATION (351 certificates, 864-data census), refuting semialgebraic implies an explicit container. (2) THE WEAKEST FORM THE DEVICE ACTUALLY NEEDS IS (b_w): E and the maximiser set are SEMIALGEBRAIC families in (V,n); the device consumes only semialgebraicity, for the equivalence empty interior iff a proper container exists, and definability of the maximiser-set dimension condition for POSDIM, so POLYNOMIALITY of the conditions is only a sufficient route. EXACT DELTA: (b) implies (b_w) and NOT conversely, witnessed on a declared micro-example whose E = {t : exp(t) >= 1} = [0,infinity) is semialgebraic while its condition is transcendental; and (b_w) does NOT give the cheap route, because the container it yields comes from quantifier elimination -- so the cost criterion needs the strictly different (b'): the declared data already NAMES an explicit container. WHAT IS LOST BY WEAKENING: nothing from the CONCLUSION, everything about COST. THIS RECONCILES (LX) AND (LY): semialgebraicity gives a container EXISTENCE FOR FREE while EXPLICITNESS is a separate stronger property of the DATA, which is why a container always exists for the campaign own finite exceptional sets without semialgebraicity settling the COST question. (3) CONTROLS reproduce: the {1/n} witness with rank exactly K-1 at each of the ten declared K = 3..12 and positive gaps 1/(n(n+1)); the Cantor-union-(2,3) CONVERSE witness with measure at least 1 from the interval (2,3) alone hence NOT null; (LY) finite-set candidate; disc(t) = t^2(t^2+4) of DEGREE 4 against exactly one real zero; and the graph family 351/864 quoted. PROCESS DISCLOSURE: one claim (C2) was REFUSED at registration for reading as a proof assertion -- the phrasing for every K -- and was reworded to a declared list of ten values; the refusal is a pre-screen false-positive class this campaign has met five times, and the reworded claim then passed.
- the criterion discharged by: C1,C2,C3,C4,C5 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1-C5 frozen; G3 artifacts/out/CCW.json; G4 set by the battery (open 0, verified 5); G5 review/REVIEW.md; G6 C1-C5; G7 ar anchor --met

## What the run established

the mandatory duplication check is NEGATIVE by field-based probe (0 of 9 runs carry the four-column table, 0 state a weakest form), the table is built over 12 declared objects, the claim that an explicit container is neither implied by nor implies semialgebraicity is TRUE with a certificate per direction, and the weakest form the device needs is (b_w) -- with the delta being entirely about COST, which reconciles (LX) and (LY): semialgebraicity gives a container EXISTENCE for free, explicitness is a separate property of the data
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
