# Retrospective: run 2026-10-04-masa-ladder-single-string

- run closed: 2026-10-04
- terminal state: PARTIAL
- written by: trae (the orchestrator of the run)
- written: 2026-10-04
- material read: `ISSUES.md`, `RECORD.md`, `OUTPUTS.md`, the deliverable, the audit

## 1. What the run established

A **sufficient** condition for the corner reduction of the axis model (every term a single Pauli string,
fields included) and the **obstruction** (a multi-string term on a support), with three exact minimal
counterexamples (off-axis field, two-body, three-body) and a finite calibration showing both sides
(58 of 237 multi-entry `J` obstruct, 179 do not). It is **not** an if-and-only-if. This corrects the
ladder's framing (obstruction keyed to multi-string terms, not degree/off-axis-ness). **Would the claims
answer the criterion as written before they existed?** Partly: §4.4 asked for "the actual theorem and new
obstruction at each level"; the run gives a corrected sufficient condition + obstruction, not a complete
characterisation — recorded as PARTIAL.

## 2. Where the workflow cost time

One major correction round. The first version stated Theorem A without its field hypothesis and claimed
an exact dividing line (iff); the audit refuted both, and the fix required a new check (`S2b`),
a rewritten §2/§4/§7 and a re-certification. Both errors were in the **statement**, not the algebra of
the checks the instrument actually ran (S2 used axis-aligned fields throughout, so its PASS was true but
narrower than the stated theorem).

## 3. What the run got wrong

1. **Theorem A omitted the field hypothesis.** The proof wrote `(h·n)² = Σ h_a² n_a²`, dropping the
   cross terms; for an off-axis field the corner reduction fails (`V=X₁+Y₁`: interior 8 > corner 4).
   False verdict: "every single-string V satisfies the corner reduction", refuted by a one-site model.
2. **The "exact iff" was false.** Multi-string terms need not obstruct (`xx:1,yy:1`). False verdict: an
   if-and-only-if characterisation, refuted by a two-entry `J`.
3. **A control added rather than mutated a `J` entry.** No mathematical effect, but the control did not
   test what it claimed.

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| a theorem proved for axis-aligned fields but stated without that hypothesis | brief | yes (Theorem A restated; S2b added) |
| an iff claimed from one direction + examples | brief | yes (§4 restated; S4 counts both sides) |
| a control that varies the wrong object | workflow | yes (S5 datum) |

## 5. Would the amendment have been right *before* this run?

- "State every hypothesis the proof actually uses (here: axis-aligned fields), and test it": **yes** —
  the field hypothesis is generic, not fitted to this run.
- "Never write 'iff' from one implication plus witnesses; count both sides": **yes** — this is the third
  same-session instance (Q5's novelty iff, K=3's no-obstruction headline, this iff).

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `records/ladder-single-string/REPORT.md` | Theorem A restated with the field hypothesis; §4 sufficient-not-iff; §7 defects; §9 audit outcome | run artifact |
| `records/ladder-single-string/verify_ladder_line.py` | check `S2b` (off-axis field obstruction); corrected `S4` (both sides) and `S5` (mutation) | run artifact |

## Deliberately not landed

| finding | why not |
|---|---|
| a skill rule "no iff without both directions" | a skill change; the weekly job batches it with the Q5/K=3 novelty findings |

## For the weekly job

Cluster the three same-session scope/novelty findings (Q2 F9, Q5 F1–F3, K=3 F1, this F1/F2): layer
**brief** — state the exact hypothesis used, test the worst-case family member, and do not claim an iff
from one direction. This is now the dominant recurring defect of the session.
