# Principal-claim acceptance packet

Read evidence-rules.md for the scientific obligations. This packet is required for new
or repaired principal claims at a safe checkpoint; do not fabricate retrospective packets
for historical results. It is a raw JSON artifact, not a second scientific narrative.
Keep arguments and adverse findings in the single shared record and cite exact locators.

Run `python scripts/claim_acceptance.py --packet /absolute/packet.json` before promotion.
The command reads files and prints a receipt; it writes no status, accepts no theorem and
starts no research. Missing/stale bindings or unresolved blockers refuse eligibility.
The integrator still verifies the cited shared-record entry and substantive derivation,
the applicability of every profile, and the final integrated diff. A packet declaration
or hash cannot certify that the declared proof is correct or the review is independent.

## Required fields

- `schema`: `arl-claim-acceptance-v1`; `claim_id`, `producer`, `reviewer`: nonempty strings,
  with different actual agent identities. Aliases of one instance are not independence.
- `statement`: strings `original_obligation`, `objects`, `domain`, `hypotheses`,
  `quantifiers`, `quotient`, `conclusion`, `physical_inputs`. Use an explicit absence
  statement where appropriate; do not leave a field blank.
- `profiles`: applicable items from `optimization`, `classification`, `asymptotic`,
  `records`, `quantitative`, `dynamics`, `reduction`, `genericity`, `dichotomy`, `exact`.
  `base` checks always apply. Classification also requires optimization checks.
- `pins`: mapping from artifact ID to absolute `path` and `sha256` of consumed bytes.
  Include the final statement/proof sources and the independent review artifact.
- `final_sources`: nonempty list of pin IDs for the final claim/proof and any dependency
  source whose change would invalidate this review. `review_pin`: ID of the distinct
  review artifact, distinct in resolved path and bytes from every final source. Include
  every declared prerequisite source in final_sources. Immutable entry extracts/raw JSON are suitable; do not hash the whole
  growing shared record solely to bind one entry.
- `review`: `result` = `ACCEPT_SCOPED`; `reviewed_statement_sha256` binds the canonical
  structured statement (SHA-256 of UTF-8 json.dumps with sort_keys=True,
  ensure_ascii=False, separators=(",", ":")); `entry_id`, `entry_sha256` identify the committed
  shared-record review; `reviewed_sources` exactly maps each final-source ID to its hash;
  `findings` lists any defect with `severity`, boolean `resolved`, boolean
  `correctness_or_scope`, and `reason`; `checks` is described below. The checker validates
  the declared entry identity format; the integrator verifies that entry through the
  locked record helper. A reviewer reporting OPEN has not accepted the theorem.
- `dependencies`: list of `claim_id`, `status` = `ACCEPTED_SCOPED`, `scope`, `pin`.
  An empty list explicitly claims no theorem prerequisite. Conditional inputs permit
  preparation, not unconditional promotion; include assumptions in the statement.
  A claim cannot be its own accepted prerequisite; the integrator also checks transitive
  cycles in the actual dependency graph.
- `impact`: boolean `reconciled` = true, list `consumers`, and nonempty string `residual`.
  Name actual affected consumers; an empty list asserts there are none. Explain the
  first unmet stronger original implication, or the exact closure if none remains.

Every required `review.checks` item contains `result` = `PASS` or `NOT_APPLICABLE`, a
nonempty `argument_locator`, and a nonempty `evidence` list of pin IDs. NOT_APPLICABLE
also needs a nonempty `reason` accepted by the reviewer. A locator points to an actual
derivation/control in the shared entry or bound artifact, never merely a PASS label.
The script prints required check names on a missing-check error; its `PROFILES` mapping
is the schema authority. `base` requires statement fidelity, decisive implication,
boundary control, dependency scope, original-target residual and contradiction scan.
The reviewer chooses applicable profiles from the actual conclusion; the integrator
checks omissions. The checker cannot infer the mathematical type of arbitrary prose.

Record the packet hash and eligibility receipt with the integration entry. On substantive
repair update final source pins, obtain review at those hashes and rerun. Do not edit the
packet to erase a failed control: preserve the previous packet and its adverse result.
The major-round manuscript gate then checks journal-standard prose, proof accessibility,
current build and rendered pages separately. Existing invalidated consumers remain blocked
until their actual affected steps have been reviewed and rewritten.
