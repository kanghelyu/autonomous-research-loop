# Evidence, not assertion -- the rules and the measurements behind them

Moved verbatim out of `SKILL.md` on 2026-09-27, when the pointer was over its
130-line budget in `scripts/check_docs.py`. Nothing was deleted: `SKILL.md` keeps the
four-rule summary and points here, and this file holds exactly the lines that left it.
These rules govern claims made from evidence, within the task authorized by the user. They
do not authorize research execution or impose retrospective preregistration. SKILL.md controls scope.

## GPU evidence routing

[GPU workload selection](gpu-compute.md) owns numerical precision, certified filtering,
CPU/exact cross-checks and runtime receipts. GPU arithmetic, backend smoke tests, high
utilization and successful commands do not add a verification channel or lower any gate.
Approximate screening remains candidate evidence unless its coverage/error guarantees
satisfy the original claim; exact-domain classification still requires completeness.

## 6. Evidence, not assertion

- Every evidence count in prose must have a dated, scope- and source-bound measurement. Reuse a
  verified measurement when those bindings remain current; rerun when the underlying input changed
  or freshness matters. Disclose historical measurements as historical, never as a fresh run.
- A classification claim prints its **member set**, not only its size. Measured: two independent routes
  agreed on the number `12` while the sets differed by one element each way. A count is a lossy summary of
  a set, and a lossy summary that agrees is not agreement.
- **Lean counters come from Lean, not from a token scan.** Use its own `declaration uses 'sorry'` warning
  and a per-declaration `#print axioms` probe. Measured against a truth of 2: a naive grep said 6, a
  comment-stripping scanner said 3 — and the engine's own scan is a raw regex that fails a clean file for
  *stating* that it contains none of the forbidden tokens. Worse, `native_decide` introduces an axiom
  carrying no token to count, so the token scan misses it in the dangerous direction: a **false PASS**.
- **Grep the rendered artefact, not only the source.** A phrase deleted from the `.tex` survived a line
  break and stayed visible to the reader while the source grep returned zero.
- A criterion must be **satisfiable before it is frozen**: take one object of each kind, ask which verdict
  the criterion demands, and if any answer is "none" it is not yet a criterion. A criterion with a closed
  verdict set that *also* forbids leaving an object without a verdict makes the honest answer illegal —
  and therefore rewards inflating a headline number.
- For new prospective work, specify substance tests `S1`–`S4` (non-triviality, depth, completeness,
  consequence) together with the criterion before evaluating its outcome. In a retrospective audit,
  label newly added tests as retrospective; never invent an earlier freeze or discount an existing
  correct theorem merely because this protocol did not precede it. Truth alone does not establish
  scientific consequence.
