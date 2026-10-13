# MathAtlas bridge

`mathatlas/` holds a source snapshot of a separate, independently governed
project, exposed to the loop through `ar mathatlas <surface>`. This note records
what was vendored, what the bridge may and may not do, and the one platform
defect that has to be worked around to run the vendor's own tests.

## Provenance of the snapshot

| | |
|---|---|
| Source | `kanghelyu/mathatlas-university` (private fork of `haozhengding1628/mathatlas-university`) |
| Branch / commit | `main` @ `9c7116c348277f1609de758dd72e5e48decee904` |
| Vendored | 2026-09-18 |
| Files | 48, exactly the set listed in the vendor's `share_manifest.json` |
| Bytes | 350391 |
| Content root | `4b291de5dbad8df13bbe1418d5378539e361758d87fa960039306423d00a022f` |
| Verified by | `ar mathatlas boundary` (the vendor's own checker) and `ar mathatlas selftest` (the vendor's own 118 synthetic tests) |

The snapshot is **byte-identical to the fork**: no file inside `mathatlas/` has
been edited, added or removed. `scripts/check_docs.py` asserts that both
directions of that claim hold -- every file the manifest lists is present, and
the tree contains nothing the manifest never reviewed. Do not add a provenance
file, a licence file or a README inside `mathatlas/`; it belongs here instead.

## The governance rule

The vendor's boundary is an **explicit per-file allowlist** (`share_manifest.json`
plus a default-deny `.gitignore`), and it is the most valuable thing in that
repository. Two consequences:

1. **Never widen the vendor manifest.** If the loop needs a file the manifest
   does not list, the answer is a conversation with the vendor, not a new line
   in JSON.
2. **Never present ARL's own policy as the vendor's.** `ar mathatlas boundary
   --scope run` audits an ARL run tree under `arl_run_boundary_v1`, which reuses
   the vendor's credential patterns, denied-path vocabulary, symlink rule, size
   cap and content-root digest construction, but has its own extension list
   because a run tree carries `.jsonl`, `.lean` and `.log` while the vendor's
   tree carries only source. The output names the policy for exactly this
   reason.

An empty `denied` list is not a safety guarantee. It is the absence of the
specific patterns that were checked, and the vendor says the same of its own
checker.

## Surfaces

All four are read-only, offline, and outside the phase machine. None is a
verification channel and none contributes to a claim verdict.

| Surface | Phase it serves | What it does |
|---|---|---|
| `ar mathatlas profile` | SCOPE | Validates the declarative institution profiles (`nuu`, `sustech`, `synthetic_university`) through the vendor's own validator |
| `ar mathatlas retrieve` | LITERATURE | Deterministic BM25 retrieval over a pluggable JSONL corpus, using the vendor's own tokenizer, BM25 and ranker |
| `ar mathatlas boundary` | after PAPER | Share-boundary audit, `--scope mathatlas` (default) or `--scope run --run DIR` |
| `ar mathatlas selftest` | any time | The vendor's manifest check plus its 118 synthetic tests, run against the vendored copy |

### Exit codes

These differ from the rest of `ar` on purpose, because two of the outcomes are
neither success nor failure:

| Code | Meaning |
|---|---|
| 0 | ran and passed |
| 1 | ran and failed |
| 2 | **REFUSED** -- a precondition for a trustworthy verdict is unmet; no verdict is reported |
| 4 | **SKIP** -- the question is empty or undecidable here; an empty result is evidence of nothing |

Two behaviours that look like shortcomings and are not:

* `ar mathatlas profile` exits **2** on this machine. The vendor guards its
  validation procedure with an exact-runtime requirement (`CPython 3.12.13`,
  `-I -B`, safe path) so that a "valid" verdict is reproducible. The profiles all
  parse and validate, and the output reports that fact along with
  `authoritative: false` and the vendor's own reason. Certifying them anyway
  would be a false pass.
* `ar mathatlas retrieve` exits **4** for a query the tokenizer cannot reduce to
  a term. The vendored tokenizer is ASCII `[a-z0-9]+`, so a Chinese or otherwise
  non-Latin query produces no terms and an empty ranking would be an artefact of
  the tokenizer rather than a statement about the corpus. A Chinese corpus also
  warns that no document yields any token. If retrieval over non-Latin material
  is wanted, the tokenizer is the place to change it -- in the vendor, under the
  vendor's review.

