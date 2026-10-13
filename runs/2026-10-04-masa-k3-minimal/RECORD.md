# Run 2026-10-04-masa-k3-minimal

| | |
|---|---|
| opened | 2026-10-04T03:22:29+08:00 |
| agent | trae |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/andy-lyu/TRAE/masa-selection-2026-09-20/records/k3-minimal-model` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-10-04T03:32:22+08:00 |

## The question, verbatim

> Use Skill: autonomous-research-loop continue researching according to plan

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **PARTIAL**
- terminal reason: Plan 4.2 and the K=3 rung of 4.4 are covered and certified. It is PARTIAL, not SOLVED, because it treats the minimal n=3 instance only: the general K=3 (n>3, and which multi-string three-body terms obstruct) and 4.4 rungs 4-5 (general off-axis, general two-body) remain open, as does the ladder 2->3 passage; Q3/M3, Q4, Q8/P7 and the 34 formalisation items are untouched.
- the criterion discharged by: Plan 4.2 (minimal K=3 model at n=3) and the K=3 rung of 4.4: the specified n=3 three-body instance V=sum h_i X_i + g Z1Z2Z3, its exact optimum 8*max(H,g^2), the all-maximiser equality condition, the maximiser set (all-z/all-x by the g^2 vs H threshold; zero-field free directions), a direct 8x8 verification of the note's closed form for a three-body term, and the corrected obstruction finding (single-Pauli-string term unobstructed; a multi-string term Z1Z2Z3+X1Z2Z3 has an interior maximiser beating all corners)
- gates and the evidence cited for each: S1 8x8 symbolic; S2 79860 exact points 0 mismatches; S3 optimum 200 data; S4/S4b maximiser set incl zero fields; S5 single-string hyperedge; S5b multi-string interior-maximiser counterexample; S6 controls fire; certified bounded run verify-run1 manifest valid ALL PASS 9/9; independent audit PASS-WITH-CAVEATS (156290 exact points reproduced; its counterexample folded)

## What the run established

Closed plan 4.2: the minimal K=3 model V=sum_{i=1}^3 h_i X_i + g Z1Z2Z3. Verified the note's prop:anyK closed form DIRECTLY for a three-body term by an explicit 8x8 computation (Phi_V = sum_s Tr(p_s V)^2 = 8(sum h_i^2 n_ix^2 + g^2 n_1z^2 n_2z^2 n_3z^2)); exact optimum max_C Phi_V = 8*max(H,g^2); all-maximiser equality condition and the maximiser set (all-z iff g^2>H, all-x iff H>g^2, both iff g^2=H, plus zero-field free u-directories). Corrected 4.4 finding, driven by the independent audit: the K=3 obstruction is keyed to the number of Pauli strings sharing a support, not to the degree - the specified single-string term is unobstructed (multilinear, hyperedge closure), but V=Z1Z2Z3+X1Z2Z3 has Phi/8=n_2z^2 n_3z^2(n_1z+n_1x)^2, not multilinear, with an interior axis attaining Phi=16 > every corner's 8. Instrument 9/9 PASS, certified bounded run verify-run1 (manifest valid), independent audit PASS-WITH-CAVEATS. No product edited, no push, no submission.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
