# Run 2027-04-04-masa-multimax-forced

| | |
|---|---|
| opened | 2026-09-25T01:48:45+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-multimax-zero-forced-coupling` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T02:06:37+08:00 |

## The question, verbatim

> Run ar-run-masa-multimax-zero-kernel proved the sufficiency half of the multi-maximiser zero criterion at arbitrary N and arbitrary edge set, and located the mechanism: the criterion is decided by whether the off-axis endpoint's coupling can be compensated, so the zero set of the multi-maximiser fraction is structural rather than a smallness phenomenon (row (FD): if every field lies on the coupling axis then the all-axis tuple strictly dominates and no datum is multi at all). Question: decide the criterion under a FORCED coupling -- i.e. on a declared box where the coupling on the witness edge is held at a declared value (start with c = 1 forced, then the forced values 2 and 1/2) rather than being free. Give the exact multi-maximiser count, the exact condition for a datum to be multi, and whether the zero-fraction conclusion survives forcing (the FD mechanism would predict it can fail, since a forced coupling can be off the field axis -- decide whether that prediction is right). State the box, the tie rule, and the exact counts, and report the first datum (if any) at which the fraction is non-zero under forcing, with its exact data. Deliverable: the declared forced box, the exact condition, the exact counts, and the verdict on the FD mechanism's prediction under forcing.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the forced box decided exactly: the forced boxes partition the free box (108909+100917+96441=306267 multi, 3*350800+336=1052736 data), the zero-fraction clause survives forcing, the single-vertex compensation reading is refuted with 12371 counted counterexamples and a two-site witness, and the forced-value law m_a^2 = r^2 makes r = 1/2 (not r = 2) the destructive value, driving K_2 to fraction 0
- the criterion discharged by: X1, X2, X3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 X1,X2,X3 frozen; G3 artifacts/out/MMFORCED.json; G4 ar verify verified=3 failed=0 open=0; G5 review/REVIEW.md; G6 X1,X2,X3; G7 ar anchor --met

## What the run established

Under a forced coupling the multi-maximiser criterion is decided exactly: the forced boxes partition the free box, the zero-fraction clause survives, the compensation is a multi-site event (12371 counted counterexamples to the single-site reading) obeying m_a^2 = r^2, so r = 1/2 removes the tie and K_2 has fraction 4/16 at r = 1 and r = 2 but exactly 0 at r = 1/2.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
