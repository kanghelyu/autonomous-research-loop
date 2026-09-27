#!/usr/bin/env /usr/bin/python3
"""Build Q3.md from Q2.md by applying the third freeze's repairs, each one asserted.

Every replacement asserts that its old text was found exactly once, so a silent non-application is
impossible.  The reasons are recorded in Q3.md's own delta section.
"""
import pathlib
import sys

U = pathlib.Path("/home/kanghelyu/TRAE/arl-linux-bundle/ARL/runs/2026-09-27-dream-rsi-replay")
src = (U / "Q2.md").read_text()
orig = src

REPAIRS = [
    # ---- header: name the version and the delta
    ("# Q.md — the criterion, frozen before any claim\n\n**THIS IS `Q2.md`, THE SECOND FREEZE OF UNIT "
     "`dream-rsi-replay`.** `Q.md` (sha16 `107e4a083f699b0a`)\nis **retained unedited** and is the text "
     "the first dispatch was made against.\n",
     "# Q.md — the criterion, frozen before any claim\n\n**THIS IS `Q3.md`, THE THIRD FREEZE OF UNIT "
     "`dream-rsi-replay`.** `Q.md` (sha16 `107e4a083f699b0a`) and `Q2.md` (sha16\n`365e39824698505a`) are "
     "**retained unedited**; each is the text a dispatch was made against.\n\n"
     "## 0.0 The delta from `Q2.md`, and why each change is a repair\n\n"
     "Six repairs, all found by the independent attacker and **each verified by the lead's own second "
     "instrument** (`lead/lead-recompute-2.out.txt`) before this freeze:\n\n"
     "1. **K4's algebra was wrong.** The coefficient of `N` in `V = best − β₁N + β₂·N/max(1,k̄)` is\n"
     "   `β₂/max(1,k̄) − β₁`, not the `β₂ − β₁/k̄` that `Q2.md` stated; the two agree only at `k̄ = 1`.\n"
     "   Proved by hand: `−β₁ + β₂/2 = 40` and `β₂ − β₁/2 = 95` at `(β₁,β₂) = (10,100), k̄ = 2`.\n"
     "2. **K3's `unscored` repair was incomplete and its member set was a lossy digest.** `Q2.md` named\n"
     "   three runs; the true member set of runs carrying a `declared == 0` claim is **five**. And in\n"
     "   **three** of them *every* claim is unscored, so `best = max ∅` is undefined — `Q2.md` traded a\n"
     "   defined-but-wrong value for an undefined one.\n"
     "3. **K11 named two gate reds; there are three**, and the third is caused by this unit's own\n"
     "   `ledger.py open`.\n"
     "4. **K2's teeth were tautological** as written: `record_tree` serialises what `reconstruct` returns.\n"
     "5. **K7's node keys collide**: two runs repeat claim ids, so a `c:{id}` key drops rows.\n"
     "6. **K10's ratification clause is vacuous**: nothing writes the contract, so \"may never write the\n"
     "   contract\" is free.\n\n"
     "Nothing was weakened; the two prohibitions (the fraction, `SKIP`) are unchanged.\n"),

    # ---- K4: the coefficient
    ("- **K4 · the objective and its volume term.** `V = best − β₁·N + β₂·N/max(1, k̄)` implemented as stated.\n"
     "  The coefficient of the volume term is `β₂ − β₁/k̄`, and the implementation must **print that\n"
     "  coefficient** for the swept grid, together with the crossover at which the objective starts preferring\n"
     "  more attempts at equal `best`.",
     "- **K4 · the objective and its volume term.** `V = best − β₁·N + β₂·N/max(1, k̄)` implemented as stated.\n"
     "  **The coefficient of `N` is `β₂/max(1, k̄) − β₁`** — that is the quantity to print for the swept\n"
     "  grid, and the only form that is dimensionally correct. (`Q2.md` printed `β₂ − β₁/k̄`, which is wrong\n"
     "  wherever `k̄ ≠ 1`; the two differ for every `k̄ > 1`.) For a pair of policies with equal `best`,\n"
     "  `V_A − V_B = β₁(N_B − N_A) + β₂(N_A/k̄_A − N_B/k̄_B)`, so the crossover is at\n"
     "  `β₂/β₁ = (N_A − N_B) / (N_A/k̄_A − N_B/k̄_B)` and must be printed as an exact rational.\n"
     "  **A count of \"how many grid points the wrong reading flips\" is a property of the proxy used to\n"
     "  operationalise the coefficient, not of the defect** — so no such count may be quoted as the defect's\n"
     "  size; the defect is the algebra, and it is proved by hand."),

    # ---- K3: the unscored handling
    ("  **A claim with `declared == 0` is `unscored`, and this must be carried on the node as its own field.**\n"
     "  An `unscored` node (a) is **excluded from the tree's `best`**, (b) may **not** be counted as a quality\n"
     "  the policy achieved, and (c) if a policy's selection lands on one, the replay report must say so in\n"
     "  words, naming the node. Counting `declared == 0` as a score of zero is a defect with a named false\n"
     "  verdict: *\"the policy avoids low-scoring work\"*, when the work it selected was never scored — measured\n"
     "  present in the corpus in three runs, named in §0.1.",
     "  **A claim with `declared == 0` is `unscored`, and this must be carried on the node as its own field.**\n"
     "  An `unscored` node (a) is **excluded from the tree's `best`**, (b) may **not** be counted as a quality\n"
     "  the policy achieved, and (c) if a policy's selection lands on one, the replay report must say so in\n"
     "  words, naming the node. Counting `declared == 0` as a score of zero is a defect with a named false\n"
     "  verdict: *\"the policy avoids low-scoring work\"*, when the work it selected was never scored — measured\n"
     "  present in the corpus in **five** runs, named in §0.1.\n"
     "  **And the pool must stay defined.** Measured: in **three** of those five runs *every* claim is\n"
     "  unscored, so `best = max ∅` is undefined. A run with no scored claim is therefore **excluded from the\n"
     "  pool**, its name printed as a member set and the exclusion counted, and the tool must print, once,\n"
     "  that a policy is evaluated over the runs that have a scored claim. An undefined `best` silently\n"
     "  entering a comparison is a defect with the false verdict *\"the policy was evaluated on the whole\n"
     "  corpus\"*."),

    # ---- K2: the tautology
    ("- **K2 · the same tree, recorded live.** `record_tree()` writes `tree.jsonl` for a run, demonstrated on a\n"
     "  fresh `ar init` plus one `ar exec`, with the file's sha256 printed, and `WORKFLOW.md`'s run-layout block\n"
     "  given the one row that declares it. The recorded and the reconstructed tree of the **same** run must\n"
     "  agree on their node-id **member set**, or the difference must be printed.",
     "- **K2 · the same tree, recorded live.** `record_tree()` writes `tree.jsonl` for a run, demonstrated on a\n"
     "  fresh `ar init` plus one `ar exec`, with the file's sha256 printed, and `WORKFLOW.md`'s run-layout block\n"
     "  given the one row that declares it. The recorded and the reconstructed tree of the **same** run must\n"
     "  agree on their node-id **member set**, or the difference must be printed. **The agreement may not be\n"
     "  produced by serialising the reconstructor's own output** — if `record_tree` writes what `reconstruct`\n"
     "  returns, the two agree by construction and the check cannot fail. Either the recording path is exercised\n"
     "  with a tree built from the engine's own events (a node appended by the event that caused it), or the\n"
     "  report must say in one sentence that the agreement is **tautological** and therefore carries nothing.\n"
     "  A check that cannot fail, presented as evidence, is the defect this rule names."),

    # ---- K7: node keys
    ("- **K7 · selection, with the incumbent protected.** `compare` evaluates the candidate set **including the\n"
     "  incumbent**, adopts on *no worse* mean replay score, and refuses a strictly worse challenger.\n"
     "  Demonstrated on the **real pool** with both mean scores printed.",
     "- **K7 · selection, with the incumbent protected, and node keys that cannot collide.** `compare`\n"
     "  evaluates the candidate set **including the incumbent**, adopts on *no worse* mean replay score, and\n"
     "  refuses a strictly worse challenger. Demonstrated on the **real pool** with both mean scores printed.\n"
     "  **Node ids must be collision-free within a run**: measured, two runs repeat claim ids\n"
     "  (`ar-run-masa-independent-lean-audit` and `ar-run-masa-pair-locus-finer-axis-grid`, each 6 claim rows\n"
     "  over 4 distinct ids), so a key of the form `c:{id}` drops rows while the *count* still agrees. A node\n"
     "  key must include the row ordinal, and the reconstruction must **print the number of collisions\n"
     "  resolved**, per run."),

    # ---- K10: ratification
    ("- **K10 · the policy-improvement path is landed but gated.** A proposal may be produced from the replay\n"
     "  traces, but **adoption requires (a) no-worse on the recorded pool and (b) a ratification record**; a\n"
     "  proposal may never write the contract directly. Tooth: an attempted adoption without ratification is\n"
     "  **refused** with a non-zero status, and the refusal is printed. *Why gated*: the paper's own loop lets a\n"
     "  machine rewrite the code that decides how it explores; here the engine's rules are a contract with a\n"
     "  human, so the machine proposes and the ratification is recorded.",
     "- **K10 · the policy-improvement path is landed but gated, and the gate must not be vacuous.** A proposal\n"
     "  may be produced from the replay traces; **adoption requires (a) no-worse on the recorded pool and\n"
     "  (b) a ratification record naming its actor**. *Why gated*: the paper's own loop lets a machine rewrite\n"
     "  the code that decides how it explores; here the engine's rules are a contract with a human, so the\n"
     "  machine proposes and the ratification is recorded. **Two teeth, because the first version of this\n"
     "  clause could not fail**: (i) adoption without any ratification is refused with a non-zero status and\n"
     "  the refusal printed; (ii) **the ratification must be attributable** — an actor the report itself\n"
     "  identifies as a machine may not ratify, and the clause's claim must be stated truthfully: either\n"
     "  adoption is refused for a machine actor, or the deliverable says in words that what is enforced is\n"
     "  only that *a record exists*, and that the contract is changed by a separate human-ratified edit.\n"
     "  A clause that is satisfied because nothing writes the contract asserts nothing."),

    # ---- K9: teeth list
    ("  true one.** At minimum: the thin-declaration tooth (K3), the **unscored-node** tooth (K3'), the\n"
     "  prefix-only tooth (K5), the volume-crossover tooth (K4), the refused-challenger tooth (K7), the\n"
     "  boundary-branch tooth (K8), and the acceptance-gate tooth (K10). The unscored-node tooth (K3'): a tree\n"
     "  holding one `declared == 0` claim and one `declared == 5, passed == 0` claim must **not** report the same\n"
     "  `best` for the two, and the report must name the unscored node in words.",
     "  At minimum: the thin-declaration tooth (K3), the **unscored-node** tooth (K3'), the\n"
     "  prefix-only tooth (K5), the volume-crossover tooth (K4), the refused-challenger tooth (K7), the\n"
     "  boundary-branch tooth (K8), the acceptance-gate tooth (K10, both halves), and the\n"
     "  **all-unscored-run** tooth (K3''). The unscored-node tooth (K3'): a tree holding one `declared == 0`\n"
     "  claim and one `declared == 5, passed == 0` claim must **not** report the same `best` for the two, and\n"
     "  the report must name the unscored node in words. The all-unscored-run tooth (K3''): a run whose every\n"
     "  claim is unscored must be **excluded and named**, not evaluated with an empty `best`."),

    # ---- K11: the gate, corrected
    ("As measured by the lead at the freeze: `check_docs.py`\n"
     "  fails three budgets (SKILL.md 176 > 130 lines; description 2226 > 1700 chars; WORKFLOW.md 831 > 820) and\n"
     "  `check_guards.py` fails one stale case (`'workflow/ledgers.md' not found in SKILL.md`).",
     "  **The lead re-measured the gate itself, and `Q2.md` understated it.** At the third freeze the reds are\n"
     "  **three gates, not two**:\n"
     "    * `check_docs.py` rc=1, now **four** problems — the three budgets (SKILL.md 176 > 130 lines;\n"
     "      description 2226 > 1700 chars; WORKFLOW.md 831 > 820) **plus** `subcommand \\`ar replay\\` exists but\n"
     "      is not documented`, which this unit's own wiring created;\n"
     "    * `check_guards.py` rc=1 — and it is not \"one stale case\": it **aborts** at the stale case after\n"
     "      demonstrating **one** guard (`the pointer aimed at a workspace that does not exist  REFUSED\n"
     "      exit=1`), so \"the guard suite is otherwise green\" is not a state the run ever measured. The\n"
     "      attacker's count of the guards it demonstrates before aborting is **recorded as the attacker's**;\n"
     "      the lead's own grep could not reproduce a total, so no total is asserted here;\n"
     "    * `ledger.py check` rc=1 — `runs/README.md is stale`, caused by **this unit's own** `ledger.py open`\n"
     "      appending to `runs/registry.jsonl` without regenerating the index. This one is the unit's to close\n"
     "      and it was absent from `Q2.md`'s list entirely.\n"
     "  Consequently the clause is: **every gate item green**, with the declared `--fixture solved` `SKIP`\n"
     "  spoken and not counted, and with the closing evidence being the lead's own re-run of the five commands\n"
     "  plus the four test files plus the two fixtures plus `py_compile`."),
]

for i, (old, new) in enumerate(REPAIRS, 1):
    n = src.count(old)
    if n != 1:
        print(f"REPAIR {i} matched {n} times, expected 1 -- ABORTING, Q3.md not written")
        sys.exit(2)
    src = src.replace(old, new)

if src == orig:
    print("nothing changed -- ABORTING")
    sys.exit(2)

(U / "Q3.md").write_text(src)
print(f"Q3.md written: {len(src)} bytes, {src.count(chr(10)) + 1} lines, {len(REPAIRS)} repairs applied")
for probe in ("β₂/max(1, k̄) − β₁", "five", "aborts", "ledger.py check", "tautological",
              "collisions", "attributable", "K3''"):
    print(f"   probe present: {probe!r} -> {probe in src}")
