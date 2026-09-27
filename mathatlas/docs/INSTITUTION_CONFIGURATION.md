# Institution configuration and module boundaries

The core code is shared; institutional differences are expressed through domain resources and runtime
configuration. NUU and SUSTech do not each keep a copy of the retrieval / model / evaluation
implementation.

| layer | current modules | what differs per institution |
|---|---|---|
| corpus and index | CorpusEngine, source_parity | separately sourced cards, full text, index and licence records |
| mathematical routing | read_domains, router_prompt | a replaceable mathematical taxonomy; question-driven only |
| retrieval / reranking | retrieval_engine, injected callbacks | retrieval budget and model configuration; no user name or identity as input |
| generation | model_transport, run_generation | local endpoint, model digest, budget and runtime |
| review / analysis | blind_packet, safe_judge, join, analysis_core | separate experimental data, authorisation scope and pre-registered design |
| institution and identity | institution profiles | declarative facts and ACL boundaries, not mathematical scoring features |

The existing institution profiles are declarative contracts, and **the generator does not read a profile
and has no `--institution-profile` argument**. The actual interface today is: `--root`, `--encoder-dir`,
`--config`, `--tasks`, `--taxonomy`, `--selection-view`, `--output-dir`. Each institution uses its own
data and output roots; switching a profile file must not be described as having switched the corpus.

NUU has a local experimental corpus, but it was not shared through GitHub. The new SUSTech profile is an
empty state: no personnel information, no ancestor binding inherited from NUU, no accepted domain,
hardware or runtime facts. No SUSTech sources have been surveyed or collected, and no claim is made that
coverage has been completed.

Once research resumes, the SUSTech adaptation order is: public domain scope -> sources and licences ->
separate card/full-text resources -> replaceable taxonomy -> index -> a separate development evaluation.
Mathematical routing looks only at the question; identity carries only ACL / privacy isolation / quota.
Do not copy the NUU taxonomy, rename it, and claim SUSTech coverage.

`test_institution_portability_v0_1.py` verifies the three profiles, the SUSTech empty state, and that
changing the institution identifier does not affect the projection of an identical mathematical
taxonomy. That test does not prove SUSTech's real domain coverage, full taxonomy semantic validation, or
production admission.

General profile validation uses `validate_bytes/validate_profile`; the old validator's fixed CLI is only
a verification entry point for the two historical files. The production runtime, network permissions,
identity ACLs and deployment acceptance remain outstanding.
