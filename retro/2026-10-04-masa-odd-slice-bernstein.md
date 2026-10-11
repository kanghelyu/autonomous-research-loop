# Retrospective: run 2026-10-04-masa-odd-slice-bernstein

- run closed: 2026-10-04
- terminal state: PARTIAL
- written by: trae (the orchestrator of the run)
- material read: `ISSUES.md`, `RECORD.md`, `records/q3-chain-q4/trae-odd-slice/` (START-NOTE, ODD-SLICE,
  CHECKPOINTS, verify_slice.py, verify-slice-run2), `review/ATTACK-SLICE.md`

## 1. What the run established

For every odd `n >= 7`, `E2(u,v,k) <= max(A_n, B_n k^2)` for all `u, v in [0,1]`, `k >= 0`
(odd-`n` slice theorem, via an exact degree-2 Bernstein certificate). With the already-audited even-`n`
corollary, the two-parameter parity family is closed for every `n >= 6`; the only violating sizes are
`n = 2,3,4,5`. **Would the claims answer the criterion as written before the claims existed?** For the
named obligation — the odd-`n` slice that `../trae-twoparam` and `../trae-farfield` left OPEN — yes, and it
was independently audited. It does **not** answer the parent Q3/M3 criterion ("does some `n >= 14`
nonuniform noncorner configuration beat every corner"), which stays OPEN: this is a family exclusion, not
a global classification. Terminal state is therefore PARTIAL, not SOLVED.

## 2. Where the workflow cost time

- One wasted certification iteration: the first instrument used the degree-4 Bernstein basis (25
  coefficients); reconnaissance then showed `Psi` is bidegree (2,2), so degree 2 (9 coefficients) is exact
  and smaller. Cost: one bounded run (~21 s) preserved as `verify-slice-run/`. Not a defeat — it
  cross-checks the degree-2 certificate — but the reconnaissance should have checked the bidegree before
  fixing the basis degree.
- One instrument bug pair (P0 float contamination from `(n-1)/2` integer division; P8 mis-stated the
  reduction as `E2(k) <= E2(w_n)`) cost a debug cycle; both were caught in the dry run before the official
  bounded run, so no bad evidence was recorded.

## 3. What the run got wrong

- **Exposition defect in `ODD-SLICE.md` §2 (found by the auditor).** The earlier draft asserted
  `E2(u,v,k) <= E2(u,v,w_n)` for `k >= w_n`. That is false — `E2` is convex in `k` — and the auditor gave
  the exact counterexample `n = 7, (u,v) = (0,0), k = 2w_7` (`E2 = 532 > 133`). **The false verdict it
  would have produced:** a reader would believe `E2` decreases past the wall, when in fact the concave
  object is `f(k) = E2 - B_n k^2`. The theorem conclusion is unaffected (the correct `f(k) <= f(w_n)`
  chain was already in §1), and §2 is now corrected.
- **Root cause / workflow issue:** the *instrument* had the same misstatement in its first draft of P8,
  which the producer caught and fixed; the prose was not updated in lockstep, so the defect survived into
  the audited document. Rule to carry: when a reduction statement is corrected in the instrument, propagate
  the correction to every place the same statement is written in prose.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| §2 reduction chain mis-stated (`E2(k) <= E2(w_n)`) | workflow (producer self-check / producer–instrument consistency) | yes — §2 corrected; recorded in `records/q3-chain-q4/trae-odd-slice/ODD-SLICE.md` §2, §5 |
| basis degree (4) fixed before checking bidegree (2,2) | workflow (reconnaissance order) | no — one-off, no rule to land |
| instrument P0 float contamination from integer division | workflow | no — one-off bug, fixed before the official run |

## 5. Would the amendment have been right *before* this run?

- "Correct a reduction statement in the instrument and in the prose together." **Yes.** The two drafts
  diverged in this run, and the divergence produced the one defect the auditor found; the rule is generic
  and would have prevented it without being fitted to this run.
- "Check the total/bidegree of the object before choosing the Bernstein degree." **Partly.** Reasonable
  locally, but it is a single-instance optimisation, not a general rule; left unlanded.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| (prose) `records/q3-chain-q4/trae-odd-slice/ODD-SLICE.md` | §2 reduction chain corrected to `f(k) <= f(w_n)`; §5 records the audit caveat | this run |

## Deliberately not landed

| finding | why not |
|---|---|
| basis-degree reconnaissance rule | fitted to this instance; no evidence of a general cost |
| P0 integer-division bug | ordinary coding slip, fixed before any recorded evidence |

## For the weekly job

- issue id: **ISSUE-1** (severity low, layer `workflow`): "Reduction chain mis-stated in prose after the
  instrument was corrected: E2 convex-comparison error in `ODD-SLICE.md` §2". Cluster with other
  *producer–instrument statement consistency* findings if any appear. Layer that would have to land it:
  the workflow brief (require that a corrected reduction/valuation statement be grepped across the run's
  prose whenever the instrument's version of it changes).
