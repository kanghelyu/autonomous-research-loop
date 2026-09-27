# Retrospective: run 2027-10-15-masa-branch-quadric

- run closed: 2026-09-25
- terminal state: SOLVED
- written by: the orchestrator of the run (`math-branch-quadric`, lane M)
- written: 2026-09-25
- material read: `ISSUES.md`, `RECORD.md`, the decision ledger, `progress.log`,
  `archive/failures.jsonl`, `claims.jsonl`, the deliverable, the run's own two scripts

## 1. What the run established

Two things, both exact and both on the declared two-qubit closed form. (i) The condition
`c_i ≡ c_j` and the condition `q_ij ≡ 0` (the corrected branch quadric of the repair run's note row
`(MR)`) are **one condition**: they hold together, exactly on the site-wise sign orbit of a
maximiser. Consequently the repaired hypothesis of `lem:separating` part (e) is **vacuous** on the
product-MASA count (two different maximisers never have `c_i ≡ c_j`, so the cell is always a proper
hyperplane) and **false** on the raw-point count of `(S^2)²` (the sign copies are exactly where the
quadric vanishes). (ii) A datum with finite `m ≥ 2` and every maximiser non-degenerate **exists**,
with an exact count: `α = β = e_z`, `Γ = √2 e_xe_xᵀ` has exactly two maximiser classes of value
`1/2`, Hessians `−½I₄` and `diag(−1,−½,−1,−½)`, both negative definite. Both are certified by exact
algebra, not by sampling, and the repair run's one-datum box is reproduced as the control.

**Would the claims answer the criterion as it was written before they existed?** Yes, with one
partial item, and the run says so rather than papering over it: criterion item 2 asks that the
recovery identities be verified so that `c_i ≡ c_j` and `q_ij ≡ 0` hold for the same pairs; the
identities are decided and the one two-class datum of the declared box is checked in the reverse
direction, while the general elimination is named as the kernel candidate and **not** attempted.
The verdicts themselves do not depend on that gap: the positive half of (a) is an exact polynomial
identity, and the box census of (b) is an exact maximisation of a two-variable polynomial.

## 2. Where the workflow cost time

* **The `G5` dispatch-phase ordering — one wasted round trip (about 4 minutes).** The documented
  recipe is `ar lit` → `ar dispatch --record` → `ar gate` → `ar phase`. Run literally, the two
  REVIEW-role records land with `phase: VERIFY` (`ar dispatch --record` stamps the *current* phase),
  and `ar gate --gate G5` then refuses with "the roles the plan asks for in the REVIEW phase were
  neither dispatched nor declared inline" — while the very fix it names, re-recording at that
  moment, stamps `VERIFY` again. The working order is: advance to the phase first, then record the
  roles, then close the gate. Filed as an engine issue (`AL issue --layer engine`), because the
  refusal message routes the caller into a loop it cannot exit.
* **One repair round (battery re-run + re-freeze, about 6 minutes).** Claim A's symbolic rung came
  back `FAIL` with the residual `zz²(1 − 2λ²)`: the frozen identity had declared `λ` as a free real
  variable while the claim's own statement declares `λ² = 1/2`. The cause is the criterion, not the
  mathematics. The protocol tells a run to *say* which side is wrong and does not say how to repair
  a mis-written criterion without moving the freeze; the run went back to `EXECUTE`, corrected the
  rung to the declared value (`sqrt(2)*zz`), re-registered the claim, de-duplicated `claims.jsonl`
  and re-froze **in the open**, recording the move as decision `D4`. Filed as an engine issue: the
  honest path exists but is undocumented, and the one it invites (leave a false criterion frozen and
  degrade to `PARTIAL`) hides a criterion defect behind an honest-looking terminal state.
* The three exact scripts run in seconds each; the battery is dominated by `determinism`'s reruns.
  No Lean compile is involved (scope `symbolic`), so no memory contention with the other lanes.

## 3. What the run got wrong

