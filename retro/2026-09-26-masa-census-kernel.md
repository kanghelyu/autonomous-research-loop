# Retrospective: run 2026-09-26-masa-census-kernel

- run closed: 2026-09-26
- terminal state: PARTIAL
- written by: the goal loop (single session; no separate attacker was dispatched, and that is this run's
  own stated defect — see section 3)
- material read: `UG-FINAL-DELIVERY-2026-09-25.md` §12.3, `scripts/hook_perop.py`,
  `scripts/attack_b3b4_perop_audit.py`, `lean/PerOperator.lean`, the freeze

## 1. What the run established

Caveat 1 of the hook's `SOLVED` — *"kernel covers the declared family, not the census family"* — is
discharged **for the operator type the reading specifies**: the two rank-2 spectral projections
`(I ± Z⊗Z)/2` of the census family's interaction `V_int = J·(Z⊗Z)`, at both product MASAs, with exact
values on both sides of the per-operator test. Both pass at the all-`z` MASA (`Φ_z = Tr = 2`) and both
fail at the all-`x` MASA (`Φ_x = 1` against `Tr = 2`, gap exactly `−1`). The census count was also
independently reproduced: axis `1458 → 878/444/136`, Box I `288 → 100/188/0`.

**Would the claims answer the criterion as written?** Not wholly, and the reason is a defect the run found
rather than a shortfall of effort: the census as **delivered** used four rank-1 projections while the
caveat, and the code path that implements the reading, specify two rank-2. The kernel file and the census
triple are therefore about **different families** when quoted beside the same caveat.

## 2. Where the workflow cost time

None of the usual phases ran: this was a single-session escalation, and the light process (freeze, separate
producer and attacker, lead recompute) was **not** used. That is a cost, not an economy — see section 3.

## 3. What the run got wrong

- **No independent attacker.** The run produced and adjudicated its own result. This is the one thing the
  campaign's own retro for `tierb-mechanism-core` identifies as worth more than more process, and this run
  did without it. *False verdict:* a fidelity error in the transcription would be unopposed — and one was
  found by luck rather than by an adversary, in the operator-rank mismatch of section 1.
- **Two first-draft proofs failed and were repaired under the same session.** Both were caught by the
  authoritative instrument (`rc = 1` plus `sorryAx` in `#print axioms` for exactly the two declarations),
  so no false claim escaped; but a fresh instance would have found them sooner.
- **A token scan of the new file reports `axiom = 1`** because the docstring contains the word "axiom",
  while Lean's diagnostics and `#print axioms` both report zero. The comment-blindness defect is thus
  reproduced **inside the file that closes a kernel-coverage caveat** — the second live instance of it in
  one day, and the reason the counters must come from Lean.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| the census's delivered operator set is rank-1 while the reading specifies rank-2 | question | **no** — filed as the run's ISSUE-1, with the false verdict; the choice changes the count |
| the census triple is quoted beside a caveat about a different family | question | **no** — same issue |
| token scans are comment-blind, second live instance | engine | already filed as ISSUE-2 of `tierb-mechanism-core`; cited here as further evidence |
| caveat 1, for the reading's operator type | question | **yes** — `lean/CensusFamily.lean`, kernel grade |

## 5. Process change this run earns

**A qualifier may not be closed on a different object from the one it qualifies.** The tempting move here
was to report "caveat 1 closed" because the reading's operator type is now at kernel grade and the count is
reproduced. The honest report separates them: the **type** is closed, the **census** is not, and the two
disagree about which family was censused. The general rule: when a caveat names an object, check that the
census, the count and the kernel file all point at *that* object before calling the caveat closed.
