# Run 2026-12-17-masa-thinness-reading

| | |
|---|---|
| opened | 2026-09-24T16:46:12+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-thinness-exact-reading` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-24T16:50:14+08:00 |

## The question, verbatim

> `thm:generic`'s thinness hypothesis is used as the phrase 'the failure set is thin'. Give the strongest exact reading that is TRUE for the failure set `{ min_i rho_i <= 0 } = { P > 0 }`: is it (a) closed, (b) of empty interior, (c) of Lebesgue measure zero, (d) contained in a proper algebraic subset, (e) none of the above -- and which of these readings the note's own argument actually needs. Row (BR) F4 already proved the set is open and non-empty, so (a) and (b) are settled; decide (c) and (d) exactly, give a kernel proof for each reading that holds, and write the exact sentence `op:RH` must carry.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertions (N1,N2,N3) passed every verification channel at symbolic strength; the four thinness readings are tabulated exactly against the strict failure set {P>0} (none holds), the non-strict set {P>=0} (only closedness) and the degeneracy locus Z(P) (all four, with (d) strongest); Z(P) is two distinct irrational lines with the exact rational empty-interior witness (0,0); the failure set contains an exact rational open square (min P = 133/20)
- the criterion discharged by: N1, N2, N3 (symbolic scope; exact-rational channel scripts/read_check.py)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 N1,N2,N3 frozen; G3 artifacts/out/READ.json; G4 ar verify 3/3 verified at symbolic; G5 review/REVIEW.md; G6 N1,N2,N3; G7 ar anchor --met

## What the run established

Thinness readings for the (BR) margin rho = -(25/384) P: against (a) closed, (b) empty interior, (c) Lebesgue measure zero, (d) contained in a proper algebraic subset, the strict failure set {P>0} answers FALSE to all four, the non-strict set {P>=0} answers true only to (a), and the degeneracy locus Z(P) answers true to all four with (d) the strongest; Z(P) is the union of the two distinct irrational lines beta = ((25 +- sqrt 1201)/24) alpha with the exact rational empty-interior witness (0,0); the failure set contains the rational square |alpha-1| <= 1/10, |beta-3| <= 1/10 whose exact minimum of P is 133/20 > 0, so op:RH's thinness hypothesis must name Z(P)
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
