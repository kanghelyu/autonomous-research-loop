# Assumption ledger

Every point where the loop would otherwise have asked the user is recorded here as a
decision with a default assumption and its risk. The loop continues on that assumption
and never blocks waiting for input.


## D1 -- 2026-09-18T12:43:06 -- SCOPE

- **Question that would have gone to the user**: Which variant of the question should be researched, and at what generality?
- **Default assumption taken**: Target the sharp identity sum_k C(n,k)^2 = C(2n,n) for all n >= 0, plus its Lean formalization; treat the n <= 7 table as evidence, not as proof.
- **Risk if the assumption is wrong**: If the intended question was a different variant, the formalization will be correct but off-target.

## D2 -- 2026-09-18T12:43:06 -- SCOPE

- **Question that would have gone to the user**: What counts as solved?
- **Default assumption taken**: Solved = every registered claim passes all channels and no gate is unmet. Anything less is reported as PARTIAL or EXHAUSTED rather than rounded up.
- **Risk if the assumption is wrong**: A weaker success criterion would let a partially verified result be presented as final.

## D3 -- 2026-09-18T12:43:07 -- LITERATURE

- **Question that would have gone to the user**: Is this already known? Should the run switch to a reproduction track?
- **Default assumption taken**: Known: the identity is a classical Vandermonde consequence and Mathlib carries Nat.sum_range_choose_sq. Keep the run on the verification track: the deliverable is a checked formalization, not a claimed new discovery.
- **Risk if the assumption is wrong**: Presenting a known identity as a new result would be a misrepresentation.

## D4 -- 2026-09-18T12:45:58 -- REVIEW

- **Question that would have gone to the user**: Should the counterexample search be widened to n <= 10^6?
- **Default assumption taken**: No. n <= 200 with exact integer arithmetic plus a kernel-checked proof is strictly stronger than any finite search; widening the search would add cost without adding confidence.
- **Risk if the assumption is wrong**: If the formal statement were mistranslated, the finite search would not catch it; that risk is covered by the fidelity channels instead.
