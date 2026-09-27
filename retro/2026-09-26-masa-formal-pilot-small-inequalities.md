# Retrospective: run 2026-09-26-masa-formal-pilot-small-inequalities

- run closed: 2026-09-26
- terminal state: SOLVED
- written by: the orchestrator session, which is also the producer of the Lean file — stated so the reader
  can discount it, and because this pilot has **no independent attacker**, which is its main weakness (§3)
- written: 2026-09-26
- material read: `assessments/FORMALISATION-GAP-2026-09-26.md`,
  `tooling/freeze/formal-pilot-small-inequalities.txt`, `lean/PilotSmall.lean`, the compile output, and the
  campaign's own records of the fidelity failures (`2027-10-19`'s `too_weak` FAILs)

## 1. What the run established

The measured cost of raising one tier-B formalisation candidate: **the proof assistant is not the
obstacle.** With Mathlib prebuilt, a file with `import Mathlib` and five declarations compiles in **5 s
cold / 4 s warm**, and **1 in 5** proofs needed a single fix. So the binding cost is **(a) pinning the
statement faithfully** and **(b) the proof search**, and (a) is the expensive half — the half the
campaign's fidelity channel has already failed **6** times as `too_weak`.

**Would the claims the run verified answer the criterion as it was written before those claims existed?**
Yes, and this is the first run in the campaign for which that sentence is checkable at all, because its
freeze carries `S1`–`S4`. The criterion demanded five declarations with `sorry=admit=axiom=0`, a clean
compile, the wall clock, and an explicit statement of limits; all four are in hand, and the limits are
stated in the file itself rather than added at the end.

## 2. Where the workflow cost time

- **Nothing in the toolchain.** Lean 4.35.0-rc2 with a prebuilt Mathlib compiled the file on the first
  correct attempt. The 22 s of the *first* attempt was a colder page cache, not a defect.
- **The one real cost was my own proof, not the mathematics.** The `attained` equality at the
  anti-diagonal failed because I wrote `rw [abs_mul, abs_neg, ← sq_abs a, ← sq_abs a]` — after
  `abs_mul`/`abs_neg` the goal no longer contained the syntactic pattern `← sq_abs` wanted. Replacing the
  chain with an explicit `h1 : a * (-a) = -(a^2)` made it go. That is a **statement-pinning-adjacent**
  cost: the failure was in the elaboration chain, not in the claim.
- **The pilot had no independent attacker, and that is the process defect it should be read with.** The
  light process exists because a producer's own work is not evidence; this pilot was produced and
  adjudicated by the same session. The five statements are small enough that an attacker would likely have
  found nothing — but "likely nothing" is exactly the reasoning the campaign forbids everywhere else.

## 3. What the run got wrong

| # | defect | the false verdict it would have produced |
|---|---|---|
| 1 | **No independent attacker.** The pilot was produced by the session that adjudicated it. | a reader treats five compiled declarations as having survived an adversarial pass, when the only check was self-review — the one thing the campaign's own rules say is not evidence |
| 2 | The first proof attempt was written without checking what the goal looked like **after** the preceding rewrites. | nothing false reached the record, because the compiler caught it — but the same habit applied to a *statement* rather than a *proof* is the `too_weak` failure mode, where nothing catches it |
| 3 | The pilot's own S2 negative control (statement 1, `2|a^2| = 2a^2`, gap **zero**) could be read as a candidate counted toward the 81. | "5 of 81 candidates raised to kernel" when the honest count is **4 candidates plus 1 declared instrument** — an over-count of the same kind the campaign filed against its own loose key-scan earlier today |

Defect 3 is corrected in the report and in the freeze: the freeze declares statement 1 an **instrument**
under S2, and §4 of the report says the pilot touches **5 of 81** without claiming a gap was closed.
Defect 1 is recorded rather than repaired, because repairing it means running an attacker, which is the
next step rather than this one.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| the cost estimate was wrong in the useful direction (compile is seconds; pinning is the cost) | **question** (this pilot's own measurement) | recorded in the report, §2 and §5 |
| no independent attacker on a pilot | **workflow** | recorded; the remedy is the next run, not an edit |
| the candidate list mixes instruments with results unless S2 is applied per candidate | **question** | the freeze applies S2 and names statement 1 as an instrument |
| the fidelity round-trip must be mandatory on every candidate raised | **workflow** (campaign layer) | recommendation in the report §5; not yet a gate |

## 5. Would the amendment have been right *before* this run?

**Yes for one, no for the other.**

- *Yes* — the recommendation "keep `lean_statement_fidelity` mandatory when raising candidates" is right
  before this run, because the 6 `too_weak` FAILs already existed. This pilot did not discover that
  defect; it confirmed that the cheap half is the compile and the risky half is the statement.
- *No* — "the pilot needs an attacker" cannot be justified by this pilot's evidence, because no attack was
  attempted and nothing was found. It comes from the campaign's standing rule (producer ≠ attacker), which
  is a reason to run the attacker next, not a reason to amend the workflow.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `lean/PilotSmall.lean` | the `attained`-at-the-anti-diagonal proof replaced by an explicit `h1 : a * (-a) = -(a^2)` route | — |
| `tooling/freeze/formal-pilot-small-inequalities.txt` | the campaign's **first freeze carrying `S1`–`S4`**, with statement 1 declared an instrument | — |
| `assessments/FORMALISATION-PILOT-2026-09-26.md` | the measured cost, and the four things the pilot does not establish | — |

## Deliberately not landed

| finding | why not |
|---|---|
| any edit to the note | the pilot is instrument work about the *campaign*, not a result about the selection problem; a note row would also move the row invariant for no mathematical gain |
| raising the remaining 76 candidates in this run | the pilot's deliverable was the cost; a pilot that also does the work has no measured boundary |
| touching `Mathlib` or `lake` configuration to speed compiles | compiles already run in 4–5 s; there is nothing to buy |

## For the weekly job

- No engine issue arises from this pilot. The one engine finding in this area is already filed as
  `2026-09-26-masa-substance-anchor / ISSUE-1` (no anchor slot for `S1`–`S4`), which is what made this
  freeze carry them in the freeze file instead.
- The **workflow-layer** recommendation to make the fidelity round-trip a mandatory channel when raising
  candidates is in `FORMALISATION-PILOT-2026-09-26.md` §5 and needs the author's decision, not a weekly job.