## The macOS temp-directory defect (vendor defect, not worked around silently)

`pipelines/experiment_local_v1_0/blind_packet_v1_0.py:_checked_root()` refuses any
output root that has a symlinked ancestor. That guard is correct and deliberate:
it stops an outbound blind packet being written through a path that could
redirect it outside the run.

On macOS it also refuses the platform's own temp directory. Both `/tmp` and
`/var` are symlinks to `/private/...`, and `tempfile.gettempdir()` returns a path
under `/var/folders/...`, so the guard fires and six of the vendor's tests error
out with:

```
ValueError: output root or ancestor is a symlink/reparse point
```

`ar mathatlas selftest` therefore resolves `TMPDIR` to a real path before
invoking the vendor suite, and reports when it had to. This is a workaround at
the call site, not a patch: the vendored file is unmodified. The upstream fix
would be to `os.path.realpath()` the candidate before testing it, so a path that
merely *traverses* a symlink to reach a real location is accepted while a genuine
redirect is still refused.

## What the bridge deliberately does not do

* It does not expose retrieval **metrics** as a verification channel. MathAtlas
  is explicit that its retrieval numbers do not stand in for mathematical
  correctness; wiring nDCG into the battery would launder a reading-list score
  into an evidence claim.
* It does not touch generation (`run_generation_v1_1.py`), model transport, the
  blind-judging packet, `safe_judge_v1_0.py` or `join_blind_judgments_v1_0.py`.
  Those can call models and require two independent human reviewers, which would
  cost the loop two of its hard guarantees -- it would have to ask, and it would
  have to hang. They are present in the snapshot and
  can be run by hand under the vendor's own instructions.
* It does not write into a run directory, and it does not add heartbeats. A
  bridge call is not part of a run's evidence chain.
* It does not install the vendor's runtime dependencies. `onnxruntime` and
  `tokenizers` are needed only for real embeddings and model transport, not for
  the synthetic suite or anything the bridge exposes.

## Licensing: do not publish this snapshot

Neither `kanghelyu/autonomous-research-loop` nor
`kanghelyu/mathatlas-university` carries a licence, and the vendored code belongs
to the MathAtlas author. The copy here is a private-to-private snapshot between
two private repositories. **If this repository is ever made public, `mathatlas/`
must be removed or covered by a licence from its author first.** The vendor's own
`docs/SHARING_BOUNDARY.md` also declines to create redistribution rights for
third-party material, so the snapshot creates none for the project it came from.

## Reproducing the check

```sh
./scripts/ar mathatlas boundary        # this tree against the vendor manifest
./scripts/ar mathatlas selftest        # the vendor's 118 synthetic tests
python scripts/check_docs.py           # the snapshot matches the manifest exactly
```

## Surfaces and exit codes

Moved here from `SKILL.md`, where it was costing every run context for a feature no run
needs.

| Surface | Phase it serves | Purpose |
|---|---|---|
| `ar mathatlas profile` | SCOPE | Validate the declarative institution profiles |
| `ar mathatlas retrieve` | LITERATURE | Deterministic BM25 retrieval over a pluggable JSONL corpus |
| `ar mathatlas boundary` | after PAPER | Share-boundary audit, of the snapshot or of a run tree with `--scope run` |
| `ar mathatlas selftest` | any time | The snapshot's manifest check plus its own synthetic suite |

Exit codes: 0 pass, 1 fail, 2 `REFUSED`, 4 `SKIP`. `REFUSED` means a precondition for a
trustworthy verdict is unmet; `SKIP` means the question is empty or undecidable here. Neither
is a pass. The following are historical host observations, requiring a current probe: `ar mathatlas profile` exits 2 because the
snapshot's validator pins its own runtime before a profile verdict may be relied on, and
`ar mathatlas retrieve` exits 4 for a query the ASCII tokenizer reduces to no terms -- which
is what any Chinese query does. Read the stated reason rather than the code.
