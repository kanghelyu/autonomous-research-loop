"""Read-only, exact-source-ID selection views; no new cards, indexes or egress.

Only seven explicitly supplied files are opened; paths referenced by manifests
are never followed. Mathematical payload fields are parsed but never selected,
copied, interpreted, or used as source evidence. This is not extraction, a source
version audit, an embedding approval, or a mathematical correctness certificate.
The matched-source view is a mechanism-control option, not a deployment filter.
"""

import argparse
from collections import Counter, defaultdict
import hashlib
import json
import os
from pathlib import Path


INPUT_ROLES = ("cards", "cards_manifest", "cards_freeze", "chunks", "chunks_manifest",
               "scope", "taxonomy")


def _canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False,
                      separators=(",", ":")).encode("utf-8")


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON object key")
        result[key] = value
    return result


def _json(payload):
    return json.loads(payload, object_pairs_hook=_unique_object)


def _text(row, key):
    if type(row) is not dict or type(row.get(key)) is not str or not row[key].strip():
        raise ValueError("missing or malformed metadata field: " + key)
    return row[key]


def _metadata(rows, id_field):
    if type(rows) not in (list, tuple):
        raise ValueError("rows must be a list or tuple")
    selected, seen = [], set()
    for row in rows:
        identifier = _text(row, id_field)
        if identifier in seen:
            raise ValueError("duplicate " + id_field)
        seen.add(identifier)
        selected.append({id_field: identifier, "source_id": _text(row, "source_id"),
                         "cluster": _text(row, "cluster")})
    return selected


def build_source_parity_view(cards, chunks, expected_clusters=()):
    """Return only selection IDs and descriptive metadata; equality is exact."""
    cards = _metadata(cards, "card_id")
    chunks = _metadata(chunks, "chunk_id")
    if (type(expected_clusters) not in (list, tuple)
            or any(type(value) is not str or not value.strip() for value in expected_clusters)
            or len(set(expected_clusters)) != len(expected_clusters)):
        raise ValueError("expected clusters must be unique nonempty strings")
    card_sources = {row["source_id"] for row in cards}
    chunk_sources = {row["source_id"] for row in chunks}
    shared = card_sources & chunk_sources
    selected_cards = [row for row in cards if row["source_id"] in shared]
    selected_chunks = [row for row in chunks if row["source_id"] in shared]
    card_counts = Counter(row["cluster"] for row in cards)
    chunk_counts = Counter(row["cluster"] for row in chunks)
    selected_card_counts = Counter(row["cluster"] for row in selected_cards)
    selected_chunk_counts = Counter(row["cluster"] for row in selected_chunks)
    all_clusters = sorted(set(expected_clusters) | set(card_counts) | set(chunk_counts))
    cards_by_source, chunks_by_source = defaultdict(list), defaultdict(list)
    for row in cards:
        cards_by_source[row["source_id"]].append(row)
    for row in chunks:
        chunks_by_source[row["source_id"]].append(row)
    source_rows = {}
    for source in sorted(card_sources | chunk_sources):
        card_subset = cards_by_source[source]
        chunk_subset = chunks_by_source[source]
        source_rows[source] = {
            "cards": len(card_subset), "chunks": len(chunk_subset), "matched": source in shared,
            "card_clusters": dict(sorted(Counter(row["cluster"] for row in card_subset).items())),
            "chunk_clusters": dict(sorted(Counter(row["cluster"] for row in chunk_subset).items())),
        }
    return {
        "schema": "mathatlas.source_parity_view.v1",
        "artifact_role": "source_metadata_review_and_selection_view",
        "eligible_as_source": False, "eligible_as_card": False, "eligible_for_embedding": False,
        "selection_rule": "exact_case_sensitive_source_id_intersection_no_alias_or_version_normalization",
        "usage": "optional_mechanism_control_not_deployment_corpus_replacement",
        "claims": {"source_version_equivalence_verified": False, "mathematical_correctness_verified": False,
                   "all_staff_or_subtopics_covered": False, "production_readiness_verified": False},
        "counts": {"all_cards": len(cards), "all_chunks": len(chunks),
                   "card_sources": len(card_sources), "chunk_sources": len(chunk_sources),
                   "matched_sources": len(shared), "selected_cards": len(selected_cards),
                   "selected_chunks": len(selected_chunks)},
        "matched_source_ids": sorted(shared),
        "card_only_source_ids": sorted(card_sources - chunk_sources),
        "chunk_only_source_ids": sorted(chunk_sources - card_sources),
        "selected_card_ids": sorted(row["card_id"] for row in selected_cards),
        "selected_chunk_ids": sorted(row["chunk_id"] for row in selected_chunks),
        "by_source": source_rows,
        "by_cluster": {cluster: {"all_cards": card_counts[cluster], "all_chunks": chunk_counts[cluster],
                                  "selected_cards": selected_card_counts[cluster],
                                  "selected_chunks": selected_chunk_counts[cluster]}
                       for cluster in all_clusters},
        "coverage_metadata": {
            "expected_clusters": list(expected_clusters),
            "missing_card_clusters": sorted(set(expected_clusters) - set(card_counts)),
            "missing_chunk_clusters": sorted(set(expected_clusters) - set(chunk_counts)),
            "unmapped_card_clusters": sorted(set(card_counts) - set(expected_clusters)),
            "unmapped_chunk_clusters": sorted(set(chunk_counts) - set(expected_clusters)),
            "shared_source_cluster_disagreements": [source for source in sorted(shared)
                if set(source_rows[source]["card_clusters"]) != set(source_rows[source]["chunk_clusters"])],
            "interpretation": "cluster_labels_only_not_semantic_subtopic_or_person_coverage",
        },
    }


