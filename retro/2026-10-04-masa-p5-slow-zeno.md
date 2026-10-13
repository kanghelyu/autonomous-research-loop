# Retrospective: run 2026-10-04-masa-p5-slow-zeno

- run closed: 2026-10-04
- terminal state: PARTIAL
- written by: trae (the orchestrator of the run)
- material read: `ISSUES.md`, `RECORD.md`, `records/q6-noise-slow-zeno/` (START-NOTE, SLOW-ZENO,
  CHECKPOINTS, verify_slow.py, verify-slow-run, run2), `review/ATTACK-SLOW-ZENO.md`

## 1. What the run established

The P5 slow-time/Zeno result for the declared two-qubit dephasing model: `PKP = 0` exactly, so the leading
effect of strong dephasing on the slow observables is **second order**; the exact trace-preserving diagonal
slow generator `K_eff` (X noise: `XI, IX` decay at `2J^2/(gamma_1+gamma_2)`, `XX` frozen; Z noise: `ZI, IZ,
ZZ` decay, only `I` fixed — matching `ker L_X = span{I,XX}`, `ker L_Z = C I`); an explicit Duhamel error
bound and the time window `1/delta` to `(gamma_1+gamma_2)/(2J^2)` with relative error `O(1/Gamma^2)`.
**Would the claims answer the criterion as written before the claims existed?** They answer the P5 card's
deliverable (slow generator + explicit error + window) for the declared model; they do not address the
original conjunction or the Q3/M3 chain. Terminal state PARTIAL (a model-scoped physical result, not a
goal completion).

## 2. Where the workflow cost time

- The route-review consumed a substantial reconnaissance pass on the Q3/M3 `n >= 14` wall slice before the
  switch (three methods already on record); the advisor consultation made the switch explicit rather than
  drifting.
- Two instrument defects were caught before the official run (F2's wrong uniform Z-rate formula; a `sum`
  start-value syntax error); one further defect (F4 sign) survived to the audit and needed a second run.

## 3. What the run got wrong

- **F4 sign defect (found by the auditor).** `verify_slow.py`'s F4 built `L` from a **sign-flipped** `D`
  (using `-diag(D)`), giving *growing* eigenvalues `+0.224, +0.226`; because F4 takes `abs(Re)`, the
  displayed magnitudes still matched the physical spectrum, so the check was magnitude-neutral and passed.
  **The false verdict it would have produced:** a reader checking only F4 could conclude the slow modes
  *grow*, when they decay. Fixed to the physical sign and re-certified as `verify-slow-run2/`.
- **Root cause (workflow):** the sign convention `L = Gamma D + K` with `D` already carrying negative rates
  was not re-derived at the point of use; the negative-rates-vs-negative-generator distinction was implicit.
  Remedy applied as practice: state the generator sign at the point of use.
- **Also fixed in-run (before the official run):** F2 asserted a single uniform decay rate for the Z case;
  the true form is asymmetric (`-2h^2/gamma_i`) with `ZZ` not frozen. Caught by the dry run.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| F4 sign-flipped `D` | workflow (generator sign at point of use) | yes — F4 corrected; run2 |
| F2 wrong Z-rate assumption | question (the object was not known at first) | yes — corrected to the true asymmetric form |
| `sum(...)` syntax slip | — | fixed in dry run |

## 5. Would the amendment have been right *before* this run?

- "At each check, restate the generator/sign convention it depends on." **Yes.** The F4 defect came from an
  implicit sign; the rule is generic and would have prevented it.
- "Do not assume a single uniform rate across a symmetry-broken case." **Yes** — the Z-noise asymmetry is
  structural (site 1 vs site 2), and assuming uniformity was a substantive error caught by the dry run.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `records/q6-noise-slow-zeno/verify_slow.py` | F4 uses the physical `L = D + K` sign; F2 asserts the `ZZ` rate | this run |
| `records/q6-noise-slow-zeno/SLOW-ZENO.md` | `ZZ` rate added; `Gamma` overload flagged; audit caveats recorded | this run |

## Deliberately not landed

| finding | why not |
|---|---|
| none | — |

## For the weekly job

- issue id: **ISSUE-1** (severity low, layer `workflow`): "F4 slow-eigenvalue check built `L` from a
  sign-flipped `D` (growing eigenvalues); magnitude-neutral but internally inconsistent". Cluster with other
  *sign-convention-at-point-of-use* findings. Layer that would have to land it: the workflow brief (restate
  the generator sign convention in each check that depends on it).
