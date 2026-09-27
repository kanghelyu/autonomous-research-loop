# Retrospective: run 2026-11-21-masa-per-site-domination-b

- run closed: 2026-09-24
- terminal state: PARTIAL
- written by: Session A (the run's orchestrator; no sub-agent was dispatched, every role ran inline)
- written: 2026-09-24
- material read: `ISSUES.md`, `RECORD.md`, `decisions.md`, `progress.log`, `claims.jsonl`,
  `review/REVIEW.md`, `review/SCOPE.md`, the deliverable `paper/paper.html`

## 1. What the run established

Six kernel-checked theorems about the per-site spine of the rank-one `zz` graph family: the
single-site Lipschitz bound for the site factors `(n^z)²` and `(h·n)²` **must carry the square root**
of the displacement, with constants exactly `1` and `β² + α²`, and the campaign's own linear form
is **false for every κ**; the exact second-order identity
`F(w') − F(w) = Σ_i (g_i(w'_i) − g_i(w_i)) + Σ_e c_e² Δ_a Δ_b`; and the per-site domination with the
**corrected** modulus `ρ_i = γ_i − (1/2) Σ_{e∋i} c_e²`, the `1/2` being forced by the bilinearity of
the residual.

**Would those claims answer the criterion as it was written before they existed? No.** The criterion
demanded, in addition, the *measured* `min_i ρ_i` on the certified datum against
`c* = 25α²/32 + 625αβ/384 − 25β²/32`. The run proved the spine and did **not** connect it to `c*`:
that needs the explicit `γ_i` of the six certified families (the `gap-algebra` question) and a
characterisation of the slice's maximiser, neither of which is this run's. This is ISSUE-1, and it
is the reason the terminal state is `PARTIAL` rather than `SOLVED`.

## 2. Where the workflow cost time

- **The parked budget (about 80 minutes of wall clock).** The first `per-site-domination` run was
  launched at 12:28 and parked; by 13:47 its `budget left` was 161 minutes, under the 180-minute
  line, so the reset flow was run (close as `EXHAUSTED`, relaunch as `-b`). The reset itself cost
  three ledger commands and, with ISSUE-3, one extra output event; the relaunch cost no phase work.
- **The `G5` refusal cost one round trip.** The REVIEW-phase dispatch records were written while the
  run was still in `VERIFY`, because `ar dispatch --record` stamps the *current* phase; `ar gate G5`
  then refused with "the roles the plan asks for in the REVIEW phase were neither dispatched nor
  declared inline". The fix was `ar phase --to REVIEW`, re-record, re-gate. **This is a workflow
  defect worth landing**: the recipe in `BRIEF-W1.md` §4 places `--record` immediately after the
  `ar lit` line and *before* `ar phase --to <next>` at every phase boundary it crosses, so the same
  off-by-one-phase record is latent in every phase of the recipe, not only REVIEW. See §4.
- **The `arg`-level friction of the cycle `PAPER → finish → render` was not paid twice**: `ar
  render` was run once, after `finish` had fixed `PARTIAL`, and the post-condition passed (the
  first attempt, before `G5` was closed, correctly failed with the `IN-PROGRESS` placeholder).
- No sub-agent was dispatched: this run's fan-out is 1 per phase and all roles were declared
  `inline`, which the gate accepts. The cost of that choice is one context; the benefit is that no
  delegation round was lost to the host's instability.

## 3. What the run got wrong

1. **The plan's Lipschitz clause was treated as correct for the whole of the pre-SCOPE design of
   the previous attempt.** The measurement taken at SCOPE (`linear ratio unbounded`,
   `sqrt ratio = 1`) came only after the arithmetic was done by hand; the parked run had spent its
   budget without taking that measurement. The false verdict this would have produced: a run that
   "formalized the per-site Lipschitz lemma" with a constant it could not prove, or worse, one that
   silently changed `1 − (x·y)²` to `√(1 − (x·y)²)` in the Lean statement while the claim's prose
   still said the linear form — which `lean_statement_fidelity` would have caught only if the prose
   had been written first. The lesson is **order**: measure the claimed inequality before writing
   the claim, because the plan's own words are not evidence.
2. **The REVIEW-phase dispatch was recorded against the wrong phase, and the cause was this run's
   own driver script, not the recipe.** `ar dispatch --record` stamps the *current* phase, and the
   script that drove VERIFY stopped at `ar verify` without the `ar gate G4` / `ar phase --to REVIEW`
   pair that `BRIEF-W1.md` §4 puts at the end of the VERIFY block. The role records therefore
   landed under `VERIFY`, and `ar gate G5` refused with a message naming the roles
   (`arl-adversary, arl-scope-keeper`) rather than the phase mismatch. The first reading of that
   message was "the brief's recipe is out of order" — **that reading is wrong**: the recipe is
   correct, its VERIFY block does end with the phase advance, and the omission was in the script
   this run wrote. The false verdict the misdiagnosis would have produced: a workflow amendment
   landed on the strength of one run's own scripting error, which is precisely the amendment the
   retrospective's last question is meant to refuse. Re-read before landing; nothing was landed.
3. **The reset flow's remedy for the abandoned run did not do what it says** (ISSUE-3). The false
   verdict: "the ledger is green", while `check` still reported the abandoned run as recording no
   outputs; the operator is then pushed to record a non-deliverable as a deliverable, which is what
   had to be done.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| the criterion's last conjunct is unreached; needs `gap-algebra`'s `γ_i` and the maximiser | question | recorded as ISSUE-1, not landable here |
| the diagonal point of a regular certified graph has a negative conditional gap for adjacent sites | question | recorded as ISSUE-2, not landable here |
| `cmd_check` has no mechanism for a run that legitimately produces no deliverable | engine | ISSUE-3, for the weekly job |
| the REVIEW dispatch was stamped `VERIFY` because this run's driver script omitted the recipe's `ar phase --to REVIEW` | *no layer* — this run's own scripting error, not a workflow defect | **deliberately not landed**; see §5 |
| this run spent its wall clock on a parked launch and had to be reset | workflow | not landed: the reset flow already exists and worked; the cost was the parking, which is a host-scheduling property, not a workflow defect |

## 5. Would the amendment have been right *before* this run?

**No amendment is proposed, and one was refused.** The first diagnosis of the `G5` refusal was that
`BRIEF-W1.md` §4 orders each phase block's `ar dispatch --record` before the phase advance, so that
every record would be stamped with the previous phase. Re-reading the recipe settles it the other
way: §4's VERIFY block ends with `ar gate G4` and `ar phase --to REVIEW`, and the REVIEW block then
records its roles while REVIEW is current — so the recipe is correct and the omission was in the
driver script this run wrote for VERIFY. Landing the first diagnosis would have edited a correct
document on the strength of one run's own error: exactly the amendment that the last question of
this retrospective exists to refuse. **Refused, nothing landed.**

**The other three findings: no amendment either.** ISSUE-1 and ISSUE-2 are hard questions about the
six certified families, not workflow defects; ISSUE-3 is an engine change, and one run's evidence is
a thin basis for changing a verification criterion, so it stays in the issue ledger for the weekly
job.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| _(nothing)_ | no workflow-layer amendment was landed: the one candidate was refused in §5 as a misdiagnosis of this run's own scripting error | — |

## Deliberately not landed

| finding | why not |
|---|---|
| ISSUE-1, ISSUE-2 | questions about the six certified families; they belong to the `gap-algebra` line and to a maximiser-characterisation run |
| ISSUE-3 | engine layer: the weekly maintenance job lands it, in a session with no run in flight, under the full battery |
| the `BRIEF-W1.md` §4 reordering | refused: the recipe is already correct, and the defect was in this run's own driver script |

## For the weekly job

* ISSUE-3 — layer `engine`. Cluster with any other report that `cmd_check`'s "or states the absence
  in RECORD.md" clause is not implemented; the guard text and the guard disagree.
* ISSUE-4 (this section, §3 item 2) — layer `brief`, **already landed** here; recorded so the weekly
  job can confirm the recipe is consistent with `ar dispatch --record`'s phase stamping rather than
  merely with this run's transcript.
