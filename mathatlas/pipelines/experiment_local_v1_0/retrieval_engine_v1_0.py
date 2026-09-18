"""Portable, read-only retrieval with exact input binding and injected model calls.

No tasks, gold, identity, credentials, network transports, or legacy API runners
are imported. The existing embedding builder's CLS/L2 and RRF formulas are
preserved, with deterministic ID tie-breaking. A source-ID parity selector is
an optional mechanism control, not a claim of source-version equivalence.
"""

from collections import Counter
import hashlib
import json
import math
from pathlib import Path
import re
import time

import numpy as np


VERSION = "mathatlas.retrieval_engine.v1"
ARMS = {"K0", "K1", "K2", "K2D", "K2D_RR"}


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"), allow_nan=False).encode("utf-8")


def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()


def file_digest(path):
    hasher = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for part in iter(lambda: stream.read(1024 * 1024), b""):
            hasher.update(part)
    return hasher.hexdigest()


def _unique_object(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError("duplicate JSON key")
        obj[key] = value
    return obj


def _json(text):
    return json.loads(text, object_pairs_hook=_unique_object,
                      parse_constant=lambda value: (_ for _ in ()).throw(ValueError("nonfinite JSON")))


def _text(row, key):
    if type(row) is not dict or type(row.get(key)) is not str or not row[key].strip():
        raise ValueError("missing or invalid " + key)
    return row[key]


def _ids(values, name):
    if (type(values) is not list or any(type(v) is not str or not v.strip() for v in values)
            or len(values) != len(set(values))):
        raise ValueError("invalid or duplicate " + name)
    return values


def tokenize(text):
    return re.findall(r"[a-z0-9]+", text.lower())


class BM25:
    """Sparse posting lists; same k1/b and repeated query-term behavior as v2."""

    def __init__(self, documents, k1=1.5, b=0.75):
        self.k1, self.b = k1, b
        self.size = len(documents)
        lengths, postings = [], {}
        for index, document in enumerate(documents):
            terms = tokenize(document)
            lengths.append(len(terms))
            for term, count in Counter(terms).items():
                postings.setdefault(term, []).append((index, count))
        self.lengths = np.asarray(lengths, dtype=np.float64)
        self.avgdl = float(self.lengths.mean()) if self.size else 0.0
        self.postings = postings
        self.idf = {term: math.log(1 + (self.size - len(rows) + 0.5) / (len(rows) + 0.5))
                    for term, rows in postings.items()}

    def scores(self, query):
        result = np.zeros(self.size, dtype=np.float64)
        if self.avgdl == 0:
            return result
        for term in tokenize(query):
            for index, count in self.postings.get(term, ()):
                denominator = count + self.k1 * (1 - self.b + self.b * self.lengths[index] / self.avgdl)
                result[index] += self.idf[term] * count * (self.k1 + 1) / denominator
        return result


def rank_scores(ids, scores):
    return sorted(range(len(ids)), key=lambda index: (-float(scores[index]), ids[index]))


def hybrid_rrf(ids, bm_scores, dense_scores, depth=200, constant=60):
    scores = {}
    for values in (bm_scores, dense_scores):
        for rank, index in enumerate(rank_scores(ids, values)[:depth]):
            scores[ids[index]] = scores.get(ids[index], 0.0) + 1 / (constant + rank + 1)
    order = sorted(scores, key=lambda identifier: (-scores[identifier], identifier))
    return order, scores


class CorpusEngine:
    """One preloaded corpus, many queries. No model calls occur at construction.

    ``route_fn(query)`` returns domains (cluster IDs) and integer weights totaling
    100, optionally route_class/confidence. It receives no identity or corpus.
    ``rerank_fn(query, candidates)`` receives projected id/text/source_id/cluster
    records and returns {ids: [...], status: 'reranked'|'fallback', metadata: {...}}.
    IDs must be exactly min(top_k, candidate count), unique candidate members.
    Invalid model outputs explicitly fall back; exceptions propagate unchanged.
    The caller binds callable code/model/prompt identities into its own run spec.
    """

    def __init__(self, root, encoder_dir=None, selection_view=None, embed_fn=None, *,
                 paths=None, retrieval_mode="hybrid", domain_ids=None,
                 embed_identity=None):
        started = time.perf_counter()
        root = Path(root)
        corpus = root / "card_sources" / "experiment_local"
        defaults = {
            "cards": corpus / "snapshot_v1_0" / "cards.jsonl",
            "cards_manifest": corpus / "snapshot_v1_0" / "manifest.json",
            "chunks": corpus / "k1_chunks_v1_0" / "chunks.jsonl",
            "chunks_manifest": corpus / "k1_chunks_v1_0" / "manifest.json",
            "index_manifest": corpus / "index_v1_0" / "manifest.json",
            **{role: corpus / "index_v1_0" / filename for role, filename in {
                "card_index": "card_index.json", "chunk_index": "chunk_index.json",
                "card_embeddings": "card_embeddings.npy", "chunk_embeddings": "chunk_embeddings.npy"}.items()},
        }
        if paths is not None:
            if type(paths) is not dict or set(paths) - set(defaults):
                raise ValueError("unknown corpus path role")
            defaults.update({role: Path(path) for role, path in paths.items()})
        if retrieval_mode not in {"hybrid", "dense", "bm25"}:
            raise ValueError("invalid retrieval_mode")
        self.paths = defaults
        self.input_hashes = {role: file_digest(path) for role, path in defaults.items()}
        manifests = {role: _json(defaults[role].read_text(encoding="utf-8"))
                     for role in ("cards_manifest", "chunks_manifest", "index_manifest")}
        for role, manifest_role, filename in (
                ("cards", "cards_manifest", "cards.jsonl"), ("chunks", "chunks_manifest", "chunks.jsonl"),
                ("card_index", "index_manifest", "card_index.json"),
                ("chunk_index", "index_manifest", "chunk_index.json"),
                ("card_embeddings", "index_manifest", "card_embeddings.npy"),
                ("chunk_embeddings", "index_manifest", "chunk_embeddings.npy")):
            if manifests[manifest_role].get("files", {}).get(filename) != self.input_hashes[role]:
                raise ValueError("manifest mismatch: " + role)
        all_cards = [_json(line) for line in defaults["cards"].read_text(encoding="utf-8").splitlines() if line.strip()]
        all_chunks = [_json(line) for line in defaults["chunks"].read_text(encoding="utf-8").splitlines() if line.strip()]
        for rows, id_field, text_field in ((all_cards, "card_id", "statement"), (all_chunks, "chunk_id", "text")):
            _ids([_text(row, id_field) for row in rows], id_field)
            for row in rows:
                for key in ("source_id", "cluster", text_field):
                    _text(row, key)
        card_index = _json(defaults["card_index"].read_text(encoding="utf-8"))
        chunk_index = _json(defaults["chunk_index"].read_text(encoding="utf-8"))
        self._validate_index(all_cards, card_index, "card_id")
        self._validate_index(all_chunks, chunk_index, "chunk_id")
        card_vectors = np.load(defaults["card_embeddings"], allow_pickle=False)
        chunk_vectors = np.load(defaults["chunk_embeddings"], allow_pickle=False)
        for rows, vectors in ((all_cards, card_vectors), (all_chunks, chunk_vectors)):
            if (vectors.ndim != 2 or len(vectors) != len(rows) or vectors.shape[1] < 1
                    or not np.issubdtype(vectors.dtype, np.floating) or not np.isfinite(vectors).all()):
                raise ValueError("invalid embedding matrix")
            if len(vectors) and not np.allclose(np.linalg.norm(vectors, axis=1), 1.0, rtol=2e-3, atol=2e-3):
                raise ValueError("stored embeddings are not L2 normalized")
        if card_vectors.shape[1] != chunk_vectors.shape[1]:
            raise ValueError("embedding dimensions disagree")
        self.dimension = card_vectors.shape[1]
        self.selection = None
        if selection_view is not None:
            path = Path(selection_view)
            self.input_hashes["selection_view"] = file_digest(path)
            view = _json(path.read_text(encoding="utf-8"))
            self._validate_view(view, all_cards, all_chunks)
            self.selection = view
            chosen_cards = set(view["selected_card_ids"])
            chosen_chunks = set(view["selected_chunk_ids"])
            # Map selected IDs to original corpus rows, never use selector order as vector positions.
            card_positions = [index for index, row in enumerate(all_cards) if row["card_id"] in chosen_cards]
            chunk_positions = [index for index, row in enumerate(all_chunks) if row["chunk_id"] in chosen_chunks]
            cards = [all_cards[index] for index in card_positions]
            chunks = [all_chunks[index] for index in chunk_positions]
            card_vectors, chunk_vectors = card_vectors[card_positions], chunk_vectors[chunk_positions]
        else:
            cards, chunks = all_cards, all_chunks
        self.cards, self.chunks = cards, chunks
        self.card_vectors, self.chunk_vectors = card_vectors, chunk_vectors
        self.card_vectors.flags.writeable = False
        self.chunk_vectors.flags.writeable = False
        self.card_ids = [row["card_id"] for row in cards]
        self.chunk_ids = [row["chunk_id"] for row in chunks]
        self.cards_by_id = {row["card_id"]: row for row in cards}
        self.chunks_by_id = {row["chunk_id"]: row for row in chunks}
        self.bm_cards = BM25([row["statement"] for row in cards])
        self.bm_chunks = BM25([row["text"] for row in chunks])
        corpus_domains = {row["cluster"] for row in all_cards + all_chunks}
        if domain_ids is not None and type(domain_ids) not in (list, tuple):
            raise ValueError("domain_ids must be a list or tuple")
        declared = domain_ids if domain_ids is not None else sorted(corpus_domains | set(
            (self.selection or {}).get("coverage_metadata", {}).get("expected_clusters", [])))
        self.domain_ids = _ids(list(declared), "domain_ids")
        if not corpus_domains <= set(self.domain_ids):
            raise ValueError("taxonomy omits existing corpus domains")
        self.coverage = {domain: {"cards": sum(row["cluster"] == domain for row in cards),
                                  "chunks": sum(row["cluster"] == domain for row in chunks)}
                         for domain in self.domain_ids}
        self.retrieval_mode = retrieval_mode
        encoder_files = {}
        if encoder_dir is not None:
            directory = Path(encoder_dir)
            if not directory.is_dir():
                raise ValueError("encoder_dir is not a directory")
            encoder_files = {path.relative_to(directory).as_posix(): file_digest(path)
                             for path in sorted(directory.rglob("*")) if path.is_file()}
        if not callable(embed_fn) or type(embed_identity) is not str or not embed_identity.strip():
            raise ValueError("embed_fn and explicit embed_identity are required")
        self.embed_fn = embed_fn
        encoder_identity = {"kind": "injected", "identity": embed_identity}
        # Detect corpus replacement during preload. Loaded arrays/text are then the
        # immutable-by-convention snapshot; the engine never reloads inputs mid-run.
        for role, path in defaults.items():
            if file_digest(path) != self.input_hashes[role]:
                raise ValueError("input changed while loading: " + role)
        self.counts = {"all_cards": len(all_cards), "all_chunks": len(all_chunks),
                       "cards": len(cards), "chunks": len(chunks)}
        self.binding = {"schema": VERSION, "input_hashes": dict(self.input_hashes),
                        "code_sha256": file_digest(__file__), "encoder_files": encoder_files,
                        "encoder": encoder_identity, "retrieval_mode": retrieval_mode,
                        "domain_ids": self.domain_ids, "counts": self.counts,
                        "legacy_index_manifest_validation": "primary_four_files_only; partial/self references not consumed",
                        "legacy_encoder_index_binding_verified": False,
                        "index_model_revision": manifests["index_manifest"].get("model_rev"),
                        "ranking": {"rrf_constant": 60, "rrf_depth": 200,
                                    "bm25_k1": 1.5, "bm25_b": 0.75,
                                    "domain_bonus": "base/max(abs(base))+weight/100",
                                    "query_vector": "finite_nonzero_then_L2_normalize", "tie_break": "ID_ASC"}}
        self.binding_sha256 = digest(self.binding)
        self.load_ms = (time.perf_counter() - started) * 1000

    @staticmethod
    def _validate_index(rows, index, field):
        if type(index) is not list or len(index) != len(rows):
            raise ValueError("index length mismatch: " + field)
        for row, item in zip(rows, index):
            if type(item) is not dict or item.get(field) != row[field] or item.get("cluster") != row["cluster"]:
                raise ValueError("index order/metadata mismatch: " + field)
            if field == "chunk_id" and item.get("source_id") != row["source_id"]:
                raise ValueError("chunk source/index mismatch")
            if field == "card_id":
                actual = hashlib.sha256(row["statement"].encode("utf-8")).hexdigest()
                if item.get("statement_sha256") != actual or row.get("statement_sha256", actual) != actual:
                    raise ValueError("card statement hash mismatch")

    def _validate_view(self, view, cards, chunks):
        if type(view) is not dict or view.get("schema") != "mathatlas.source_parity_view.v1":
            raise ValueError("invalid selection view schema")
        unsigned = {key: value for key, value in view.items() if key != "view_sha256"}
        if view.get("view_sha256") != digest(unsigned):
            raise ValueError("selection view digest mismatch")
        for role in ("cards", "chunks", "cards_manifest", "chunks_manifest"):
            if view.get("inputs", {}).get(role, {}).get("sha256") != self.input_hashes[role]:
                raise ValueError("selection input mismatch: " + role)
        shared = {row["source_id"] for row in cards} & {row["source_id"] for row in chunks}
        if set(_ids(view.get("matched_source_ids"), "matched_source_ids")) != shared:
            raise ValueError("selection shared source mismatch")
        for rows, field, key in ((cards, "card_id", "selected_card_ids"),
                                 (chunks, "chunk_id", "selected_chunk_ids")):
            selected = set(_ids(view.get(key), key))
            expected = {row[field] for row in rows if row["source_id"] in shared}
            if selected != expected:
                raise ValueError("selection is not the exact source intersection: " + key)

    def _routing(self, query, route_fn):
        if route_fn is None:
            return {"status": "fallback", "reason": "NO_ROUTER"}
        result = route_fn(query)  # Infrastructure errors must propagate, not masquerade as abstention.
        if type(result) is not dict:
            return {"status": "fallback", "reason": "INVALID_ROUTE"}
        if result.get("status") == "fallback":
            reasons = {"abstain": "ROUTER_ABSTAINED", "low_confidence": "LOW_CONFIDENCE",
                       "invalid_model_route": "INVALID_MODEL_ROUTE"}
            return {"status": "fallback", "reason": reasons.get(result.get("reason"), "ROUTER_FALLBACK")}
        if result.get("status") not in (None, "routed"):
            return {"status": "fallback", "reason": "INVALID_ROUTE"}
        if result.get("route_class") not in (None, "ROUTED") or result.get("abstain") is True:
            return {"status": "fallback", "reason": "ROUTER_ABSTAINED"}
        domains, weights = result.get("domains"), result.get("weights")
        if (type(domains) is not list or not 1 <= len(domains) <= 4
                or any(type(value) is not str or value not in self.domain_ids for value in domains)
                or len(domains) != len(set(domains)) or type(weights) is not list
                or len(weights) != len(domains)
                or any(type(value) is not int or value <= 0 for value in weights) or sum(weights) != 100):
            return {"status": "fallback", "reason": "INVALID_ROUTE"}
        confidence = result.get("confidence", 100)
        if type(confidence) is not int or not 0 <= confidence <= 100:
            return {"status": "fallback", "reason": "INVALID_CONFIDENCE"}
        if confidence < 50:
            return {"status": "fallback", "reason": "LOW_CONFIDENCE"}
        if result.get("class") not in (None, "SINGLE_DOMAIN" if len(domains) == 1 else "BRIDGE"):
            return {"status": "fallback", "reason": "CLASS_CARDINALITY_MISMATCH"}
        return {"status": "routed", "domains": domains, "weights": weights, "confidence": confidence,
                "domains_without_cards": [domain for domain in domains if self.coverage[domain]["cards"] == 0]}

    def prepare(self, query, arm, *, route_fn=None, rerank_fn=None, top_k=8, pool_k=20, item_chars=480):
        if type(query) is not str or not query.strip():
            raise ValueError("query must be nonempty text")
        if arm not in ARMS:
            raise ValueError("unsupported arm")
        if any(type(value) is not int or value < 1 for value in (top_k, pool_k, item_chars)) or pool_k < top_k:
            raise ValueError("invalid retrieval budget")
        start = time.perf_counter()
        timings = {"embedding_ms": 0.0, "retrieval_ms": 0.0, "routing_ms": 0.0,
                   "rerank_ms": 0.0, "context_ms": 0.0, "prepare_total_ms": 0.0}
        trace = {"schema": VERSION, "arm": arm, "binding_sha256": self.binding_sha256,
                 "query_sha256": hashlib.sha256(query.encode("utf-8")).hexdigest(),
                 "transport_owner": "caller_injected_functions", "candidate_ids": [], "final_ids": [],
                 "routing": {"status": "not_used"}, "reranking": {"status": "not_used"},
                 "source_parity_view": self.selection is not None,
                 "retrieval_mode": self.retrieval_mode, "top_k": top_k, "pool_k": pool_k,
                 "item_chars": item_chars, "coverage": self.coverage}
        if arm == "K0":
            trace["context_sha256"] = hashlib.sha256(b"").hexdigest()
            timings["prepare_total_ms"] = (time.perf_counter() - start) * 1000
            return {"context": "", "trace": trace, "timings": timings}
        is_chunk = arm == "K1"
        ids = self.chunk_ids if is_chunk else self.card_ids
        by_id = self.chunks_by_id if is_chunk else self.cards_by_id
        vectors = self.chunk_vectors if is_chunk else self.card_vectors
        bm = self.bm_chunks if is_chunk else self.bm_cards
        query_vector = None
        if self.retrieval_mode != "bm25" and ids:
            tick = time.perf_counter()
            query_vector = np.asarray(self.embed_fn(query), dtype=np.float32)
            if (query_vector.shape != (self.dimension,) or not np.isfinite(query_vector).all()
                    or np.linalg.norm(query_vector) <= 1e-12):
                raise ValueError("invalid query embedding")
            query_vector = query_vector / np.linalg.norm(query_vector)
            timings["embedding_ms"] = (time.perf_counter() - tick) * 1000
        tick = time.perf_counter()
        if not ids:
            order, scores = [], {}
        elif self.retrieval_mode == "hybrid":
            order, scores = hybrid_rrf(ids, bm.scores(query), vectors @ query_vector)
        else:
            values = bm.scores(query) if self.retrieval_mode == "bm25" else vectors @ query_vector
            order = [ids[index] for index in rank_scores(ids, values)]
            scores = dict(zip(ids, map(float, values)))
        timings["retrieval_ms"] += (time.perf_counter() - tick) * 1000
        if arm in {"K2D", "K2D_RR"}:
            tick = time.perf_counter()
            trace["routing"] = self._routing(query, route_fn)
            timings["routing_ms"] = (time.perf_counter() - tick) * 1000
            if trace["routing"]["status"] == "routed" and order:
                tick = time.perf_counter()
                weights = dict(zip(trace["routing"]["domains"], trace["routing"]["weights"]))
                scale = max(abs(value) for value in scores.values()) or 1.0
                scores = {identifier: score / scale + weights.get(by_id[identifier]["cluster"], 0) / 100
                          for identifier, score in scores.items()}
                order = sorted(order, key=lambda identifier: (-scores[identifier], identifier))
                timings["retrieval_ms"] += (time.perf_counter() - tick) * 1000
        candidates = order[:pool_k]
        final = candidates[:top_k]
        trace["candidate_ids"] = candidates
        if arm == "K2D_RR":
            prefix = "routed_" if trace["routing"]["status"] == "routed" else "global_"
            trace["candidate_stage"] = prefix + self.retrieval_mode + "_pool"
        else:
            trace["candidate_stage"] = "retrieval_pool"
        if arm == "K2D_RR":
            tick = time.perf_counter()
            status = {"status": "fallback", "reason": "NO_RERANKER" if rerank_fn is None else "EMPTY_POOL"}
            if rerank_fn is not None and candidates:
                records = [{"id": identifier, "text": by_id[identifier]["statement"][:item_chars],
                            "source_id": by_id[identifier]["source_id"], "cluster": by_id[identifier]["cluster"]}
                           for identifier in candidates]
                result = rerank_fn(query, records)
                if type(result) is dict:
                    proposed = result.get("ids")
                    valid = (type(proposed) is list and len(proposed) == min(top_k, len(candidates))
                             and all(type(value) is str for value in proposed)
                             and len(proposed) == len(set(proposed)) and set(proposed) <= set(candidates))
                    if valid and result.get("status") == "reranked":
                        final = proposed
                        status = {"status": "reranked"}
                    elif valid and result.get("status") == "fallback" and proposed == final:
                        status = {"status": "fallback", "reason": "RERANKER_FALLBACK"}
                    else:
                        status = {"status": "fallback", "reason": "INVALID_RANKING"}
                    # Only bounded, non-content transport summaries enter the trace.
                    metadata = result.get("metadata", {})
                    if type(metadata) is dict:
                        safe = {key: value for key, value in metadata.items()
                                if key in {"attempts", "wall_ms", "prompt_tokens", "completion_tokens", "eval_count"}
                                and type(value) in {int, float} and value >= 0 and math.isfinite(value)}
                        status["metadata"] = safe
                else:
                    status = {"status": "fallback", "reason": "INVALID_RANKING"}
            trace["reranking"] = status
            timings["rerank_ms"] = (time.perf_counter() - tick) * 1000
        tick = time.perf_counter()
        text_field, label = ("text", "chunk") if is_chunk else ("statement", "card")
        context = "\n\n".join(label + " " + identifier + " (" + by_id[identifier]["source_id"] + "): "
                               + by_id[identifier][text_field][:item_chars] for identifier in final)
        trace["final_ids"] = final
        trace["context_sha256"] = hashlib.sha256(context.encode("utf-8")).hexdigest()
        trace["retrieval_status"] = "retrieved" if final else "empty_selected_corpus"
        timings["context_ms"] = (time.perf_counter() - tick) * 1000
        timings["prepare_total_ms"] = (time.perf_counter() - start) * 1000
        return {"context": context, "trace": trace, "timings": timings}
