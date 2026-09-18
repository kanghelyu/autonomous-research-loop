# Assumption ledger

Every point where the loop would otherwise have asked the user is recorded here as a
decision with a default assumption and its risk. The loop continues on that assumption
and never blocks waiting for input.


## D1 -- 2026-09-18T12:42:56 -- SCOPE

- **Question that would have gone to the user**: Is a hand-typed table acceptable as evidence?
- **Default assumption taken**: No. Output must be produced by executed code with recorded provenance.
- **Risk if the assumption is wrong**: Accepting typed-in tables is exactly the fabricated-data failure mode.
