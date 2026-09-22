# Retrospective: run 2026-10-04-masa-rh-skeleton

- run closed: 2026-09-22T19:12 (engine terminal SOLVED, ledger `closed`)
- terminal state: SOLVED
- written by: the orchestrator of the run (inline; no sub-agent dispatched)
- written: 2026-09-22
- material read: `ISSUES.md`, `RECORD.md`, decisions ledger, `progress.log`,
  `archive/failures.jsonl`, `claims.jsonl`, the deliverable

## 1. What the run established

The skeleton of `(RH)` for a general interaction is kernel and the hypothesis is *reformulated*:
the per-site critical-point and Legendre conditions at a maximiser (P1), the passage from a strict
tangential gap to a **global** quadratic drop (P5), the drop as the exact certificate for
uniqueness modulo the per-site sign (P2), the quantitative openness of that certificate with radius
`2 eps / c` (P3), and the compactness step from local uniqueness to finiteness (P4). Five claims,
5/5 at kernel scope in the first battery pass, plus an independent numeric channel with four teeth.

**Would the claims answer the criterion as written before they existed?** Yes, and the criterion
(stamp `13460be3de8128f0`) names the five declarations, the three Lean channels, and an artifact
with four specific teeth — all delivered, and the discharge records the five ids. One honest
qualification: the criterion's third element (the teeth) was again where the work went, not the
claims — see §3.

## 2. Where the workflow cost time

* **Prototype before registering** again paid: the file was written, compiled (four local rounds)
  and weak-probed (all five declarations) before `ar init`, so the engine chain from init to SOLVED
  took 5.9 minutes with no compile round inside the battery and no re-registration.
* **The numeric artifact took three local rounds**, all in the *check*, not in the claims (§3). The
  discipline that paid was executing it locally before `ar exec`: two of the three defects were
  invisible in the code and obvious in the counts.
* No phase produced nothing; no gate was closed twice; VERIFY needed no repair.

## 3. What the run got wrong

* **The functional and the search were inconsistent in sign.** After switching the field functional
  to the form maximised at the sign families, the ascent's gradient still ascended its negative, so
  the search converged to the equatorial locus. What exposed it was the artifact's own report: `60`
  starts "at the maximum" *and* `0` sign families — a pair of counts that cannot both be right. The
  false verdict it would have produced: "the numeric channel verifies P2", when in fact it was
  maximising a different function.
* **A tooth that could not reliably bite.** The first version of tooth A searched for the violation
  of the inflated-constant bound by sampling tangential directions, which finds it only when the
  tangential spectrum is nearly degenerate: `75/300` instances detected. A tooth that fires a
  quarter of the time is a tooth that would let a broken check pass three times in four. Repaired by
  *constructing* the violating direction (the tangential eigenvector of the second eigenvalue):
  `300/300`.
* **A name typo** (`rng_unit` vs `rnd_unit`) cost one round, caught immediately by running the file.

The pattern is the same one the ledger has now recorded three runs in a row
(`2026-10-02-masa-thin-exception`, `2026-10-03-masa-onebody`, this run): the defect is in the
*check*, not in the claim, and it is exposed by a count that the check itself prints. The new
element this time: "construct the near-miss" is not enough — the construction must be **exact** (the
second eigenvector, not a sample near it).

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| functional/gradient sign mismatch in a check | workflow (artifact discipline: the check's own counts must be internally consistent) | recorded in `review/EXECUTE.md`; the discipline is already in `workflow/lessons.md` from the two earlier runs, extended there by one clause (exact construction) |
| tooth that fires only on near-degenerate instances | workflow (same discipline) | `workflow/lessons.md` (extension of the existing row) |
| `linarith` cannot cancel the positive factor in `c * rho <= 0` | engine (library fact) | `workflow/lessons.md` |
| name typo | — | not landed; a one-line fix with no false verdict |

Default is *question*, and the question was in good shape: no claim was weakened, no criterion
moved after the freeze, and the anchor was discharged by the five claims. The run is also the first
in this project whose subject is *conditional structure* rather than a family — its findings are
about the workflow of such runs, not about the mathematics.

## 5. Would the amendment have been right *before* this run?

* "A check's printed counts must be mutually consistent (e.g. cannot have 'all at the maximum' and
  'none of the expected shape' simultaneously)" — **yes**: it is independent of the subject and it
  is what caught the sign defect here.
* "Construct the near-miss exactly; sampling is not a tooth" — **yes**: same reasoning as the
  earlier runs' rule, made sharper.
* "`le_of_mul_le_mul_left` for cancelling a positive factor in `linarith`-shaped goals" — **yes**:
  a toolchain fact.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `workflow/lessons.md` | the numeric-teeth row extended with "construct the near-miss exactly (the eigenvector, not a sample)" and "the check's own counts must be internally consistent"; the `linarith`-cannot-multiply rows extended by `le_of_mul_le_mul_left` | ARL v3.2 |
| `review/EXECUTE.md` | the two check defects and their repairs, with the counts that exposed them | this run |
| `review/REVIEW.md` | the fidelity audit records the all-five probe and the non-SKIP `lean_kernel` | this run |

## Deliberately not landed

| finding | why not |
|---|---|
| a claim formalising the per-site identification (site form = sum of squares of the field and adjoint couplings) | it is a one-line computation, but it needs the general-`J_ij` closed form `prop:nclosed`, which is itself still prose beyond the chain and edge-set cases; doing it inside this run would have mixed plumbing into a run about the skeleton, and it is the natural next plumbing item |
| an engine change to probe every declaration | the engine's coverage limit is documented; the cheap fix is on the run's side and is already in the recipe |
| a claim about the existence of maximisers on the sphere product | it is a compactness instance, not a new statement, and P4 is stated abstractly so that the instance is a one-line application |

## For the weekly job

Cluster with the two earlier artifact-teeth findings (`2026-10-02-masa-thin-exception`,
`2026-10-03-masa-onebody`): the same workflow layer, now three runs in a row, and the pattern is
specific enough to be worth a checklist entry ("the check's counts must be mutually consistent;
every tooth must fire on a constructed witness"). The `linarith`/cancellation finding clusters with
`2026-10-01-masa-critical-tie` (engine layer, library facts). No engine or ledger defect surfaced:
`ledger.py check` is clean, and the earlier missing-record issue
(`ar-run-k1-uniqueness`, recorded on `2026-10-03-masa-onebody`) is still open and still the weekly
job's to land.