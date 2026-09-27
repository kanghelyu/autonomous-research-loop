# Run 2027-07-01-masa-param-audit

| | |
|---|---|
| opened | 2026-09-25T09:14:12+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/arl-linux-bundle/workspace-6ab0d4b1a90d7a89d0792494/ar-run-masa-claim-param-name-audit` |
| status | closed |
| terminal state | **SOLVED** |
| closed | 2026-09-25T09:23:37+08:00 |

## The question, verbatim

> FROZEN QUESTION — claim-param-name-audit
id: 2027-07-01-masa-param-audit
Lane: symbolic (trust / engine-hygiene).

WHY: three variants of ONE parse trap have now cost runs in two lanes. (a) a declared claim parameter named
`S` silently skips the symbolic channel, because `parse_expr` falls back to sympy's `S` singleton when the name
is not in the declared free list (run 2027-06-10-masa-inplane-axis, whose J2/J3 were downgraded to finite
scope); (b) digit-suffixed names such as `u1` mis-parse as `u*1` when the free list is empty (reported by the
same lane); (c) the same family again in a claim whose sympy was equal only after params substitution, passing
`independent_recompute` while failing `symbolic_identity`. Each cost a scope downgrade or a triaged claim, and
the freeze forbids the repair — so prevention is the only remedy and it needs a rule that is checked, not
remembered.

DELIVERABLES:
(1) Enumerate, over every landed run's recorded claims, the declared parameter names and flag every one that
    collides with a sympy singleton or mis-parses under an empty free list; give the exact set of offending
    names with the run ids and claim ids that use them.
(2) State the RULE that prevents the family, precisely enough to put in a lane brief (e.g. "never name a claim
    parameter after a sympy singleton; prefer multi-character names without digits"), and say which names are
    already safe.
(3) MANDATORY CONTROLS: the `S` case reproduced (a claim parameter named `S` downgrades the symbolic channel);
    the `u1` case reproduced (mis-parsed as `u*1`); and the form that passes BOTH channels reproduced --
    lhs and rhs written as the SAME expression over the declared params with the artefact column mapped
    through `columns`, as ar-run-masa-rank3-minimal-polynomials does.

HONEST BOUNDARY: an audit of NAMES and recorded registrations, not new mathematics; a flagged name is not a
wrong result -- say explicitly which flagged claims were only downgraded in scope and which (if any) reached a
wrong verdict; do not edit any closed run's files; thm:generic stays conditional on (RH).

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **SOLVED**
- terminal reason: 5/5 claims verified at symbolic scope, the criterion discharged; the audit enumerates the parse-trap family over the whole recorded population and reproduces the three controls through the engine's own channel
- the criterion discharged by: Q1, Q2, Q3, Q4, Q5 (symbolic scope): the population scan with every uncovered identifier classified by the engine's own parser (983 records, 951 faithful, 32 at risk), the structural risk class (171 claims with params, 87 with free, 84 without), the 48 offending names split 41 letter-split / 7 sympy-object, the verdict classes with no wrong verdict shown (26 verified / 3 failed / 3 open), and the three controls reproduced through verify.ch_symbolic_identity
- gates and the evidence cited for each: G0 review/SCOPE.md; G1 review/LITERATURE.md; G2 Q1--Q5 frozen; G3 artifacts/out/PARAM_AUDIT.json; G4 ar verify 5/5; G5 review/REVIEW.md; G6 Q1--Q5; G7 ar anchor --met

## What the run established

The identity channel parses with sympy.free only, so of 983 recorded claims 32 are decided on an expression other than the declared one and 84 declare params without free; the 48 offending names and the rule that prevents the family are enumerated, with no wrong verdict shown.
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
