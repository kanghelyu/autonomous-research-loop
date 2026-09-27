# Run 2027-06-19-masa-n4-field

| | |
|---|---|
| opened | 2026-09-25T09:11:40+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-n4-general-field-pattern` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T09:13:53+08:00 |

## The question, verbatim

> FROZEN QUESTION — n4-general-field-pattern
id: 2027-06-19-masa-n4-field
Lane: symbolic.

WHY: run 2027-05-26-masa-n4-general (note row (IO)) assembled the four-site modulus exactly, but on a box with
DECLARED field patterns on sites 3 and 4 and ZERO fields on the pair. Its own stated boundary is that the
field pattern is declared, so the general field pattern of the four-site object is not decided --- and fields
on the PAIR sites are precisely where row (IA)'s mechanism acts (the field can repair the pair block), so the
excluded case is the mathematically interesting one, not a technicality.

DELIVERABLES:
(1) On a declared four-site box, allow non-zero fields on ALL four sites and decide whether the assembly law
    c*_4 = min over the decoupled blocks still holds, or give the exact datum where it fails.
(2) Decide whether the pair block's own modulus (s1^2 - s2^2)/2 survives when fields act on the pair, or is
    replaced by a fielded modulus --- and if replaced, state the new closed form or the exact obstruction.
(3) MANDATORY CONTROLS: row (IO)'s assembly reproduced on its own box (fields on 3,4 only, zero on the
    pair); row (IA)'s field-repair threshold reproduced on the pair (circle survives iff 2 tau^2 <= 1); and
    the witness spectrum (2,1,0) with h3 = h4 = e_z reproduced at c*_4 = 1.

HONEST BOUNDARY: a declared box of spectra and field patterns only -- a box statement is a box statement;
state the field convention explicitly (row (HA)'s), since the campaign has already been bitten once by an
undeclared convention; no drop failure is claimed; min_i rho_i <= 0 is never reported as a drop failure;
thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the reading of 'the pair block's own modulus' is settled by row (IO)'s own counts: (s1^2-s2^2)/2 is the ratio at the SECOND singular pair (x=(u1,v1) to y=(u2,v2): F(x)=s1^2, F(y)=s2^2, D=2), and the infimum reading gives 0 at every datum and so mispredicts all 30 of row (IO)'s recorded positive data, while the second-pair reading reproduces its 40 vanishing / 30 positive exactly using only which 2 of the 7 patterns carry a zero field; the freeze's deliverable (2) is then answered -- with fields on the pair the second singular pair is not defined, so the pair term is REPLACED by the different functional B=(s3^2+2lambda^2-s1^2)/2 of 2027-06-02-masa-fielded-range, the two differing by (s1^2-s2^2)/2=3/2 at (2,1,0), lambda=0; row (IS)'s 21-data corner reproduced; 4/4 claims verified at symbolic scope, gates G0--G7 closed, anchor discharged
- the criterion discharged by: S1, S2, S3, S4 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 S1--S4 frozen; G3 artifacts/out/N4G.json; G4 ar verify 4/4; G5 review/REVIEW.md; G6 S1--S4; G7 ar anchor --met

## What the run established

the four-site pair-block modulus is the SECOND-pair ratio (s1^2-s2^2)/2, refuting the infimum reading by row (IO)'s own 30 positive data, and it is REPLACED (not rescaled) by the fielded two-site modulus when fields act on the pair -- the exact obstruction to lifting row (IO)'s formula
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