def audit_paths(paths, expected_hashes=None):
    """Open exactly the seven allowlisted paths, validating recorded hashes."""
    if type(paths) is not dict or set(paths) != set(INPUT_ROLES):
        raise ValueError("exactly the seven named input paths are required")
    if expected_hashes is None:
        expected_hashes = {}
    if type(expected_hashes) is not dict or set(expected_hashes) - set(INPUT_ROLES):
        raise ValueError("unknown expected-hash role")
    payloads = {role: Path(paths[role]).read_bytes() for role in INPUT_ROLES}
    hashes = {role: hashlib.sha256(payload).hexdigest() for role, payload in payloads.items()}
    for role, expected in expected_hashes.items():
        if type(expected) is not str or expected != hashes[role]:
            raise ValueError("input hash mismatch: " + role)
    objects = {role: _json(payloads[role]) for role in INPUT_ROLES if role not in {"cards", "chunks"}}
    for data_role, manifest_role, filename in (("cards", "cards_manifest", "cards.jsonl"),
                                                ("chunks", "chunks_manifest", "chunks.jsonl")):
        recorded = objects[manifest_role].get("files", {}).get(filename)
        if recorded != hashes[data_role]:
            raise ValueError("input manifest hash mismatch: " + data_role)
    snapshot_id = _text(objects["cards_manifest"], "snapshot_id")
    if objects["cards_freeze"].get("freeze_id") != snapshot_id:
        raise ValueError("freeze/snapshot identity mismatch")
    if objects["taxonomy"].get("source_projection", {}).get("sha256") != hashes["scope"]:
        raise ValueError("taxonomy scope projection hash mismatch")
    expected_clusters = [_text(row, "pack_id") for row in objects["scope"]["primary_packs"]]
    taxonomy_parents = [_text(row, "parent_id") for row in objects["taxonomy"]["parents"]]
    if (len(set(taxonomy_parents)) != len(taxonomy_parents)
            or set(taxonomy_parents) != {"pack." + cluster for cluster in expected_clusters}):
        raise ValueError("taxonomy/scope cluster mapping mismatch")
    metadata = {}
    for role, id_field in (("cards", "card_id"), ("chunks", "chunk_id")):
        # Project immediately; neither mathematical payload is retained in the view.
        metadata[role] = _metadata([_json(line) for line in payloads[role].splitlines() if line.strip()], id_field)
    view = build_source_parity_view(metadata["cards"], metadata["chunks"], expected_clusters)
    view["inputs"] = {role: {"sha256": hashes[role], "bytes": len(payloads[role])} for role in INPUT_ROLES}
    view["provenance"] = {"snapshot_id": snapshot_id,
                          "snapshot_status": objects["cards_manifest"].get("status"),
                          "freeze_status": objects["cards_freeze"].get("status"),
                          "chunks_corpus_id": objects["chunks_manifest"].get("corpus_id"),
                          "chunks_status": objects["chunks_manifest"].get("status"),
                          "taxonomy_id": objects["taxonomy"].get("taxonomy_id"),
                          "scope_id": objects["scope"].get("manifest_id")}
    view["view_sha256"] = hashlib.sha256(_canonical(view)).hexdigest()
    return view


def write_view_new(view, destination):
    """Materialize an audit result only to an explicitly requested new file."""
    path = Path(destination)
    if not path.parent.is_dir():
        raise ValueError("output parent must already exist")
    payload = (json.dumps(view, ensure_ascii=True, sort_keys=True, indent=2) + "\n").encode("utf-8")
    # No overwrite or implicit resume. A failed partial write remains inspectable.
    with path.open("xb") as stream:
        stream.write(payload)
        stream.flush()
        os.fsync(stream.fileno())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for role in INPUT_ROLES:
        parser.add_argument("--" + role.replace("_", "-"), required=True, type=Path)
    parser.add_argument("--expected-hash", action="append", default=[], metavar="ROLE=SHA256")
    parser.add_argument("--summary", action="store_true", help="omit selection ID arrays from stdout")
    parser.add_argument("--output", type=Path, help="optional create-new full selection-view JSON; never a card library")
    args = parser.parse_args()
    expected = {}
    for item in args.expected_hash:
        role, separator, value = item.partition("=")
        if not separator or role in expected:
            parser.error("expected hashes require distinct ROLE=SHA256 entries")
        expected[role] = value
    view = audit_paths({role: getattr(args, role) for role in INPUT_ROLES}, expected)
    if args.output is not None:
        write_view_new(view, args.output)
    if args.summary:
        view = {key: value for key, value in view.items()
                if key not in {"selected_card_ids", "selected_chunk_ids"}}
        view["selection_ids_omitted_from_stdout"] = True
        view["view_sha256_covers"] = "full_view_including_selection_ids_before_summary_projection"
    print(json.dumps(view, ensure_ascii=True, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
