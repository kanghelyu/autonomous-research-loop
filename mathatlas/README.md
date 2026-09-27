# MathAtlas University

A local core for mathematical research assistance, reusable across institutions: the first experimental
setting is New Uzbekistan University (NUU), with a separate configuration boundary reserved for the
Southern University of Science and Technology (SUSTech).

Mathematical routing depends only on the current question and the mathematical-domain taxonomy, never on
a user's name, title or personal profile. Identity is used only for access control, isolation and quota.

## Private collaboration: source code and material in separate layers

The Git source tree still contains only the source code, synthetic tests and configuration listed in
`share_manifest.json`. On 2026-09-07 the user granted an additional approval to share real material
privately; the question banks, answers, records and licensed-and-verified corpora are delivered instead
as layered Release attachments of the same private repository, and do not enter the source history. A
model version/hash manifest is not a weights backup, and no keys were uploaded. The scope and the
recovery limits are in [private material](docs/PRIVATE_DATA_RELEASE.md) and
[sharing boundary](docs/SHARING_BOUNDARY.md).

General modules and the institutional adaptation entry points are in
[institution configuration](docs/INSTITUTION_CONFIGURATION.md); current progress is in the
[checkpoint](docs/CHECKPOINT_2026_09_07.md). Neither the NUU nor the SUSTech declarative profile
constitutes a production authorisation; SUSTech's real mathematical domains and cards have not yet been
collected.

## Synthetic tests

Use Python 3.12; in a new virtual environment, install the test dependencies and run:

```text
python -m pip install -r requirements-test.txt
python -I -B tools/check_share_manifest.py
python -I -B tools/run_share_tests.py
```

The tests need no real question bank, model, key or external model service; the HTTP boundary tests use
only a synthetic receiver on this machine. Actual embedding additionally requires
`requirements-runtime.txt` together with approved local models and data assets, which are not provided
with Git.

## Current core

- Retrieval: `retrieval_engine_v1_0.py` -- replaceable corpus/index, same-source selection over full
  text and cards, question routing, and optional reranking.
- Inference: `model_transport_v1_0.py` and `run_generation_v1_1.py` -- local by default, a unified
  generation budget, staged timing and resumable state.
- Review: `generation_to_blind_v1_0.py`, `blind_packet_v1_0.py`, `safe_judge_v1_0.py`,
  `join_blind_judgments_v1_0.py` -- explicit authorisation, and unblinding only after sealing.
- Analysis: `analysis_core_v1_1.py`, the D1 matcher, and same-pool reranking comparisons; retrieval
  metrics do not stand in for mathematical answer quality.

For the concrete interfaces see the [generation notes](pipelines/experiment_local_v1_0/README_GENERATION_v1_1.md)
and the [safe-judging notes](pipelines/experiment_local_v1_0/README_SAFE_JUDGING_v1_0.md). The commands
from the original workspace must not be read as one-shot reproduction commands on a new machine: the
Release delivers only the material listed, the filtered corpus differs from the historical full pool,
and models and indexes still have to be configured separately.

The directories and historical documents below describe the original, complete workspace and are not all
included in the shared source snapshot.

This directory is the project's control plane and intermediate workspace. The existing
`D:\MathAtlas_LieTheory_KB` stays read-only until the source whitelist, version boundary and migration
contract are frozen; this project's evaluation questions, scoring results and research plans are not fed
back into the old card library.

## Directory conventions

- `governance/`: the master plan, decisions, progress and plan-adjustment records.
- `manifests/`: personnel, domain scope, source and version manifests.
- `card_sources/`: the control plane for mathematical sources under a future exact whitelist
  authorisation; benchmark content must not be placed here.
- `benchmark_private/`: the isolated control plane for hidden questions, gold, graders and model
  outputs; it must not feed card extraction.
- `research_planning/`: gaps, the open-problem lineage and research planning; not card-able and not
  embeddable by default.
- `schemas/`: the structures for identity, ACL, cards and evaluation records.
- `deployment/`: the NUU migration and deployment contract.

## Current state

- Current version: `v1.13 / 2026-09-06`; local experiments dominate, with human review and the formal
  NUU deployment deferred.
- 2,545 experimental cards, 7,741 full-text blocks, single-model and multi-model ladder trials, and the
  GenCDSR negative result. Experimental cards are not production Gate B cards.
- The old statistics, scoring and reranking entry points have been reviewed and repaired; the local
  7B/14B rerankers completed 90/90 each, with nDCG 0.8010/0.8556 respectively. The old 45-question set is
  now a development set; the minimum capability-improvement target is still not independently confirmed.
- The new blind packet, the gold-free judging executor and unblinding after dual-review sealing pass
  synthetic integration tests, but still need real review calibration; see
  `pipelines/experiment_local_v1_0/README_SAFE_JUDGING_v1_0.md`. The same-source selection view is
  materialised; the statistics/machine-learning/computing domains are still missing, see
  `outputs/SOURCE_PARITY_AUDIT_v1_0.md`.
- Goal: `governance/CURRENT_GOAL_v1_13.md`; review and errata: `outputs/RESUME_REVIEW_2026_09_06.md`;
  current code entry point: `pipelines/experiment_local_v1_0/README_RESUME_v1_1.md`.
- Mathematical routing depends only on the question and the domain configuration; identity is used only
  for access control. API use follows the explicit scopes such as DR-0132, and credentials stay with the
  executing process only; an additional private-collaborator sharing authorisation is not an
  authorisation to send gold to an external reviewing model. Public open-problem statements are not used
  as an accuracy test with a definite gold.
