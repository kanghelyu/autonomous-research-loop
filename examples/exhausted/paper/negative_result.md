# Negative result report: fixture exhausted

- terminal state: **EXHAUSTED**
- reason: every candidate assertion was refuted; negative result report produced
- iterations: 1
- generated: 2026-09-18T12:35:35

## Paths ruled out

### C1 -- failed
```
\sum_{k=0}^{n}\binom{n}{k}^{2}=\binom{2n}{n}+1
```
- `determinism`: **PASS** -- two reruns produced byte-identical output
- `hardcode_scan`: **PASS** -- no high-precision literal in the output could be hardcoded
- `probe_sensitivity`: **PASS** -- perturbing a parameter changed the output, so the numbers are computed
- `lean_kernel`: **SKIP** -- no lean channel declared
- `lean_statement_fidelity`: **SKIP** -- lean channel not declared
- `lean_obligations`: **SKIP** -- lean channel not declared
- `symbolic_identity`: **FAIL** -- symbolic difference does not vanish after the full ladder: -1
- `independent_recompute`: **FAIL** -- 8 row(s) independently recomputed, max relative error 0.000e+00; the claim does not survive recomputation
- `limits_special_cases`: **SKIP** -- limits not declared
- `counterexample_search`: **FAIL** -- counterexample search found a counterexample

### C2 -- failed
```
\sum_{k=0}^{n}\binom{n}{k}^{2}=\binom{2n}{n}-1
```
- `determinism`: **PASS** -- two reruns produced byte-identical output
- `hardcode_scan`: **PASS** -- no high-precision literal in the output could be hardcoded
- `probe_sensitivity`: **PASS** -- perturbing a parameter changed the output, so the numbers are computed
- `lean_kernel`: **SKIP** -- no lean channel declared
- `lean_statement_fidelity`: **SKIP** -- lean channel not declared
- `lean_obligations`: **SKIP** -- lean channel not declared
- `symbolic_identity`: **FAIL** -- symbolic difference does not vanish after the full ladder: 1
- `independent_recompute`: **FAIL** -- 8 row(s) independently recomputed, max relative error 1.000e+00; the claim does not survive recomputation
- `limits_special_cases`: **SKIP** -- limits not declared
- `counterexample_search`: **SKIP** -- no counterexample search scheduled

## Failure archive

- [VERIFY/GATE] G4 -- verified=0 failed=1 open=0
- [VERIFY/REFUTED] sum_k C(n,k)^2 = C(2n,n) + 1 -- refuted at n = 0: left side 1, right side 2
- [VERIFY/TRANSITION] VERIFY -> HYPOTHESIS -- attempt 1 refuted; try a weaker variant
- [VERIFY/GATE] G4 -- verified=0 failed=2 open=0
- [VERIFY/REFUTED] sum_k C(n,k)^2 = C(2n,n) - 1 -- refuted at n = 0: left side 1, right side 0

## Assumption ledger

# Assumption ledger

Every point where the loop would otherwise have asked the user is recorded here as a
decision with a default assumption and its risk. The loop continues on that assumption
and never blocks waiting for input.


## D1 -- 2026-09-18T12:35:25 -- SCOPE

- **Question that would have gone to the user**: What to do if the conjecture turns out to be false?
- **Default assumption taken**: Report the refutation with the data that produced it and stop. Do not weaken the statement into something true and present that as the result.
- **Risk if the assumption is wrong**: Weakening would manufacture a success that the mathematics does not support.
