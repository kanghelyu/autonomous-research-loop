# Run 2026-10-04-masa-cycle-consistency

| | |
|---|---|
| opened | 2026-10-04T06:27:07+08:00 |
| agent | trae |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/andy-lyu/TRAE/masa-selection-2026-09-20/records/cycle-consistency` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-10-04T06:57:11+08:00 |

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
- terminal reason: The triangle's reduction statement, the exact holonomy criterion (both sign branches), and the cycle pairwise-insufficiency witness are certified (the criterion was corrected after an independent FAIL audit). It is PARTIAL, not SOLVED: no closed form for the triangle maximum, and general graphs with several cycles / degenerate cycles are not characterised. Q3/M3, Q4, Q8/P7 and the 34 formalisation items are untouched.
- the criterion discharged by: The triangle (3-cycle): the reduction stops at two spheres (no leaf); max R = U iff there is a unit n2 in TRS(J12) cap TLS(J23) with n1=+/-J12 n2/s12 in TRS(J31) and n3 = +/- J31 n1/s31 (holonomy up to sign, i.e. TWO linear branches J23^T n2/s23 = +/- J31 J12 n2/(s31 s12)); and the clean witness J12=diag(3,3,1), J23=diag(2,0,0), J31=5e_xe_y^T has all three 2-edge sub-chains aligned yet the criterion fails under both branches, so max R < U=38.
- gates and the evidence cited for each: S1 bound R<=U on 7680 exact grid pairs (0 violations); S2 criterion on 300 designed triangles holds 153, all 153 attain R=U exactly, fails 147; S3 clean witness (3 pairs aligned, criterion false both branches, U=38, grid R>=34) + 347 further cases in 2000 tries; S4 aligned rank-one cyclic control attains U=38; S5 both sign branches (J31=-5e_ze_x^T and +5e_ze_x^T) attain U=38; certified run verify-run1 manifest valid ALL PASS 5/5; independent audit first FAIL (sign branch) then PASS-WITH-CAVEATS after the fix (1500/1500 own-vs-shipped, 150/150 sufficiency, 0/2462 necessity refutations)

## What the run established

Extended 4.4 to the first graph with no leaf (the triangle). The reduction stops at two spheres; U-attainment is an exact holonomy criterion around the cycle, valid up to the sign ambiguity of the forced partners (two linear branches); and pairwise alignment of all three 2-edge sub-chains is insufficient (clean witness, U=38, max R<U). The independent audit first returned FAIL because the first criterion kept only one sign branch (only sufficient); the criterion was rebuilt with both branches, re-certified 6 checks->5/5, and re-audited PASS-WITH-CAVEATS. No product edited; no push, no submission. Open: closed-form triangle maximum and general/multi-cycle graphs.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
