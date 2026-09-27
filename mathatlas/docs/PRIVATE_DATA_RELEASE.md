# Private material release -- 2026-09-07 / P0299

The user has explicitly approved sharing real material with Leo inside the private project. The research
itself is still paused at P0298: no inference, training, review or mathematical-source collection was
resumed. This delivery is offline archiving plus a GitHub upload, nothing else.

The material sits in a [private Release](https://github.com/haozhengding1628/mathatlas-university/releases/tag/checkpoint-p0298-private-data-20260907)
and does not enter the Git source tree. Downloading requires access to that private repository; Leo has
first to accept the collaborator invitation. Only the repository owner and collaborators who have
accepted the invitation can reach it through their GitHub permissions, and that must not be taken as a
guarantee that nobody can copy the material further.

## Packages and their purpose

- `evaluation_records_P0298.zip`: 487 real evaluation-directory files, plus 64 decision/progress/result
  Markdown records, two historical configuration files and a material note. It contains questions, gold,
  model answers and control mappings; it is for private review only and must not be used as a source for
  cards or embeddings. Per-file SHA256 values are in `BUNDLE_MANIFEST.json` inside the package.
- `corpus_ccby_v1_20260907.zip`: 432 cards, 5,252 blocks, 13 sources, CC BY 4.0; for the IACR sources
  the frozen PDF abstracts were additionally verified and bound to the collection manifest. It exports
  existing text records only -- no third-party source PDFs, images or complete archives.
- `stacks_gfdl_legacy_2078_v1.zip`: 2,078 Stacks cards as a separate GFDL package, including the full
  licence text, attribution and modification notes. The upstream revision of the old cards is unknown;
  a pinned version used for attribution verification must not be passed off as the card's source
  version. The two corpus packages total 2,510 cards and 5,252 blocks and do not cover the historical
  full library; original row bytes are preserved and no index is provided.
- `weights_recovery.zip`: records 90 asset identifiers and hashes for BGE-M3, the two Qwen sets and the
  GenCDSR experimental checkpoints, including 7 small original Ollama objects and a read-only verifier.
  It contains none of the multi-GB main weights; in particular the GenCDSR local training result cannot
  be replaced by downloading from upstream.

`release_assets_manifest.json` and `SHA256SUMS.txt` list the attachment sizes and SHA256 values. The four
ZIPs total 3,111,992 bytes; the actually published attachments are authoritative. No keys, Python
environment, old full-pool vector index or whole-machine backup was uploaded.

## Download and recovery boundary

Download in a new empty directory, either through the GitHub web page or with a logged-in GitHub CLI:

```text
gh release download checkpoint-p0298-private-data-20260907 --repo haozhengding1628/mathatlas-university --dir mathatlas-private-staging
```

Verify the attachment SHA256 values from the top-level manifest first, then the in-package file list;
unpack only into a new staging directory and inspect before configuring project paths. Do not overwrite
an existing original experiment directory, do not run the old scripts automatically, and do not
deserialise untrusted `.pt`/`.pth` files.

The old P0298 tasks, answers, configuration and sealed records are for audit. The historical same-source
pool is 467 cards / 7,741 blocks against a full pool of 2,545 cards; the licence-filtered input is
different. New card rows cannot be paired directly with the old vector matrix, and an old sealed
directory must not be edited to pass as a successful recovery. Re-indexing or further experiments
require the user to resume the research first, in a new directory, with the new input hashes recorded.

Anyone who has read the gold or the condition mappings is no longer blind to those items. The old
45-question / 90-retrieval-row set was a development set from the start, so it cannot be used to
announce an independently confirmed gain in research capability. An existing golden set does not need
repeated human review merely because it is shared; a future confirmatory set needs independent question
families and review permissions.

## Not yet migrated

The main model weights, the training checkpoints themselves, the old indexes and the runtime environment
are not yet packaged. The 32 cards / 2,175 blocks of GTM9 and the 3 cards / 314 blocks of BP1 lack clear
evidence for redistributing the underlying content, so they remain local; source licences and model-asset
licences are handled separately. Keys are not written into Git or a Release; when needed they will be
delivered separately and securely. This is not a complete, runnable data image.
