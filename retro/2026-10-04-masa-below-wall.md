# Retrospective: run 2026-10-04-masa-below-wall

- run closed: 2026-10-04
- terminal state: PARTIAL
- written by: trae (the orchestrator of the run)
- material read: `ISSUES.md`, `RECORD.md`, `records/q3-chain-q4/trae-below-wall/` (START-NOTE, BELOW-WALL,
  CHECKPOINTS, verify_below_wall.py, verify-below-wall-run, run2), `review/ATTACK-BELOW-WALL.md`

## 1. What the run established

For every configuration of the uniform open chain, `E` is convex in `k` (`d^2E/dk^2 = 6Q^2-4R >= 0`) and
`E(.,0) <= A_n`; hence the below-wall branch `E <= A_n` for `0 <= k <= w_n` is **equivalent** to the single
slice `E(.,w_n) <= A_n`. The reduction is sharp: an exact rational `n = 7` configuration has
`E(w_7) > A_7`. **Would the claims answer the criterion as written before the claims existed?** They answer
the *structural* question (the below-wall branch reduces to one slice) but not the slice itself for
`n >= 14`, which was and remains OPEN. Terminal state is therefore PARTIAL, not SOLVED.

## 2. Where the workflow cost time

- Two instrument defects at the dry-run stage (the `E2` cross-check used `(n-1)//2` for the even-`n`
  odd-site count; the teeth check mutated the wrong coefficient). Both were caught before the official
  bounded run, so no bad evidence was recorded; cost was one debug cycle.
- One document/instrument defect survived to the audit (see §3), so the run needed a second certified run
  (`verify-below-wall-run2/`) and a document correction.

## 3. What the run got wrong

- **3D notation defect (found by the auditor).** `BELOW-WALL.md` §1 (and `verify_below_wall.py`'s `E`
  routine) displayed/implemented the local term as `-2 sum_i (x_i^2+y_i^2)^2` while defining
  `P = sum_i x_i^2`. Re-deriving `E` from the sign ensemble
  `2^{-n} sum_s (sum_i x_i s_i + r sum_i b_i s_i s_(i+1))^4` shows the correct local fourth moment is
  `sum_i x_i^4` (`y_i` enters only through `z_i`); in 3D these are different functions. **The false verdict
  it would have produced:** the document's "for every configuration" quantifier would silently have meant
  "planar only", and any 3D evaluation of the instrument would have used the wrong objective. Every
  producer check is planar, where the two coincide, so the certified verdicts stood; §1 and the instrument
  were corrected and re-certified.
- **Root cause (workflow):** the general formula was assembled by taking a known *planar* formula and
  adding `y` to the most visibly symmetric term, instead of re-deriving the general form from the defining
  expectation. The remedy is the audit already in place; the affordable prevention is a definition-level
  re-derivation of any displayed multivariate formula before it is used with a wider quantifier.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| 3D local-term notation defect in §1 / instrument | workflow (producer formula derivation / quantifier hygiene) | yes — §1 corrected; instrument fixed; run2 |
| `E2` cross-check count and teeth mutation bugs | workflow | no — one-off coding slips, fixed in the dry run |

## 5. Would the amendment have been right *before* this run?

- "Re-derive a displayed multivariate formula from its defining expectation before using it with a wider
  quantifier (here: 3D, not just planar)." **Yes.** This run generalized a planar formula to a claimed
  universal statement and got the 3D local term wrong; the rule is generic and would have prevented it.
- "Compute `E` from the sign ensemble as an independent definition." **Yes, and it was done** — by the
  auditor, where it found the defect. Carrying it in the producer's own reconnaissance is the affordable
  fix.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `records/q3-chain-q4/trae-below-wall/BELOW-WALL.md` §1 | general `E` formula corrected to `-2 sum x_i^4`; 3D provenance note | this run |
| `records/q3-chain-q4/trae-below-wall/verify_below_wall.py` | `E` routine corrected to `sum x_i^4`; re-run as run2 | this run |

## Deliberately not landed

| finding | why not |
|---|---|
| "always use the sign ensemble in the producer instrument" | redundant with the independent audit for these runs; adds cost with no demonstrated failure after this one |
| `E2` count / teeth bugs | ordinary coding slips, caught in the dry run |

## For the weekly job

- issue id: **ISSUE-1** (severity low, layer `workflow`): "3D notation defect: displayed `E` used
  `sum (x_i^2+y_i^2)^2` where the true local fourth moment is `sum x_i^4`". Cluster with other
  *formula-derived-from-definition / quantifier-hygiene* findings. Layer that would have to land it: the
  workflow brief (require a definition-level re-derivation of any multivariate formula before a
  quantifier is widened).
