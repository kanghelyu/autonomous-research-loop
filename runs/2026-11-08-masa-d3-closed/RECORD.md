# Run 2026-11-08-masa-d3-closed

| | |
|---|---|
| opened | 2026-09-23T20:05:52+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-d3-closed` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-23T20:18:11+08:00 |

## The question, verbatim

> Is there a one-parameter family of `d = 3` instances, with rational data and closed-form excess, on which the corner reduction fails exactly — filling referee item A7 with an exact rational instance rather than the numeric witness?

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 3 assertion(s) passed every verification channel
- the criterion discharged by: C1, C2, C3 (symbolic scope)
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 C1,C2,C3; G3 artifacts/out/D3CLOSED.json; G4 C1,C2,C3; G5 review/REVIEW.md; G6 C1,C2,C3; G7 ar anchor --met

## What the run established

A rational one-parameter d=3 family V_lam = Zhat(x)Zhat + lam(Yhat(x)1+1(x)Yhat) (Yhat = U0 Zhat U0^T, U0 rational orthogonal) has the closed-form family value S2^2+12 lam ST+lam^2(6T2+18) over Q; at lam=1 the excess E(t)=32t(36-42t+48t^2-10t^3)/(9(3t^2-2t+3)^2) is positive on [1/4,3] by a Sturm root count (E(1)=64/9), while on the nearby coupling-off family lam=0 the reduction holds (S2-5=-16t^2/(9t^2-6t+9)<=0, Phi_0<=25); the probe moves the certified interval to [1/4,4]. 3/3 claims verified at symbolic scope.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
