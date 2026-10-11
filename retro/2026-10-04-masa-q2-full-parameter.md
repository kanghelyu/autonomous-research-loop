# Retrospective: run 2026-10-04-masa-q2-full-parameter

- run closed: 2026-10-04
- terminal state: PARTIAL
- written by: trae (the orchestrator of the run)
- written: 2026-10-04
- material read: `ISSUES.md`, `RECORD.md`, `OUTPUTS.md`, the deliverable, the audit

## 1. What the run established

The **full-parameter T2 maximiser theorem**: for all `L,M ≥ 0`, all `g ∈ ℝ³` and all unit `a,b`,
`F(a,b)=K ⟺ W_b a = (K−Mb_z²)a`, with the degenerate boundaries inside the quantifier. The proof is a
chain of exact symbolic identities (S1–S4) whose factors are each nonnegative on their stated branch,
plus an exact completing-square scalar lemma; the equality step is a Rayleigh argument. Exact data checks
cover 16 branch samples (3600 pairs) and 8000 random pairs, and an independent audit tested 3.24M exact
pairs with no counterexample. **Would these claims answer the criterion as written before they existed?**
Yes: `records/m1-t2-argmax` §6 named exactly this implication ("the general statement still needs the
equality analysis as a symbolic implication chain"), and the Q2 acceptance row asks for a "full-parameter
restricted theorem and controls". The run closes that residue and does not narrow the target.

## 2. Where the workflow cost time

- Reading/branch-selection (about a third of the work): the campaign has three overlapping T2 records
  (`project-audit/t2`, `m1-t2-argmax`, `m2-t2-hessians`) plus `q2-masa-bridges`; deciding which one owned
  the open implication required reading all four. The plan's §11 Q2 row did not name the residue; only
  `m1-t2-argmax` §6 did. A one-line "first unproved implication" in the Q2 row would have removed this.
- One debug round: the instrument's first run reported a *spurious* certificate failure (375 violations)
  produced by a one-character arithmetic typo in `delta_of`, and six spurious u-table mismatches produced
  by three non-unit test vectors. Both were caught in-run; see §3.

## 3. What the run got wrong

1. **`K = max(S, L + M * g₃²)` instead of `L + M + g₃²`.** False verdict it would have produced: "the
   theorem's certificate fails at 375 of 3600 pairs", i.e. a refutation of a true theorem. Caught only
   because the *equivalence* counter and the *certificate* counter share no code; had the certificate been
   derived from the equivalence it would have been invisible (the campaign's recurring tautological-check
   shape).
2. **Non-unit test vectors `(3/5,4/5,3/5)`** (norm² `34/25`) in the u-table tests. False verdict: six rows
   of the u-table declared wrong. Caught by the predicted-vs-measured comparison; an `isunit` assertion
   now guards the whole grid.
3. **A hardcoded `"0 mismatches/violations"` string** in one detail line, which could have printed a
   pass-looking message with a nonzero counter. Caught by reading the code against the counter.

None of the three is a mathematical defect; the corrected instrument is the certified one (S5 mismatches
was 0 before and after).

## 4. Which layer each finding belongs to

| finding | layer | landed now? |
|---|---|---|
| Q2 row does not name its first unproved implication | brief | no (issue) |
| certificate and equivalence counters must share no code (again) | workflow | no (recurring; issue) |
| unit-vector assertions on every declared grid | workflow | yes (instrument) |

## 5. Would the amendment have been right *before* this run?

- "Name the first unproved implication in each §11 row": **yes** — the information existed in
  `m1-t2-argmax` §6 and in the Q2 acceptance row before this run; it is not fitted to this run.
- "Every declared vector grid asserts `|v|=1`": **yes** — the trap is generic, not specific to this run.
- "Certificate counters must not be derived from the equivalence counters": **partially** — it is the
  fourth sighting of the same shape, so it is a real pattern, but the concrete remedy depends on the
  instrument; keep in the issue ledger.

## Landed in this retrospective

| file | what changed | version |
|---|---|---|
| `records/q2-full-parameter-t2/verify_t2_classification.py` | `isunit` assertion over the whole declared grid; S6 detail prints its counter | run artifact |
| `records/q2-full-parameter-t2/REPORT.md` | §3 u-table header corrected to the `δ_B=0` candidate reading (audit F10); S9 wording (F11); §8 audit outcome added | run artifact |

## Deliberately not landed

| finding | why not |
|---|---|
| add a "first unproved implication" field to every §11 row | a plan edit; the week's job should batch it |
| a global "no shared helper between two verdicts" lint | no engine change is authorised from this run |

## For the weekly job

Cluster with the earlier tautological-check findings (windows 24/25/26/29 and this one): layer
**workflow** — two verdicts that must be independent sharing a helper. Also cluster the **brief** finding:
§11 queue rows should carry their first unproved implication, as `m1-t2-argmax` §6 did for Q2.