* **A shared chart variable in the counterexample search.** The `QMAX_CE` tooth for the witness's
  second maximiser built both sites' charts from the *same* symbol pair, so it computed the Hessian of
  the diagonal restriction: `det = 0`, spectrum `{−2: 1, −1: 1, 0: 2}`. **The false verdict it would
  have produced:** a fired tooth asserting that the witness's own maximiser `(e_x,e_x)` is
  degenerate — i.e. the claim's central non-degeneracy property refuted by the run's own search. The
  tooth's expected value is what exposed it; the corrected tooth fires on the FALSE statement
  instead. The protocol's first rule ("suspect your own helpers before the mathematics") is exactly
  this, and it earned its place here.
* **A false symbolic rung, frozen.** As in §2. **The false verdict it would have produced:** left
  alone, `symbolic_identity = FAIL` would have marked claim A `failed`, and the run would have
  reached `PARTIAL` announcing an open problem about the control reproduction — a criterion
  mis-statement reported as a gap in the mathematics. In the other direction, a slightly luckier
  ladder (or an assumption that happened to be right) would have passed a criterion the run had
  written wrongly.
* **The reading of `m` nearly became a verdict.** The `K=1` datum has four raw maximiser points that
  are one product MASA; on the raw count it would have been reported as a `2 ≤ m < ∞` witness and as
  a *positive* answer to (a), and the run would have filed a high-severity note defect claiming
  `lem:separating` part (e) is broken. **The false verdict it would have produced:** a high-severity
  issue against the note for a defect that is not there, because the environment's uniqueness clause
  is only consistent on the class count. The run reports both readings and files two medium issues
  about the note's *counting*, not about its hypothesis.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| `G5` refuses a dispatch recorded in the phase the caller is standing in; the refusal's own advice cannot be followed | engine (gate prerequisite / message) | no — issue filed |
| no documented path to repair a mis-written criterion after a channel `FAIL` without hiding the freeze move | engine (documentation of the freeze/repair loop) | no — issue filed |
| the two readings of "maximiser" (raw points vs product MASAs) must both be carried whenever a maximiser count is a verdict | workflow (the counting discipline, a candidate for the workflow layer) | no — this is the first run to hit it; left in the ledger |
| `claims.jsonl` after a re-registration must be de-duplicated | already documented (pitfall list) | yes, in the run's own record |
| the repaired hypothesis is vacuous / the note's counting is ambiguous | question + ledger issues | yes — filed as `--layer question`, severity medium |

Default is *question*, and that is where the run's own substantive findings went.

## 5. Would the amendments have been right *before* this run?

* The `G5` ordering fix: **yes.** The recipe in the brief is wrong in the same way for every phase
  whose roles are recorded inline, and it cost this run one round trip on its first attempt at a
  REVIEW gate. It is a property of the phase machine, not of this question.
* The criterion-repair path: **yes.** The freeze is deliberately hard to move; what is missing is
  the documented, recorded route for the case where the *criterion* is the failing side, which is
  one of the four suspects the protocol itself names.
* The two-readings discipline: **not yet.** One run is a thin basis for a workflow rule, and the
  honest handling here was to carry both readings and say so. It stays in the ledger for the weekly
  job to cluster; a second run hitting the same ambiguity is what would justify the rule.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| — | nothing: both findings are engine-layer, and a run does not edit the engine | — |

## Deliberately not landed

| finding | why not |
|---|---|
| the two-readings counting discipline | one run's evidence is thin; the run's own record carries it instead |
| any change to the project's briefs or pitfall list | those are the orchestrator's files, not this run's |

## For the weekly job

Cluster these: `2027-10-15-masa-branch-quadric` engine issues (gate phase ordering; the
criterion-repair path), with the note-side records `--layer question` (the `rem:RHstatus` counting
ambiguity, and the vacuity of the repaired hypothesis). The second is a candidate for a *workflow*
rule once a second run hits the same raw-vs-class ambiguity.
