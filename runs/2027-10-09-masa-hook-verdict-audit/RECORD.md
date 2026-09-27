# Run 2027-10-09-masa-hook-verdict-audit

| | |
|---|---|
| opened | 2026-09-26T02:15:26+08:00 |
| agent | unknown |
| host | kanghelyu-ROG-Zephyrus-M16-GU603ZM-GU603ZM |
| engine run directory | `/home/kanghelyu/TRAE/masa-selection-2026-09-20/lwp/hook-verdict-audit` |
| status | closed |
| terminal state | **PARTIAL** |
| closed | 2026-09-26T02:15:27+08:00 |

## The question, verbatim

> FROZEN QUESTION - hook-verdict-audit, quoted verbatim from tooling/freeze/hook-verdict-audit.txt: Moves: **the letter, part 6, by independent recomputation.** This is the single audit the campaign's cap allows here (`CAMPAIGN-15H.md` §11.3: audits are capped at one per three mathematical landings, and each must name the row of the assembly it protects). The three landings are the three hook-side runs — `hook-dfs-selection-coincidence`, `hook-correctable-masa`, `hook-object-existence` — and the row this audit protects is **the letter's part 6**. Expected delta: it converts part 6 from a run's assertion into a re-derived result, which is what the letter needs to survive a referee. Ledger check (§11.5, before freezing): `grep hook-verdict-audit $ARL/runs/registry.jsonl` → **0 hits**. WHY. This campaign's own experience is that the independent route finds what the first route missed: the V line (`vline-audit-r2..r8`, `vline-klocal-ladder-audit`) and the re-implemented citation audit both found defects in material that had already been declared finished. Letter part 6 is the newest and least-audited part of the assembly, and it is the part that carries the PRL claim. DELIVERABLES: (1) **Re-derive the linear, per-operator form of the test from the note's own definitions, without importing any     hook run's script** (the V-line rule): from Definition 1.1 and Remark 1.2, that for a MASA `C` (so `C' = C`)     the condition `C ⊆ {E_k}'` is equivalent to `E_k ∈ C` for every `k`, equivalently     `Phi_{E_k}(C) = Tr(E_k^2)`. State it as a proposition and check the hook runs' wording against it. (2) **Recompute the three-valued verdicts** on the declared certified classes only (axis model, Ising chain,     arbitrary graph, pure two-body, `beta = 0`) and list **every** disagreement with each hook run's report, by     claim id. An empty disagreement list is a product; it must be carried in the artifact, not asserted in prose. (3) **The nesting checked rather than asserted.** `CAMPAIGN-15H.md` §12.7 item 4: a YES to the noiseless question     implies a YES to the correctable one with the identity recovery, so **two YESes are not corroboration**. The     audit must verify the implication as an implication and say what would have to be true for the correctable     verdict to add information beyond the noiseless one (a MASA that is **not** noiseless but **is** correctable     with a **non-identity** recovery). (4) **The UNDEFINED branch audited as a count, not as a mood.** For the declared families, how many have an empty     object and how many a non-unique `C(V)`, with each family's criterion. MANDATORY CONTROLS: (a) **The vacuity control, reproduced by the audit itself** (not quoted from the hook run): with `V` a free     second input the answer is *chosen* — for any target product basis `C0` the choice     `V = sum_i sigma_{n_i^tgt}` makes it the maximiser. This is why the reading `V |-> E` exists, and a control     that cannot fail is not a control: the audit must state what the control would look like if the reading were     dropped. (b) **The collective-dephasing control from `hook-object-existence`'s control (a)**, which declares the     all-`z` product MASA in the commutant with `max Phi = Tr(J_z^2)` — reproduced by the audit's own route, and     the value **taken from that frozen file rather than restated from memory** (a control inherited from an     earlier row must name that row; this campaign has already been bitten once by inheriting an error with a     control). (c) **Criterion, never sampling.** No extremal claim here may rest on a search; a search appears only as a     declared negative control with its completeness argument. BOUNDARY: the audit may run on whatever has landed; it must not wait for a run that is in flight, and it must state which claims it could not reach. It does not edit the hook runs, the note, or `claims.jsonl`. If a hook run later changes its verdict, this audit's artifact records the wording it audited so the mismatch is visible. Frozen question: tooling/freeze/hook-verdict-audit.txt

Copied at `ar init`. Do not retype it here: it is the same string `anchor.json` holds,
and a paraphrase is the drift the anchor exists to detect.

## The anchored criterion

The sharpened question, the operational criterion, and the strength of evidence the run
was required to reach (`kernel` / `symbolic` / `finite`), copied from `anchor.json`.
Written at SCOPE, before any claim existed.

## Terminal state and the anchor

- terminal state: **PARTIAL**
- terminal reason: conjunct 2 not whole (3 of the 5 declared certified classes are characterised rather than counted) and conjunct 4 refuted in the form R.md states it (empty_object 0 for pure two-body is false; the commutant of the member G = diag(1,2,3) contains no product MASA at all while sigma_1 is simple). Conjuncts 1, 5, 6 whole; conjunct 3 whole only as carried, the d_code=1 half of the carried gap being automatic for any channel.
- the criterion discharged by: Q.md criterion items 1,5,6 whole; item 2 whole on the carrier-backed classes and declared-reduced for three; item 3 in a declared weakened form; item 4 in a declared repaired form named in lead/ADJUDICATION.md
- gates and the evidence cited for each: (to be filled in)

## What the run established

the audit gives hook-verdict-audit its own record from the WAVE-43 carriers, independently reproduces the axis box 878/444/136 and the chain 116/172/0, 132/156/0, 140/148/0 by the lead's own exact route, splits the UNDEFINED branch into 136 non-unique and 0 empty-object on the carrier-backed classes with argmax sizes 64/48/24, and refutes the empty-object count for the pure-two-body class by an exact Bell-basis argument
## Deliverables

See `OUTPUTS.md` in this directory. Paths and hashes only; the files themselves stay in
the engine run directory.

## Assumptions made instead of asking

The `decisions.md` ledger is the authority; list here only the ones a reader of the
result needs, with the risk each one carried.
