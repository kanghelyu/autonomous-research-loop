#!/usr/bin/env python3
# embed_index_v1_0.py — bge-m3 ONNX embedding + index builder (LOCAL_PILOT)
# Reuses the old-KB validated runtime at D:\MA_RT\bge_m3_v1 (rev 5617a9f61b028005a4858fdac845db406aefb181).
# Preregistration: benchmark_private/control/local_double_blind_preregistration_v1_0.md
# Checkpointed: per-batch shards under index_v1_0/_partial; restarts resume automatically.
import json, hashlib, sys, time
from pathlib import Path
import numpy as np
import onnxruntime as ort
from tokenizers import Tokenizer

ROOT = Path(__file__).resolve().parents[2]
SNAP = ROOT / "card_sources" / "experiment_local" / "snapshot_v1_0"
CHUNKS = ROOT / "card_sources" / "experiment_local" / "k1_chunks_v1_0"
INDEX = ROOT / "card_sources" / "experiment_local" / "index_v1_0"
PART = INDEX / "_partial"
MODEL_DIR = Path("D:/MA_RT/bge_m3_v1/model_snapshot/onnx")
MAXLEN = 512
BATCH = 32
THREADS = 20

def sha(s: str) -> str:
    return hashlib.sha256(s.encode("utf-8")).hexdigest()

def render_card(c) -> str:
    return "source: " + str(c.get("source_id","")) + "\nlabel: " + str(c.get("label","")) + "\nstatement: " + c.get("statement","")

_STACK = None

def _stack():
    global _STACK
    if _STACK is None:
        tok = Tokenizer.from_file(str(MODEL_DIR / "tokenizer.json"))
        so = ort.SessionOptions()
        so.intra_op_num_threads = THREADS
        so.inter_op_num_threads = 1
        sess = ort.InferenceSession(str(MODEL_DIR / "model.onnx"), sess_options=so, providers=["CPUExecutionProvider"])
        _STACK = (tok, sess)
    return _STACK

def embed_once(text: str):
    """L2-normalized CLS embedding of a single text (maxlen truncated right)."""
    tok, sess = _stack()
    enc = tok.encode(text)
    enc.truncate(MAXLEN, direction="right")
    ids = np.zeros((1, len(enc.ids)), dtype=np.int64)
    mask = np.ones((1, len(enc.ids)), dtype=np.int64)
    ids[0] = enc.ids
    res = sess.run(None, {"input_ids": ids, "attention_mask": mask})
    v = np.asarray(res[0])[0, 0, :].astype(np.float32)
    return v / (np.linalg.norm(v) + 1e-12)

def embed_all(texts, tag):
    """Length-bucketed embedding with per-batch text-hash checkpoint shards.
    Deterministic: batches are formed by sorting on (min(encoded_len, MAXLEN), sha(text));
    each batch shard is keyed by the sorted joined sha-256 of its texts, so restarts resume exactly.
    Per-text truncation and outputs are IDENTICAL to plain batching (no semantic change)."""
    tok, sess = _stack()
    shard_dir = PART / tag
    shard_dir.mkdir(parents=True, exist_ok=True)
    hashes = [sha(t) for t in texts]
    encs_all = tok.encode_batch(texts)
    idx_sorted = sorted(range(len(texts)), key=lambda i: (min(len(encs_all[i].ids), MAXLEN), hashes[i]))
    results = {}
    n_batches = (len(idx_sorted) + BATCH - 1) // BATCH
    done_batches = 0
    for bi in range(n_batches):
        batch_idx = idx_sorted[bi*BATCH:(bi+1)*BATCH]
        key = sha("|".join(sorted(hashes[j] for j in batch_idx)))
        sp = shard_dir / ("b_" + key + ".npy")
        if sp.exists():
            embs = np.load(sp)
            done_batches += 1
        else:
            encs = [encs_all[j] for j in batch_idx]
            maxlen = min(max(len(e.ids) for e in encs), MAXLEN)
            ids = np.zeros((len(encs), maxlen), dtype=np.int64)
            mask = np.zeros((len(encs), maxlen), dtype=np.int64)
            for k, e in enumerate(encs):
                e.truncate(maxlen, direction="right")
                ids[k, :len(e.ids)] = e.ids
                mask[k, :len(e.ids)] = 1
            res = sess.run(None, {"input_ids": ids, "attention_mask": mask})
            embs = np.asarray(res[0])[:, 0, :].astype(np.float32)
            embs = embs / (np.linalg.norm(embs, axis=1, keepdims=True) + 1e-12)
            np.save(sp, embs)
        for k, j in enumerate(batch_idx):
            results[j] = embs[k]
        if (bi + 1) % 8 == 0 or bi + 1 == n_batches:
            print(tag, "batches done:", bi + 1, "/", n_batches, "(resumed:", done_batches, ")", flush=True)
    return np.vstack([results[j] for j in range(len(texts))])

def main():
    print("stage: start", flush=True)
    INDEX.mkdir(parents=True, exist_ok=True)
    _stack()
    print("stage: session loaded", flush=True)

    # cards
    cards = [json.loads(l) for l in open(SNAP / "cards.jsonl", encoding="utf-8") if l.strip()]
    t0 = time.time()
    emb = embed_all([render_card(c) for c in cards], "cards")
    np.save(INDEX / "card_embeddings.npy", emb)
    with open(INDEX / "card_index.json", "w", encoding="utf-8") as f:
        json.dump([{"card_id": c["card_id"], "cluster": c["cluster"], "license": c["license"],
                    "statement_sha256": c.get("statement_sha256", sha(c["statement"]))} for c in cards], f, sort_keys=True)
    print("cards done:", len(cards), "in", round(time.time()-t0, 1), "s", flush=True)

    # chunks
    if (CHUNKS / "chunks.jsonl").exists():
        chunks = [json.loads(l) for l in open(CHUNKS / "chunks.jsonl", encoding="utf-8") if l.strip()]
        t0 = time.time()
        cemb = embed_all([c["text"] for c in chunks], "chunks")
        np.save(INDEX / "chunk_embeddings.npy", cemb)
        with open(INDEX / "chunk_index.json", "w", encoding="utf-8") as f:
            json.dump([{"chunk_id": c["chunk_id"], "source_id": c["source_id"], "cluster": c["cluster"]} for c in chunks], f, sort_keys=True)
        print("chunks done:", len(chunks), "in", round(time.time()-t0, 1), "s", flush=True)

    manifest = {"index_id": "mathatlas_local_index_v1_0", "model": "BAAI/bge-m3",
                "model_rev": "5617a9f61b028005a4858fdac845db406aefb181",
                "maxlen": MAXLEN, "pooling": "cls_l2", "batch": BATCH, "threads": THREADS,
                "built_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    files = {}
    for p in sorted(INDEX.rglob("*")):
        if p.is_file() and p.parent != PART:
            files[str(p.relative_to(INDEX))] = hashlib.sha256(p.read_bytes()).hexdigest()
    manifest["files"] = files
    with open(INDEX / "manifest.json", "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, sort_keys=True)
    print(json.dumps(manifest, indent=2))

if __name__ == "__main__":
    main()
