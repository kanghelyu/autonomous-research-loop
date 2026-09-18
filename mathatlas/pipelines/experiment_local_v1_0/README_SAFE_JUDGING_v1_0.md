# Public-packet blind judging v1.0

Purpose: stop the historical gold-bearing API path and support reference-free,
metadata-blinded judgments of explicitly authorized public question/answer text.
This is a new protocol, not a replacement for old D2 scores or a mathematical
truth oracle. Local gold/CAS validation and judge calibration remain separate.

## Boundaries

`blind_packet_v1_0.build_blind_packet` receives in-memory tasks/answers plus an
explicit per-run authorization mapping. Each allowed row binds exact UTF-8
SHA256 of both question and answer. Missing approval defaults to exclusion;
having sent an item previously is not authorization. The caller must review
text provenance: hashing does not establish that text is public or non-sensitive.

The builder creates two new, disjoint directories:

- Public: only manifest.json and packets.jsonl, each row exactly blind_id,
  question, answer. IDs and order are randomized.
- Local-private: manifest.json and mapping.jsonl with original task/run/model/arm
  identity, all non-outbound rows, exact hashes and dispositions. Do not upload it.

`safe_judge_v1_0.py` reads only the public directory. It reconstructs the actual
request from question/answer plus a fixed reference-free rubric; blind_id is not
sent. It never accepts task/gold/private-map paths. API endpoint/model must be
explicit; HTTPS and no redirects are enforced. Local mode accepts only loopback
HTTP /api/chat and bypasses environment proxies. No host-wide isolation is claimed.

Dry-run is the default and performs zero network calls. Real inference requires
both `--send` and a positive `--max-new-rows`. API credentials are read lazily
from MATHATLAS_API_KEY, only when an actual API request is needed. No key file is
opened. Private material is not supported by this public-packet version.

## Scoring and persistence

The fixed rubric asks for correctness 0–4, completeness 0–2, or abstention with
null scores. It supplies no task-specific gold/reference key. Three completed
model responses with invalid score JSON produce JUDGE_OUTPUT_FAILED, not a zero
score. Transport/protocol/service failures remain PENDING and stop the invocation.
Abstention remains ABSTAIN. Hidden thinking/reasoning fields are not read or saved.

Every outgoing body has a recorded SHA256. Configuration, packet, rubric and code
hashes bind checkpoints. Results are written atomically per row under one writer
lock. A complete batch gets a local seal over all records; sealed results are
validated before any possible new request. Resume with `--max-new-rows 0` makes
zero new generations and needs no API key. Seals are consistency checks, not
cryptographic authority or OS ACLs.

Two reviewers must use separate output directories. Do not expose private mapping
until both reviewers' complete results are sealed and checked. The local join
module handles disagreement/abstention/unscored rows without converting them to
mathematical false. Answer text may reveal style, citations or identity; metadata
removal alone cannot prove complete blinding.

`join_blind_judgments_v1_0.py` accepts `--packet-dir`, `--private-dir`, exactly two
`--judge-dirs A B`, and a create-new `--output-dir`. It checks both complete judge
packages before opening mapping contents. The private output preserves all input
rows, including non-outbound rows. `consensus_supported` is true/false only when
two scored judgments agree on correctness >=3; otherwise null. It is not named
`verified`, and the summary does not silently treat unscored rows as wrong.

## Checks

From workspace root, using the existing .venv_exp interpreter with -I -B:

```powershell
& 'work/nuu_mathatlas/.venv_exp/Scripts/python.exe' -I -B 'work/nuu_mathatlas/pipelines/experiment_local_v1_0/test_blind_packet_v1_0.py'
& 'work/nuu_mathatlas/.venv_exp/Scripts/python.exe' -I -B 'work/nuu_mathatlas/pipelines/experiment_local_v1_0/test_safe_judge_v1_0.py'
& 'work/nuu_mathatlas/.venv_exp/Scripts/python.exe' -I -B 'work/nuu_mathatlas/pipelines/experiment_local_v1_0/test_join_blind_judgments_v1_0.py'
```

Tests use fabricated problems and a real loopback HTTP receiver, not a model or
external service. They check serialized request contents, private-file exclusion,
strict score types, pending vs output failure, redirects, seals and zero-call
resume. A Windows symlink test may skip without OS permission; the reparse-point
branch has a separate mock regression. This is not production penetration testing.

The old score_d2_api_v2_0.py implementation body remains for audit, but its command
entry now exits with RETIRED_UNSAFE_SCORER before reading tasks or credentials.
