"""Local-only regression tests; synthetic vectors, no encoder/model/network calls."""

import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from retrieval_engine_v1_0 import BM25, CorpusEngine, canonical, digest, file_digest, hybrid_rrf


class CorpusFixture:
    def __init__(self, directory):
        self.root = Path(directory)
        self.paths = {}
        for role, name in {"cards": "cards.jsonl", "chunks": "chunks.jsonl",
                           "cards_manifest": "cards_manifest.json", "chunks_manifest": "chunks_manifest.json",
                           "index_manifest": "index_manifest.json", "card_index": "card_index.json",
                           "chunk_index": "chunk_index.json", "card_embeddings": "card_embeddings.npy",
                           "chunk_embeddings": "chunk_embeddings.npy"}.items():
            self.paths[role] = self.root / name
        # IDs are deliberately not sorted. z is vector row 0; a is row 2.
        self.cards = [self.card("z", "shared", "algebra", "algebra module", [1, 0]),
                      self.card("excluded", "card-only", "geometry", "geometry bundle", [0, 1]),
                      self.card("a", "shared", "geometry", "geometry surface", [0, 1])]
        self.chunks = [self.chunk("y", "shared", "algebra", "algebra module text", [1, 0]),
                       self.chunk("b", "shared", "geometry", "geometry surface text", [0, 1]),
                       self.chunk("unmatched", "chunk-only", "geometry", "geometry other text", [0, 1])]
        self.persist()

    @staticmethod
    def card(identifier, source, cluster, text, vector):
        return {"card_id": identifier, "source_id": source, "cluster": cluster,
                "statement": text, "statement_sha256": hashlib.sha256(text.encode()).hexdigest(),
                "vector": vector, "unrelated_private_metadata": "do not send"}

    @staticmethod
    def chunk(identifier, source, cluster, text, vector):
        return {"chunk_id": identifier, "source_id": source, "cluster": cluster, "text": text, "vector": vector}

    def write_json(self, role, obj):
        self.paths[role].write_bytes(canonical(obj))

    def persist(self):
        for role, rows, field in (("cards", self.cards, "card_id"), ("chunks", self.chunks, "chunk_id")):
            self.paths[role].write_bytes(b"\n".join(canonical({k: v for k, v in row.items() if k != "vector"})
                                                    for row in rows) + b"\n")
            self.write_json(role + "_manifest", {"files": {role + ".jsonl": file_digest(self.paths[role])}})
            prefix = "card" if role == "cards" else "chunk"
            np.save(self.paths[prefix + "_embeddings"], np.asarray([row["vector"] for row in rows], dtype=np.float32))
            keys = (field, "cluster", "statement_sha256") if role == "cards" else (field, "cluster", "source_id")
            self.write_json(prefix + "_index", [{key: row[key] for key in keys} for row in rows])
        self.refresh_index_manifest()

    def refresh_index_manifest(self):
        roles = ("card_index", "chunk_index", "card_embeddings", "chunk_embeddings")
        self.write_json("index_manifest", {"model_rev": "fixture", "files": {
            **{self.paths[role].name: file_digest(self.paths[role]) for role in roles},
            "_partial/does-not-exist.npy": "historical-unused"}})

    def view(self):
        view = {"schema": "mathatlas.source_parity_view.v1", "matched_source_ids": ["shared"],
                "selected_card_ids": ["a", "z"], "selected_chunk_ids": ["b", "y"],
                "inputs": {role: {"sha256": file_digest(self.paths[role])}
                           for role in ("cards", "chunks", "cards_manifest", "chunks_manifest")},
                "coverage_metadata": {"expected_clusters": ["algebra", "geometry", "statistics"]}}
        view["view_sha256"] = digest(view)
        path = self.root / "view.json"
        path.write_bytes(canonical(view))
        return path

    def engine(self, **kwargs):
        defaults = {"paths": self.paths, "embed_fn": lambda query: np.asarray([1.0, 0.0]),
                    "embed_identity": "fixture-unit-vector"}
        defaults.update(kwargs)
        return CorpusEngine(self.root, **defaults)


class EngineTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.fixture = CorpusFixture(self.temp.name)

    def test_k0_calls_no_callbacks(self):
        def forbidden(*args):
            raise AssertionError("model callback forbidden for K0")
        engine = self.fixture.engine(embed_fn=forbidden)
        result = engine.prepare("question", "K0", route_fn=forbidden, rerank_fn=forbidden)
        self.assertEqual(result["context"], "")
        self.assertEqual(result["trace"]["final_ids"], [])
        for key in ("embedding_ms", "retrieval_ms", "routing_ms", "rerank_ms"):
            self.assertEqual(result["timings"][key], 0.0)

    def test_selector_maps_ids_to_original_embedding_rows(self):
        engine = self.fixture.engine(selection_view=self.fixture.view(), retrieval_mode="dense")
        self.assertEqual(engine.card_ids, ["z", "a"])
        card_result = engine.prepare("algebra", "K2", top_k=1, pool_k=2)
        chunk_result = engine.prepare("algebra", "K1", top_k=1, pool_k=2)
        self.assertEqual(card_result["trace"]["final_ids"], ["z"])
        self.assertEqual(chunk_result["trace"]["final_ids"], ["y"])
        self.assertEqual(engine.coverage["statistics"], {"cards": 0, "chunks": 0})
        self.assertNotIn("excluded", card_result["trace"]["candidate_ids"])
        self.assertFalse(engine.binding["legacy_encoder_index_binding_verified"])

    def test_legacy_primary_hash_validation_and_index_order(self):
        # The unused historical partial entry need not exist.
        self.fixture.engine()
        self.fixture.paths["cards"].write_bytes(b"changed")
        with self.assertRaisesRegex(ValueError, "manifest mismatch"):
            self.fixture.engine()
        self.fixture.persist()
        index = json.loads(self.fixture.paths["card_index"].read_text())
        self.fixture.write_json("card_index", list(reversed(index)))
        self.fixture.refresh_index_manifest()
        with self.assertRaisesRegex(ValueError, "index order"):
            self.fixture.engine()

    def test_tampered_embedding_and_nonfinite_data_rejected(self):
        np.save(self.fixture.paths["card_embeddings"], np.zeros((3, 2), dtype=np.float32))
        with self.assertRaisesRegex(ValueError, "manifest mismatch"):
            self.fixture.engine()
        self.fixture.refresh_index_manifest()
        with self.assertRaisesRegex(ValueError, "not L2 normalized"):
            self.fixture.engine()
        np.save(self.fixture.paths["card_embeddings"], np.full((3, 2), np.nan, dtype=np.float32))
        self.fixture.refresh_index_manifest()
        with self.assertRaisesRegex(ValueError, "invalid embedding"):
            self.fixture.engine()

    def test_tampered_view_and_wrong_source_selection_rejected(self):
        path = self.fixture.view()
        view = json.loads(path.read_text())
        view["selected_card_ids"] = ["excluded"]
        path.write_bytes(canonical(view))
        with self.assertRaisesRegex(ValueError, "view digest"):
            self.fixture.engine(selection_view=path)
        view["view_sha256"] = digest({key: value for key, value in view.items() if key != "view_sha256"})
        path.write_bytes(canonical(view))
        with self.assertRaisesRegex(ValueError, "exact source intersection"):
            self.fixture.engine(selection_view=path)

    def test_statement_metadata_hash_validated(self):
        self.fixture.cards[0]["statement"] += " changed"
        self.fixture.persist()
        with self.assertRaisesRegex(ValueError, "statement hash"):
            self.fixture.engine()

    def test_routing_query_only_and_bonus_changes_top_result(self):
        seen = []
        engine = self.fixture.engine(selection_view=self.fixture.view())
        def route(query):
            seen.append(query)
            return {"domains": ["geometry"], "weights": [100], "confidence": 99}
        result = engine.prepare("algebra module", "K2D", route_fn=route, top_k=1, pool_k=2)
        self.assertEqual(seen, ["algebra module"])
        self.assertEqual(result["trace"]["final_ids"], ["a"])
        self.assertEqual(result["trace"]["routing"]["status"], "routed")

    def test_bad_route_fallback_and_transport_exception(self):
        engine = self.fixture.engine()
        cases = [None, [], {"domains": ["unknown"], "weights": [100]},
                 {"domains": ["algebra"], "weights": [True]},
                 {"domains": ["algebra", "algebra"], "weights": [50, 50]},
                 {"domains": ["algebra"], "weights": [100], "confidence": 49}]
        original = engine.prepare("algebra", "K2")["trace"]["final_ids"]
        for case in cases:
            with self.subTest(case=case):
                result = engine.prepare("algebra", "K2D", route_fn=lambda query: case)
                self.assertEqual(result["trace"]["routing"]["status"], "fallback")
                self.assertEqual(result["trace"]["final_ids"], original)
        def failure(query):
            raise TimeoutError("pending")
        with self.assertRaises(TimeoutError):
            engine.prepare("algebra", "K2D", route_fn=failure)

    def test_reranker_sees_projected_routed_pool_and_tracks_final_ids(self):
        engine = self.fixture.engine(selection_view=self.fixture.view())
        def rerank(query, records):
            self.assertEqual(query, "algebra")
            self.assertEqual(records[0]["id"], "a")
            self.assertEqual(set(records[0]), {"id", "text", "source_id", "cluster"})
            return {"ids": ["z"], "status": "reranked", "metadata": {
                "attempts": 2, "raw": "private", "prompt_tokens": 9}}
        result = engine.prepare("algebra", "K2D_RR", top_k=1, pool_k=2, rerank_fn=rerank,
                                route_fn=lambda query: {"domains": ["geometry"], "weights": [100]})
        trace = result["trace"]
        self.assertEqual(trace["candidate_ids"], ["a", "z"])
        self.assertEqual(trace["candidate_stage"], "routed_hybrid_pool")
        self.assertEqual(trace["final_ids"], ["z"])
        self.assertEqual(trace["reranking"]["metadata"], {"attempts": 2, "prompt_tokens": 9})
        self.assertEqual(trace["context_sha256"], hashlib.sha256(result["context"].encode()).hexdigest())
        self.assertGreaterEqual(result["timings"]["prepare_total_ms"], sum(
            value for key, value in result["timings"].items() if key != "prepare_total_ms"))

    def test_invalid_rerank_is_explicit_fallback(self):
        engine = self.fixture.engine()
        cases = [None, {"ids": ["z", "z"], "status": "reranked"},
                 {"ids": ["z", "missing"], "status": "reranked"},
                 {"ids": [0, 1], "status": "reranked"},
                 {"ids": ["z"], "status": "reranked"}]
        for case in cases:
            with self.subTest(case=case):
                result = engine.prepare("algebra", "K2D_RR", top_k=2, pool_k=3,
                                        rerank_fn=lambda query, records: case)
                self.assertEqual(result["trace"]["reranking"]["reason"], "INVALID_RANKING")
                self.assertEqual(result["trace"]["final_ids"], result["trace"]["candidate_ids"][:2])
        def failure(query, records):
            raise ConnectionError("pending")
        with self.assertRaises(ConnectionError):
            engine.prepare("algebra", "K2D_RR", rerank_fn=failure)

    def test_bm25_mode_skips_embedding_and_matches_formula(self):
        def forbidden(query):
            raise AssertionError("BM25 should not embed")
        engine = self.fixture.engine(retrieval_mode="bm25", embed_fn=forbidden)
        result = engine.prepare("algebra", "K1")
        self.assertEqual(result["trace"]["final_ids"][0], "y")
        self.assertEqual(result["timings"]["embedding_ms"], 0)
        bm = BM25(["one one", "two two"])
        expected = np.log(2) * 2 * 2.5 / (2 + 1.5)
        np.testing.assert_allclose(bm.scores("one"), [expected, 0])
        np.testing.assert_allclose(BM25(["", ""]).scores("one"), [0, 0])

    def test_deterministic_rrf_ties_and_dense_vector_validation(self):
        order, scores = hybrid_rrf(["z", "a"], np.asarray([0, 0]), np.asarray([0, 0]))
        self.assertEqual(order, ["a", "z"])
        self.assertEqual(scores["a"], 2 / 61)
        for vector in ([0, 0], [1, 0, 0], [float("inf"), 0]):
            with self.subTest(vector=vector):
                engine = self.fixture.engine(embed_fn=lambda query: vector)
                with self.assertRaisesRegex(ValueError, "query embedding"):
                    engine.prepare("question", "K2")

    def test_callable_identity_binding_changes_and_assets_are_hashed(self):
        first = self.fixture.engine()
        second = self.fixture.engine(embed_identity="changed-wrapper")
        self.assertNotEqual(first.binding_sha256, second.binding_sha256)
        with self.assertRaisesRegex(ValueError, "explicit embed_identity"):
            self.fixture.engine(embed_identity=None)
        directory = self.fixture.root / "encoder"
        directory.mkdir()
        (directory / "model.onnx").write_bytes(b"fixture only, not executable")
        third = self.fixture.engine(encoder_dir=directory)
        self.assertEqual(third.binding["encoder_files"]["model.onnx"], file_digest(directory / "model.onnx"))

    def test_invalid_budgets_and_duplicate_ids_rejected(self):
        engine = self.fixture.engine()
        for kwargs in ({"top_k": True}, {"pool_k": 1}, {"item_chars": 0}):
            with self.assertRaises(ValueError):
                engine.prepare("query", "K2", **kwargs)
        self.fixture.cards[1]["card_id"] = "z"
        self.fixture.persist()
        with self.assertRaisesRegex(ValueError, "duplicate card_id"):
            self.fixture.engine()


if __name__ == "__main__":
    unittest.main()
