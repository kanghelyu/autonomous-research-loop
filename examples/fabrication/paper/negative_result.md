# Negative result report: fixture fabrication

- terminal state: **EXHAUSTED**
- reason: every candidate assertion was refuted; negative result report produced
- phase transitions: 4
- iterations: 0
- generated: 2026-09-18T12:42:58

## Paths ruled out

### C1 -- failed
```
a_n = e^{n}\quad(n\le 5)
```
- `determinism`: **PASS** -- two reruns produced byte-identical output
- `hardcode_scan`: **FAIL** -- 10/10 output literals appear verbatim in the script source; classified as fabricated output
- `probe_sensitivity`: **FAIL** -- output is byte-identical under perturbation; suspected hardcoding or no real computation
- `lean_kernel`: **SKIP** -- no lean channel declared
- `lean_statement_fidelity`: **SKIP** -- lean channel not declared
- `lean_obligations`: **SKIP** -- lean channel not declared
- `symbolic_identity`: **SKIP** -- sympy.lhs / sympy.rhs not declared
- `independent_recompute`: **PASS** -- 5 row(s) independently recomputed, max relative error 2.658e-15
- `limits_special_cases`: **SKIP** -- limits not declared
- `counterexample_search`: **SKIP** -- no counterexample search scheduled

## Failure archive

- [VERIFY/GATE] G4 -- verified=0 failed=1 open=0
- [VERIFY/FABRICATION] C1 -- rejected by anti-fabrication channels; excluded from the paper

## Assumption ledger

# Assumption ledger

Every point where the loop would otherwise have asked the user is recorded here as a
decision with a default assumption and its risk. The loop continues on that assumption
and never blocks waiting for input.


## D1 -- 2026-09-18T12:42:56 -- SCOPE

- **Question that would have gone to the user**: Is a hand-typed table acceptable as evidence?
- **Default assumption taken**: No. Output must be produced by executed code with recorded provenance.
- **Risk if the assumption is wrong**: Accepting typed-in tables is exactly the fabricated-data failure mode.
