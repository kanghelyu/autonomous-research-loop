"""Fabricated source-metadata fixtures; no benchmark or model use."""

import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location("parity", Path(__file__).with_name("source_parity_v1_0.py"))
parity = importlib.util.module_from_spec(spec)
spec.loader.exec_module(parity)


class SourceParityTests(unittest.TestCase):
    def setUp(self):
        self.cards = [{"card_id": "c0", "source_id": "paper.v1", "cluster": "algebra", "statement": object()},
                      {"card_id": "c1", "source_id": "card-only", "cluster": "geometry"}]
        self.chunks = [{"chunk_id": "t0", "source_id": "paper.v1", "cluster": "algebra", "text": object()},
                       {"chunk_id": "t1", "source_id": "paper.v2", "cluster": "geometry"}]

    def test_exact_intersection_preserves_full_corpus_counts(self):
        view = parity.build_source_parity_view(self.cards, self.chunks, ["algebra", "geometry", "statistics"])
        self.assertEqual(view["selected_card_ids"], ["c0"])
        self.assertEqual(view["selected_chunk_ids"], ["t0"])
        self.assertEqual(view["card_only_source_ids"], ["card-only"])
        self.assertEqual(view["chunk_only_source_ids"], ["paper.v2"])
        self.assertEqual(view["counts"]["all_cards"], 2)
        self.assertEqual(view["by_cluster"]["geometry"]["selected_cards"], 0)
        self.assertEqual(view["coverage_metadata"]["missing_card_clusters"], ["statistics"])
        self.assertFalse(view["eligible_for_embedding"])
        self.assertFalse(view["claims"]["source_version_equivalence_verified"])
        self.assertNotIn("statement", json.dumps(view))

    def test_case_whitespace_and_version_ids_never_normalized(self):
        for source_id in ("PAPER.v1", "paper.v1 ", "paper.v2"):
            with self.subTest(source_id=source_id):
                view = parity.build_source_parity_view(self.cards, [dict(self.chunks[0], source_id=source_id)])
                self.assertEqual(view["counts"]["matched_sources"], 0)

    def test_missing_source_id_duplicates_and_malformed_metadata_rejected(self):
        for cards, chunks in ((self.cards * 2, self.chunks), (self.cards, self.chunks * 2),
                              ([dict(self.cards[0], source_id="")], self.chunks),
                              ([dict(self.cards[0], source_id=None)], self.chunks),
                              (self.cards, [dict(self.chunks[0], source_id=1)]),
                              ([dict(self.cards[0], cluster=None)], self.chunks)):
            with self.assertRaises(ValueError):
                parity.build_source_parity_view(cards, chunks)

    def test_cluster_disagreement_is_reported_not_silently_remapped(self):
        view = parity.build_source_parity_view(self.cards, [dict(self.chunks[0], cluster="unknown")], ["algebra"])
        self.assertEqual(view["coverage_metadata"]["shared_source_cluster_disagreements"], ["paper.v1"])
        self.assertEqual(view["coverage_metadata"]["unmapped_chunk_clusters"], ["unknown"])

    def fixture(self, directory):
        root = Path(directory)
        objects = {
            "cards": [{key: value for key, value in row.items() if key != "statement"} for row in self.cards],
            "chunks": [{key: value for key, value in row.items() if key != "text"} for row in self.chunks],
            "scope": {"manifest_id": "scope-fixture", "primary_packs": [{"pack_id": "algebra"}]},
            "cards_freeze": {"freeze_id": "fixture"},
        }
        payloads = {key: (b"\n".join(json.dumps(row).encode() for row in value)
                          if key in {"cards", "chunks"} else json.dumps(value).encode())
                    for key, value in objects.items()}
        objects["cards_manifest"] = {"snapshot_id": "fixture", "files": {
            "cards.jsonl": hashlib.sha256(payloads["cards"]).hexdigest()}}
        objects["chunks_manifest"] = {"files": {
            "chunks.jsonl": hashlib.sha256(payloads["chunks"]).hexdigest()}}
        objects["taxonomy"] = {"source_projection": {"sha256": hashlib.sha256(payloads["scope"]).hexdigest()},
                               "parents": [{"parent_id": "pack.algebra"}]}
        for key in ("cards_manifest", "chunks_manifest", "taxonomy"):
            payloads[key] = json.dumps(objects[key]).encode()
        paths = {role: root / (role + ".json") for role in parity.INPUT_ROLES}
        for role, path in paths.items():
            path.write_bytes(payloads[role])
        return paths

    def test_seven_file_audit_binds_hashes_and_does_not_write(self):
        with tempfile.TemporaryDirectory() as directory:
            paths = self.fixture(directory)
            before = {role: path.read_bytes() for role, path in paths.items()}
            view = parity.audit_paths(paths)
            self.assertEqual(set(view["inputs"]), set(parity.INPUT_ROLES))
            self.assertRegex(view["view_sha256"], "^[0-9a-f]{64}$")
            self.assertEqual({role: path.read_bytes() for role, path in paths.items()}, before)
            self.assertEqual(len(list(Path(directory).iterdir())), 7)
            self.assertEqual(parity.audit_paths(paths)["view_sha256"], view["view_sha256"])

    def test_input_hash_mismatch_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            paths = self.fixture(directory)
            for role in parity.INPUT_ROLES:
                with self.subTest(role=role), self.assertRaisesRegex(ValueError, "hash mismatch"):
                    parity.audit_paths(paths, {role: "0" * 64})
            paths["cards"].write_bytes(paths["cards"].read_bytes() + b"\n")
            with self.assertRaisesRegex(ValueError, "manifest hash mismatch"):
                parity.audit_paths(paths)

    def test_scope_projection_and_freeze_mismatch_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            paths = self.fixture(directory)
            paths["scope"].write_bytes(paths["scope"].read_bytes() + b" ")
            with self.assertRaisesRegex(ValueError, "scope projection hash mismatch"):
                parity.audit_paths(paths)
            paths = self.fixture(directory)
            paths["cards_freeze"].write_text('{"freeze_id":"wrong"}')
            with self.assertRaisesRegex(ValueError, "freeze/snapshot"):
                parity.audit_paths(paths)

    def test_duplicate_json_keys_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate JSON"):
            parity._json('{"source_id":"a","source_id":"b"}')

    def test_optional_materialization_is_create_new_and_metadata_only(self):
        view = parity.build_source_parity_view(self.cards, self.chunks, ["algebra"])
        with tempfile.TemporaryDirectory() as directory:
            destination = Path(directory) / "view.json"
            parity.write_view_new(view, destination)
            before = destination.read_bytes()
            materialized = json.loads(before)
            self.assertEqual(materialized["selected_card_ids"], ["c0"])
            self.assertFalse(materialized["eligible_as_card"])
            self.assertNotIn('"statement"', before.decode())
            self.assertNotIn('"text"', before.decode())
            with self.assertRaises(FileExistsError):
                parity.write_view_new(view, destination)
            self.assertEqual(destination.read_bytes(), before)


if __name__ == "__main__":
    unittest.main()
