# Run 2026-10-04-masa-cycle-general

| | |
|---|---|
| opened | 2026-10-04T06:58:14+08:00 |
| agent | trae |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/andy-lyu/TRAE/masa-selection-2026-09-20/records/cycle-general` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-10-04T07:28:23+08:00 |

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
- terminal reason: The signed-holonomy criterion for every cycle C_n is proved and certified, the n=3 case recovers the triangle, and a C_4 strictness witness is given. It is PARTIAL, not SOLVED: no closed form for the C_n maximum, and general graphs with several independent cycles (a coupled constraint system) are not characterised. Q3/M3, Q4, Q8/P7 and the 34 formalisation items are untouched.
- the criterion discharged by: For a cycle C_n with edges J_i (n_i left, n_{i+1} right), max R = U iff there is a unit n0 in S=[TRS(J_{n-1}) cap TLS(J_0)] cap INTERSECTION_{i=0}^{n-2}{n:(J_i^T...J_0^T)n in TLS(J_{i+1})} with M n0 = +/- n0, M=J_{n-1}^T...J_0^T/prod smax (signed holonomy of the forced transfer product); n=3 recovers records/cycle-consistency; a degenerate C_4 has all four 2-edge sub-chains aligned yet the criterion fails (U=45, max R ~44.0017<45).
- gates and the evidence cited for each: S1 bound R<=U on 14400 exact grid pairs; S2 criterion n=4,5 holds 180/180 attain R=U exactly (fails 180); S3 rotation invariance 360/360; S4 C_4 witness (four pairs aligned, criterion false, U=45, grid R>=30); S5 aligned closed C_3,C_4,C_5 and sign-gauge controls; certified run verify-run1 valid ALL PASS 5/5; independent audit PASS-WITH-CAVEATS (criterion 450/450 own-vs-shipped, sufficiency 225/225, necessity unrefuted 596 instances, orientation matters 215/450, witness maxR~44.0017<45)

## What the run established

Generalised 4.4 from the triangle to every cycle C_n: U-attainment is a signed fixed point of the forced transfer product around the cycle (M n0 = +/- n0), n=3 recovering the triangle holonomy, with a degenerate C_4 strictness witness (all 2-edge sub-chains aligned yet max R<U). Exact rational throughout; a rotation-invariance control caught and fixed a closing-transfer orientation bug. Independent audit PASS-WITH-CAVEATS, no claim falsified. No product edited; no push, no submission. Open: closed-form cycle maximum and general multi-cycle graphs.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
