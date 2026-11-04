# A — Attacker's report, <slug> (<id>)

**Owned by:** `<attacker-id>` (separate instance). **Read-only on:** `Q.md`, `R.md`, `STATE`, the
dispatch brief, any frozen anchors, and everything outside the declared scope.
**Environment:** <interpreter and versions, verified by an import, not assumed>. Scripts: `<dir>`.
**What I attacked:** the space, not only the producer's file — <list the targets>.

---

## 0. Scoreboard

| # | target | verdict (HELD / BROKEN / UNDECIDED-BUT-SUSPECT) | headline |
|---|---|---|---|
| 1 | <…> | <…> | <…> |

**Single most damaging defect:** <one paragraph, with the printed number and the false verdict>.

**Defect in the frozen criterion itself:** <yes/no — and if yes, which item>.

## 1..N. Per target

For each: the attack, the printed numbers with their exact invocations, the conclusion, and

**Teeth (with the non-firing sibling).** Tooth `<T>`: <what it asserts> — fires. Non-firing sibling
`<T'>`: <the case where it is structurally unable to bite> — printed, and it passes, which is why
`<T>` alone is not the test.

**Attribution:** <mathematics / threshold / polarity / helper> — and, if it is not a defect, say that
the claim is correct and why the risk was checked anyway.

**False verdict it would have produced:** <…>

## N+1. Four-way attribution table

| defect | mathematics | threshold | polarity | helper |
|---|:---:|:---:|:---:|:---:|
| <…> | | | | |

## N+2. Own instrument errors (reported, not buried)

1. **<what>** (<file>): <symptom>, <fix>, <whether it touched any conclusion>.

## N+3. Adversary read of the producer's file, if it exists

- **<claim>** — <RIGHT / WRONG / UNDER-DETERMINED>, with the printed command that decides it.
  <If WRONG, name the false verdict. If your verdict was wrong, withdraw it.>
