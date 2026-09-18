"""autonomous-research-loop engine.

Deterministic enforcement layer for a fully autonomous research loop.

The split of responsibility is deliberate:

  reasoning  (propose, derive, formalize, write)  -> an LLM / host agent
  judgement  (did it work, is it real, may it ship) -> this package

Everything that decides whether a claim survives lives here, and every decision
is backed by an executed artifact or by the Lean kernel.
"""

__version__ = "0.1.0"
