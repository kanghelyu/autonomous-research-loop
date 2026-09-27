# The private sharing boundary

This repository is a private collaboration project; it is not a backup of the whole machine or of all
research data. On 2026-09-07 the user granted an additional authorisation for real question banks,
answers, corpora, weights and keys to be shared privately; the material actually delivered under that
authorisation is set out in [the material note](PRIVATE_DATA_RELEASE.md). The distinction drawn below is
between the source tree and the Release assets -- it is not a claim that all real data remains
unauthorised.
`share_manifest.json` lists the shared scope file by file; `.gitignore` rejects everything else by
default.

**Included:** the current retrieval/routing/reranking/generation/safe-judging/analysis code, pure
synthetic tests, the dependency manifests, the declarative institutional configuration, and the concise
status documents.

**Not in the Git source tree:** API keys or credentials, hidden tasks/gold, private research notes, real
answers and scorings, model weights, embedding indexes, run caches, sources/cards/full text, and the old
task generators that encode real questions or gold in source. Authorised real material uses separate
private Release assets and does not widen the Git default whitelist.
The old API entry points and the old identity-driven mathematical-routing schemes are likewise not
published as current executable entry points.

A small amount of code or documentation refers to local data directories; that does not mean those data
have been uploaded. The ancestor hash of the empty-state NUU profile is historical provenance-location
metadata, and the repository contains no corresponding personnel roster; the SUSTech empty state has no
such inheritance relationship.

The test questions, expected values and `FAKE_TEST_ONLY` markers in the source are synthetic contract
test data -- they are not privately confirmed questions and not usable credentials. The scoring-format
regression now uses independent pure fixtures and imports neither the old scorer nor the old task
generator.

This time the checks (whitelist, extension/size/link, common credential patterns) were run against the
actually staged bytes; that is not an absolute guarantee of no leakage. New files still need a human
check before commit, and widening the wildcard scope directly is forbidden.

This repository does not create redistribution licences for third-party papers, textbooks or model
weights. Sources are packaged according to the licence evidence that exists, preserving author, version,
licence and modification notes; the repository's access settings do not change a recipient's existing
licence rights to CC BY or GFDL content. Sources that cannot be verified stay local. A filtered pool
cannot stand in for the frozen experimental full pool, and an old index cannot be spliced directly onto
new card rows.

Question banks, reference answers and condition mappings, even when Leo is permitted to download them,
are used only for evaluation and project review -- they do not enter card extraction, training-query
construction or source embedding. Anyone who has seen the gold or the mapping is already unblinded with
respect to the corresponding items; sharing does not make historical experiments double-blind again, and
it does not require re-reviewing an existing golden set. Confirmatory review still needs an independent
access arrangement and new question families.

This time `apikeys.txt` is neither read nor uploaded, and no usable credential is written into Git or a
Release. Keys and research material are delivered separately; that is an execution choice, not a claim
that the user gave no authorisation. A model recovery manifest is not a model weights file either, and a
full backup remains an open item.

Leo participates with collaborator write access and is not granted administrator or account-level
permissions. Private-repository access and institutional production ACLs are two different boundaries.
