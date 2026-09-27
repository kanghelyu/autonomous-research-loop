# Run 2027-04-25-masa-density-structural

| | |
|---|---|
| opened | 2026-09-25T02:04:06+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-oprh-density-structural-pairs` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T02:07:51+08:00 |

## The question, verbatim

> Row (FZ) (run ar-run-masa-oprh-density-second-family, this window) extended the density hypothesis to a second, strictly larger family -- 3 sites in P_3, F(v) = sum_i x_i[v_i=sigma_i] + sum_{e,k} y_{e,k}[v_a=v_b=k] with x_i > 0 and squared diagonal coupling components y_{e,k} >= 0, nine parameters on the positive orthant carrying Lebesgue measure -- and found, in its pair census of 9477 (sigma,pair) instances, exactly 288 STRUCTURAL pairs on which D_{v,w} = F(v)-F(w) is IDENTICALLY zero (F being affine in the nine parameters, D is linear with coefficients in {-1,0,1}). Its verdict has three parts and the third is a NAMED gap: proved (non-structural), box-decided (structural pairs at the maximum: zero on the declared box, smallest margin exactly 1), named (the family-level structural question). Naming it was right, because a structural pair is two DISTINCT triples with identical profiles, so a maximal structural profile would be a genuine density FAILURE of positive measure -- exactly the failure this family was declared to look for, and the most consequential open question in the density half.

Question: decide the family-level structural question on the declared nine-parameter family -- decide whether a maximal profile can be STRUCTURAL, equivalently whether the parameter set admitting a structural maximiser has POSITIVE MEASURE, has EMPTY interior, or is contained in a proper algebraic subset which you exhibit. (i) Characterise the 288 structural pairs STRUCTURALLY rather than by enumeration: say exactly which (sigma, pair) instances admit D identically zero, give the linear-algebra reason (the span of the profile vectors), and DERIVE the count 288 from that characterisation rather than reporting it. (ii) Decide the maximiser question for those pairs: for each structural pair (v,w) exhibit either an exact parameter point at which v and w are BOTH maximisers with v != w (a positive-measure failure witness, with exact coordinates and the dimension of the maximiser locus), or an exact proof that no parameter point makes a structural pair maximal simultaneously -- a linear-programming or cone certificate is acceptable and preferred. Mandatory control: on the declared box the answer must reproduce row (FZ)'s zero structural pairs at the maximum and its smallest margin exactly 1, and the non-structural part must reproduce (FZ)'s 9189/13824 split. A positive-measure failure is a headline result and must carry its exact witness; a proof that no such failure exists must carry its certificate, and must say exactly what it closes about the density half -- and it must NOT be reported as closing (RH)'s non-degeneracy clause, which is a different object. Deliverable: the structural characterisation of the 288 pairs with its derivation, the maximiser verdict with exact witnesses or certificates, the mandatory controls, and the exact statement of what the density half now rests on.

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: the family-level structural question of row (FZ) is decided: the structural pairs are exactly those with equal profiles (derived count 288), and all 288 carry a cone certificate whose strict increase sits at an x-coordinate, so no parameter point makes a structural pair maximal; the three mandatory controls reproduce row (FZ), and the density half on this family now rests on the 9189 non-structural hyperplanes plus the certificates
- the criterion discharged by: F1, F2, F3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 F1,F2,F3 frozen; G3 artifacts/out/STRUCTURAL_PAIRS.json; G4 ar verify 3/3; G5 review/REVIEW.md; G6 F1,F2,F3; G7 ar anchor --met

## What the run established

Decides row (FZ) named family-level gap negatively: the structural pairs are the equal-profile pairs (count derived as a sum of binomial coefficients), every one is certified never to be maximal by a dominating profile strictly increasing at an x-coordinate, and the density half rests on the hyperplane union plus these certificates.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
