# Retrospective: run 2027-10-19-masa-hook-per-operator

- run closed: see the close event in `runs/registry.jsonl` (this retrospective is written
  immediately before `close`)
- terminal state: SOLVED
- written by: verification-recorder (the sole writer/orchestrator of the run)
- written: 2026-09-25
- material read: `ISSUES.md`, `RECORD.md`, decisions ledger, `progress.log`,
  `archive/failures.jsonl`, `claims.jsonl`, `review/*` (incl. the adversary's `ATTACK-B3B4.md`),
  the deliverable `paper/paper.html`

## 1. What the run established

On a declared two-qubit channel family (nine product MASAs over `{x,y,z}`; reading `V -> E_V` = the
spectral dephasing of the coupling part `V_int`), the **per-Kraus-operator** noiseless identity
`Phi_{E_k}(C(V)) = Tr(E_k^2)` is exhibited at each `k` (not as a scalar aggregate), with a
three-valued verdict map (`878/444/136` on the axis box, `116/172/0` on the two-site Ising box, the
`UNDEFINED` values resting on 24 exhibited maximiser sets), an exact per-operator failure witness
(Box I `(1,1)`, selected `C=(x,x)`, deciding `k = P_+ , P_-`, `Phi=1` vs `Tr=2`, difference `-1`), and
the four mandatory controls; and the **per-operator identity itself** is raised to Lean kernel
strength (`lean/PerOperator.lean`, `per_operator_identity_declared_family`).

**Would the claims answer the criterion as it was written before those claims existed?** On the letter
of the ordering rule, yes: the anchor's `sharpened`/`criterion` were written at SCOPE before the first
claim, and C1–C5 check exactly the clauses it names. But the harder thing has to be said: the frozen
criterion's **S1 non-triviality paragraph embeds the prior reconnaissance counts** (`axis box 1458 ->
878/444/136`, plus the prior Ising chain rows), and the run's own axis counts coincide with them
**exactly**, so a reader cannot tell from the criterion alone whether the axis number was pre-known.
So the ordering was honoured in form and, on the shared axis object, is not distinguishable from a
confirmation of a pre-computed result. Box I is the counter-evidence that the criterion did **not** fix
the whole map: the run's own Box I counts (`116/172/0`) differ from the quoted chain counts
(`132/156/0`), and the run reproduces only the axis object. This is the most important thing this
retrospective can report.

## 2. Where the workflow cost time

Durations from `progress.log` (launch 22:45:50 CST; first heartbeat 22:49:40 — **3.8 min idle**):

| span | cost | note |
|---|---|---|
| launch -> SCOPE | 3.8 min | idle before the first command; pure latency |
| SCOPE -> LITERATURE | **18.7 min** | the largest substantive cost. Two things share it: the producer's first census script carried a **projection-normalisation bug** (each change-of-basis vector divided by its *squared* norm, so every non-`z` `Phi` was 16× too small and the selected MASA was wrong), and the adversary's independent baseline (`ATTACK-B3REF`) ran in this window. Most of the 18.7 min is the normalisation repair plus reading the adversary's first report. |
| LITERATURE -> HYPOTHESIS -> EXECUTE | ~26 s | five claims registered inline |
| EXECUTE -> VERIFY | **15.7 min** | the census was **rewritten** after the adversary's D1/D2/D3 (four-vs-nine MASAs; rank-one-vs-spectral Kraus; `UNDEFINED` not exhibited). Re-running the 9-MASA census is ~31 s; the rest is the rewrite and its verification. |
| VERIFY -> REVIEW | **11.4 min** | the battery: 5 claims × (2 reruns + 1 probe + 1 counterexample run) of the same 30–44 s script ⇒ ~20 runs ≈ 10 min. Lean/symbolic account for ~1 min (Lean served from the content-keyed compile cache). |
| REVIEW -> PAPER -> done | ~1.3 min | review synthesis, positioning re-check, render (twice). |

Two costs worth naming. First, the **~10 min the battery spends re-running the same census 20 times**:
the script is one object, and every channel re-executes it from scratch rather than reading a
recorded artifact. Second, the **15.7 min EXECUTE repair**: the declaration/implementation mismatch
(ISSUE-2) was found by a *different instance* rather than by the run itself, and could have been
caught in seconds by comparing the enumerated class against the declared class string.

## 3. What the run got wrong

Each defect with the **false verdict** it would have produced (all landed; ids in `ISSUES.md`).

1. **The first census enumerated four product MASAs while the SCOPE declaration fixed nine**
   (ISSUE-2, layer `workflow`).
   *False verdict*: that the delivered verdict map covers the declared certified class, when it
   covered four of the nine MASAs and left every `y`-axis member uncovered. (Caught by the adversary's
   independent recompute; the rewritten census reproduces `878/444/136` exactly.)
2. **The battery verified a numeric claim without cross-checking its numbers** (ISSUE-3, layer `engine`):
   `independent_recompute` **SKIP**ped for want of declared `params`/`columns`, and `_aggregate` still
   awarded `verified` on a passing symbolic sidecar; `scope_of` then read the claim as `symbolic`.
   *False verdict*: that C2's counts (`878/444/136`) were independently recomputed by the battery, and
   that C2 was decided symbolically — when the counts were only re-produced by the same script
   (determinism) plus the adversary's external reimplementation, and the `symbolic` rating came from a
   peripheral algebraic identity (`4J²-8h² = 4(J²-2h²)`).
3. **The kernel escalation formalises a family that is not the reported census family** (ISSUE-4,
   layer `workflow`). C5's Lean file escalates the single-MASA dephasing channels (four rank-one Kraus)
   plus the collective-dephasing channel, while C2 counts Box I/II whose Kraus family is the two
   spectral projections of `V_int`.
   *False verdict*: that the reported census's per-operator identity (Box I, two Kraus operators) is
   kernel-checked, when the kernel file checks a *separately declared* family.
4. **The frozen criterion embeds prior reconnaissance counts** (ISSUE-5, layer `question`).
   *False verdict*: that the run's axis counts were fixed before the computation (reviving
   `2027-10-02 / ISSUE-4`'s ordering blind spot), when they are produced afterwards by the run's own
   script and merely reproduce the prior on the shared axis object.

(One further defect, ISSUE-1, pre-existed this session and is not this run's: `Run.set_gate` can
silently flip a gate a reader only intended to inspect; it flipped this run's G0 during an audit.)

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| census enumerated 4 MASAs while the declaration fixed 9 | workflow | no (recorded; the fix is an artifact-builder/declaration-comparison check) |
| battery verifies a count claim without recomputing the count | engine | no (recorded as ISSUE-3; this run may not land engine changes) |
| kernel family ≠ reported census family | workflow | no (recorded as ISSUE-4; stated honestly in C5.gaps + review/REVIEW.md 3) |
| frozen criterion embeds prior reconnaissance counts | question | no (recorded as ISSUE-5; needs a rule about what may enter the `criterion` field) |

Default is *question*; here two findings are `workflow` and one is `engine`, which is itself worth
clustering — the run's own declaration/implementation gap and the engine's count-blind battery are
recurring shapes, not this run's idiosyncrasies.

## 5. Would the amendment have been right *before* this run?

* **"An artifact-builder must compare its enumerated class against the declared class string."** —
  **yes.** The mismatch is independent of this run's answer: any run declaring a class and enumerating
  a sub-class has it, and the check needs nothing this run produced.
* **"A numeric claim whose content is a count must carry a table-column recomputation, or
  `independent_recompute` must FAIL rather than SKIP."** — **yes.** Demonstrated on C2; the fix needs no
  knowledge of this run's mathematics.
* **"Formalise the same family the census counts."** — **no, as a general rule.** It is fitted to this
  run's split between the kernel family and the box family; the honest general rule is "name the family
  the kernel file escalates", which the run already does in C5's `gaps`.
* **"Keep the non-triviality comparison out of the criterion field."** — **yes.** The ordering rule was
  written precisely to stop this, and the fact that prior counts re-entered the `criterion` field here
  shows the rule needs to say *where* the comparison belongs (the question/brief).

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `retro/2027-10-19-masa-hook-per-operator.md` | this retrospective, filled (not the template) | — |

## Deliberately not landed

| finding | why not |
|---|---|
| artifact-builder declaration-comparison check | it edits an agent's brief/tooling; belongs to the weekly job (ISSUE-2, layer workflow) |
| `independent_recompute` FAIL-on-missing-columns | engine change; this run may not edit the engine (ISSUE-3, layer engine) |
| rule for what may enter the `criterion` field | question-layer rule for the brief template; weekly job (ISSUE-5) |

## For the weekly job

Cluster by layer: **workflow** — ISSUE-2 (declaration vs enumeration) with the analogous finding in
`2027-10-18-masa-f3-covariant` (spectrum text vs char poly), and ISSUE-4 (kernel family vs counted
family). **engine** — ISSUE-3 (a count claim verified without a count recomputation) with every run
whose numeric claims declare no `params`/`columns`; and ISSUE-1 (`set_gate` not read-only). **question**
— ISSUE-5 (counts re-entering the `criterion` field) with the parent `2027-10-02 / ISSUE-4`.
