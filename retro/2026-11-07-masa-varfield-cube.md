# Retrospective: run 2026-11-07-masa-varfield-cube

- run closed: 2026-09-23T19:58 (see RECORD.md)
- terminal state: **SOLVED** — 3/3 claims verified at `kernel` scope
- written by: the run's own agent (engine run, fifth wave, PLAN-runs47plus.md §3 R50)
- written: 2026-09-23
- material read: `ISSUES.md`, `RECORD.md`, `decisions.md`, `progress.log`,
  `archive/failures.jsonl`, `claims.jsonl`, `lean/round1/C1.lean`,
  `artifacts/out/VARCUBE.json`, `artifacts/provenance.jsonl`, the deliverable

## 1. What the run established

The cube-to-product-MASA passage is kernel for the anisotropic Ising chain whose field **and**
coupling vary from site to site: the functional sees an axis only through `(x_i², z_i²)` and is
nondecreasing in each squared `x`-component (W1); with `h_i ≠ 0` at every site every product-MASA
maximiser is flat with `x_i² = 1 - z_i²` (W2); and cube maximisers and product-MASA maximisers
correspond in both directions, the value is constant on a per-site sign orbit, and under a unique cube
maximiser the maximiser set is exactly the flat axis tuples carrying its square profile (W3). This
closes `A-3` of `LONG-TERM-PLAN.md`.

**Would the claims answer the criterion as written before they existed?** Yes, and the frozen
projection never moved: the anchor stamp is `ef19dd44803152ff`, the criterion demands three kernel
statements in a fresh `import Mathlib` file plus a run-level exact-rational numeric channel with teeth,
and the file is 338 lines with 0 errors and 0 warnings while the channel's six teeth are all refuted.
The criterion named the "fresh file, no cross-tree merge" requirement explicitly, and it is met: the
two long trees are the blueprint for the shape of the argument, not an import.

## 2. Where the workflow cost time

- **SCOPE → EXECUTE**: no cost. The Lean file was written once and compiled clean in one pass
  (4.5 s), and the numeric channel passed on its first run; the abort rule of the PLAN did not fire.
- **VERIFY**: the one cost of the run. The first battery run reported 1 verified / 2 failed on the
  `lean_statement_fidelity` round-trip half (*"back-translation dropped numbers from the original:
  [2]"* for W1 and W3). Diagnosis and repair took one round: `mkclaims.py`'s `roundtrip.informal` was
  the poly run's generic placeholder, carrying no numeral. Recovery per `references/pitfalls.md` §26:
  real back-translations, re-registration through `Run.rewrite_claims`, re-freeze, second battery run
  (3 verified / 0 failed). It cost a full re-verify; the re-freeze reported the **same claim hashes**,
  which is the point worth keeping — no frozen criterion moved, so the criterion was not relaxed to
  make a check pass.
- **No gate was closed twice, no sub-agent was spawned** (all roles recorded `inline`, honestly).

## 3. What the run got wrong

- **The back-translation placeholder.** `mkclaims.py` inherited a generic `informal` sentence from
  `ar-run-masa-poly`. **The false verdict it would have produced:** W1 and W3 reported *failed* at
  `finite` scope although `lean_kernel` and `lean_obligations` passed on the same statements — a
  reader would have taken the mathematics for unproved. The mirror false verdict: padding the
  `informal` with numerals merely to pass the channel would have certified a back-translation that
  never happened. Landed: a real per-claim back-translation; recorded as ISSUE-5 (`workflow`).
- **ISSUE-1..4** are boundaries, not mistakes: the cited trace factorisation, the cube maximum left
  where it was, the profile-versus-tuple distinction, and the axis-model restriction. Each carries the
  false verdict it would have produced if left implicit.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| ISSUE-1 cited trace factorisation | question | no (cited boundary, earlier runs own it) |
| ISSUE-2 cube maximum not re-derived | question | no (the correspondence needs no closed form) |
| ISSUE-3 multiplicity is of the profile | question | no (stated in the claim and the docs) |
| ISSUE-4 family is the axis-model chain | question | no (the family's own restriction) |
| ISSUE-5 mkclaims roundtrip placeholder | workflow | yes (real back-translation written; template defect filed) |

## 5. Would the amendment have been right *before* this run?

- **A real `roundtrip.informal` per claim**: yes. The round-trip numeral check is an engine rule
  documented in `references/pitfalls.md` and `workflow/lessons.md`; a template that cannot satisfy it
  is a template that will fail for every run whose prose carries a numeral. This is not fitted to R50.
- **Re-freezing after the correction**: yes, and the evidence that it is honest is that the frozen
  hashes did not change. A re-freeze that *did* move a criterion would have to be reported differently.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `ar-run-masa-varfield-cube/mkclaims.py` | a real `informal` back-translation per claim (was the poly template's placeholder) | this run |
| `ar-run-masa-varfield-cube/lean/round1/C1.lean` | the fresh passage, 338 lines, 0 errors / 0 warnings | this run |

## Deliberately not landed

| finding | why not |
|---|---|
| the trace factorisation for this family | it is three earlier runs' kernel content and is cited; re-proving it here would be a cross-tree merge |
| the cube maximum with the twice-variable `W(S)` | the correspondence consumes no closed form; adding it would enlarge the file without serving the question |
| a claim about the quotient by the sign group | nothing in the project consumes it; the distinction is stated in the claim's `gaps` |

## For the weekly job

- `ISSUE-5` (layer `workflow`): the `mkclaims.py` template shared by the masa runs writes a generic
  `roundtrip.informal`; cluster it with the `references/pitfalls.md` §26 entry and with any other run
  that hit the round-trip numeral channel. The engine-side fix (refuse to register when the prose's
  numerals are absent from the `informal`, or default the `informal` to the prose) belongs to the
  template, not to a run.
- `ISSUE-1..4` (layer `question`): boundaries to carry forward with the `A-3` line in
  `LONG-TERM-PLAN.md`; the next run needing the reduced statements can instantiate them from
  `/home/kanghelyu/lean-mathlib4/arl-scratch/masa-varfield-cube/C1.lean`.