# Evidence, not assertion -- the rules and the measurements behind them

Moved verbatim out of `SKILL.md` on 2026-09-27, when the pointer was over its
130-line budget in `scripts/check_docs.py`. Nothing was deleted: `SKILL.md` keeps the
four-rule summary and points here, and this file holds exactly the lines that left it.
**Nothing in this file is optional; it is the contract, not the rationale.**

## 6. Evidence, not assertion

- Every count printed in prose comes from a command run **at the moment of writing**. Never recall one.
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
- Write the substance test `S1`–`S4` (non-triviality, depth, completeness, consequence) at the same
  sitting as the criterion, before any claim exists. An apparatus that asks only *"is it true?"* will
  verify a trivial question to the end.
