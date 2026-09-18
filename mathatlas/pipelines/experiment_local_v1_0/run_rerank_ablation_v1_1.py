"""Resumable development-set reranking with strict metrics and explicit lanes.

No API calls by default. Historical v1.0 files are never modified.
"""
import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rerank_core_v1_1 import (RunLock, atomic_json, build_prompt, canonical, digest,
                            file_digest, metrics, parse_ids, validate_cached)

API_MODELS = {"gpt-5.6-luna": 400, "deepseek-v4-flash": 400,
              "deepseek-v4-pro": 2000, "Qwen/QwQ-32B": 2000,
              "Qwen/Qwen2.5-VL-32B-Instruct": 400}
LOCAL_MODELS = {"qwen2.5:7b", "qwen2.5:14b", "gemma2:9b", "qwen2.5:32b"}


def jsonl(path):
    with path.open(encoding="utf-8") as stream:
        return [json.loads(line) for line in stream if line.strip()]


def inputs(root):
    return {"cards": root / "card_sources/experiment_local/snapshot_v1_0/cards.jsonl",
            "embeddings": root / "card_sources/experiment_local/index_v1_0/card_embeddings.npy",
            "index": root / "card_sources/experiment_local/index_v1_0/card_index.json",
            "tasks": root / "benchmark_private/tasks_hidden_v1_0/tasks.jsonl",
            "qrels": root / "benchmark_private/retrieval_eval_v1_0/tasks_qrels_v1_0.jsonl",
            "synth": root / "benchmark_private/retrieval_eval_v1_0/synth_queries_v1_0.jsonl"}


def materialize_pools(root, out, encoder_dir):
    import numpy as np
    paths = inputs(root)
    bindings = {key: file_digest(path) for key, path in paths.items()}
    encoder_files = sorted(p for p in encoder_dir.iterdir() if p.is_file())
    if not {"model.onnx", "tokenizer.json"}.issubset({p.name for p in encoder_files}):
        raise ValueError("encoder files missing")
    bindings["encoder"] = {p.name: file_digest(p) for p in encoder_files}
    bindings["pool_builder"] = file_digest(Path(__file__))
    bindings["embedding_code"] = file_digest(Path(__file__).with_name("embed_index_v1_0.py"))
    fingerprint = digest(bindings)
    cards = jsonl(paths["cards"])
    card_ids = [row["card_id"] for row in cards]
    index_ids = [row["card_id"] for row in json.loads(paths["index"].read_text(encoding="utf-8"))]
    if card_ids != index_ids or len(set(card_ids)) != len(card_ids):
        raise ValueError("card/index identity mismatch")
    pool_file = out / "pools.json"
    if pool_file.exists():
        pools = json.loads(pool_file.read_text(encoding="utf-8"))
        if pools["input_id"] != fingerprint or pools["pool_id"] != digest(pools["rows"]):
            raise ValueError("pool inputs changed; use new output directory")
        return pools, cards
    tasks = {row["task_id"]: row["question"] for row in jsonl(paths["tasks"])}
    rows = [{"qid": "task:" + r["task_id"], "query": tasks[r["task_id"]],
             "rel": r["relevant_ids"], "src": "tasks"}
            for r in jsonl(paths["qrels"]) if r["relevant_ids"]]
    rows.extend({"qid": "synth:" + str(i), "query": r["question"],
                 "rel": r["relevant_ids"], "src": "synth"}
                for i, r in enumerate(jsonl(paths["synth"])) if r["question"] and r["relevant_ids"])
    if len({r["qid"] for r in rows}) != len(rows):
        raise ValueError("duplicate query identity")
    if any(not set(r["rel"]).issubset(card_ids) for r in rows):
        raise ValueError("unknown qrel card")
    embeddings = np.load(paths["embeddings"], allow_pickle=False)
    if embeddings.ndim != 2 or len(embeddings) != len(cards) or not np.isfinite(embeddings).all():
        raise ValueError("invalid embeddings")
    import embed_index_v1_0 as encoder
    encoder.MODEL_DIR = encoder_dir
    for i, row in enumerate(rows):
        cache_id = digest({"inputs": fingerprint, "qid": row["qid"], "query": row["query"]})
        checkpoint = out / "pool_rows" / (cache_id + ".json")
        if checkpoint.exists():
            saved = json.loads(checkpoint.read_text(encoding="utf-8"))
            if saved["cache_id"] != cache_id:
                raise ValueError("pool row mismatch")
        else:
            start = time.perf_counter()
            vector = encoder.embed_once(row["query"])
            sims = embeddings @ vector
            order = np.argsort(-sims, kind="stable")[:20].tolist()
            saved = {"cache_id": cache_id, "candidates": [card_ids[j] for j in order],
                     "build_ms": (time.perf_counter() - start) * 1000}
            atomic_json(checkpoint, saved)
        if len(saved["candidates"]) != 20 or len(set(saved["candidates"])) != 20 or not set(saved["candidates"]).issubset(card_ids):
            raise ValueError("invalid pool row")
        row.update(candidates=saved["candidates"], pool_build_ms=saved["build_ms"])
        print(f"pool {i + 1}/{len(rows)}", flush=True)
    pools = {"input_id": fingerprint, "bindings": bindings, "rows": rows, "pool_id": digest(rows)}
    atomic_json(pool_file, pools)
    return pools, cards


def http_json(url, body=None, headers=None, timeout=300):
    # Explicit transport: local requests never inherit an external proxy.
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    request = urllib.request.Request(url, data=None if body is None else canonical(body),
                                    headers={"Content-Type": "application/json", **(headers or {})})
    with opener.open(request, timeout=timeout) as response:
        return json.loads(response.read().decode("utf-8"))


def request_ranking(model, prompt, args, spec):
    if spec["kind"] == "local":
        response = http_json(args.ollama + "/api/generate", {
            "model": model, "prompt": prompt, "stream": False, "format": "json",
            "keep_alive": "120s", "options": {"temperature": 0, "seed": 20260906, "num_predict": 256}}, timeout=args.timeout)
        raw = response.get("response") or ""
        metadata = {key: response.get(key) for key in ("model", "done_reason", "total_duration",
                    "load_duration", "prompt_eval_count", "eval_count", "eval_duration")}
    else:
        key = os.environ.get("MATHATLAS_API_KEY")
        if not key:
            raise RuntimeError("MATHATLAS_API_KEY is not configured")
        response = http_json(args.api_endpoint, {"model": model, "temperature": 0,
            "max_tokens": spec["max_tokens"], "messages": [{"role": "user", "content": prompt}]},
            headers={"Authorization": "Bearer " + key}, timeout=args.timeout)
        choice = response["choices"][0]
        # Hidden reasoning is not an answer and is neither parsed nor persisted.
        raw = choice["message"].get("content") or ""
        metadata = {"model": response.get("model"), "finish_reason": choice.get("finish_reason"), "usage": response.get("usage")}
    return raw, metadata


def summary(rows, completed):
    result = {"status": "COMPLETE" if len(completed) == len(rows) else "PARTIAL",
              "n_expected": len(rows), "n_completed": len(completed), "subsets": {}}
    for source in ("ALL", "tasks", "synth"):
        selected = [(r, completed[r["qid"]]) for r in rows if r["qid"] in completed and (source == "ALL" or r["src"] == source)]
        vals = [metrics(c["ranked"], r["rel"]) for r, c in selected]
        result["subsets"][source] = {"n": len(vals), "metrics": {k: sum(v[k] for v in vals) / len(vals) for k in ("recall", "mrr", "ndcg")} if vals else None}
    result["parse_fallbacks"] = sum(c["fallback"] for c in completed.values())
    result["rerank_wall_ms_total"] = sum(c["wall_ms"] for c in completed.values())
    result["goal_evidence"] = False
    return result


def execute(args):
    models = args.models.split(",")
    if len(set(models)) != len(models) or set(models) - (LOCAL_MODELS | set(API_MODELS)):
        raise ValueError("unknown or duplicate models")
    out = args.output_dir
    with RunLock(out):
        pools, cards = materialize_pools(args.root, out, args.encoder_dir)
        if args.pools_only:
            return
        texts = {c["card_id"]: c["statement"] for c in cards}
        local_tags = {}
        if set(models) & LOCAL_MODELS:
            local_tags = {m["name"]: m["digest"] for m in http_json(args.ollama + "/api/tags", timeout=10)["models"]}
        for model in models:
            if model in LOCAL_MODELS and model not in local_tags:
                raise RuntimeError("requested local model not installed")
            spec = {"model": model, "kind": "local" if model in LOCAL_MODELS else "api",
                    "model_digest": local_tags.get(model), "max_tokens": 256 if model in LOCAL_MODELS else API_MODELS[model],
                    "timeout": args.timeout, "attempts": 3, "pool_id": pools["pool_id"],
                    "core_sha256": file_digest(Path(__file__).with_name("rerank_core_v1_1.py")),
                    "runner_sha256": file_digest(Path(__file__)),
                    "endpoint": args.ollama if model in LOCAL_MODELS else args.api_endpoint}
            model_dir = out / "models" / digest(model)[:16]
            model_dir.mkdir(parents=True, exist_ok=True)
            spec_path = model_dir / "config.json"
            if spec_path.exists() and json.loads(spec_path.read_text(encoding="utf-8")) != spec:
                raise ValueError("run configuration changed; use new output directory")
            atomic_json(spec_path, spec)
            completed = {}
            new_rows = 0
            for row in pools["rows"]:
                prompt = build_prompt(row["query"], [texts[c] for c in row["candidates"]])
                request_id = digest({"spec": spec, "qid": row["qid"], "prompt": prompt})
                dest = model_dir / (digest(row["qid"]) + ".json")
                if dest.exists():
                    completed[row["qid"]] = validate_cached(json.loads(dest.read_text(encoding="utf-8")), request_id, row["candidates"])
                    continue
                if args.max_new_rows is not None and new_rows >= args.max_new_rows:
                    continue
                started = time.perf_counter()
                attempts, ids = [], None
                for attempt in range(3):
                    t0 = time.perf_counter()
                    try:
                        raw, metadata = request_ranking(model, prompt, args, spec)
                    except Exception as exc:
                        # Infrastructure errors are not relevance judgments or model failures.
                        atomic_json(model_dir / "interruption.json", {"qid": row["qid"], "request_id": request_id,
                            "error_type": type(exc).__name__, "http_status": getattr(exc, "code", None),
                            "attempt": attempt + 1, "pending": True})
                        raise RuntimeError("transport/availability interruption; row remains pending") from None
                    entry = {"attempt": attempt + 1, "wall_ms": (time.perf_counter() - t0) * 1000, "metadata": metadata}
                    try:
                        ids = parse_ids(raw)
                        entry["status"] = "PARSED"
                    except (ValueError, TypeError):
                        entry["status"] = "PARSE_FAILED"
                    attempts.append(entry)
                    if ids is not None:
                        break
                record = {"request_id": request_id, "model": model, "qid": row["qid"],
                          "ranked": [row["candidates"][i] for i in (ids if ids is not None else range(8))],
                          "fallback": ids is None, "attempts": attempts,
                          "wall_ms": (time.perf_counter() - started) * 1000}
                atomic_json(dest, record)
                completed[row["qid"]] = record
                new_rows += 1
                print(json.dumps({"model": model, "completed": len(completed), "new_rows": new_rows,
                                  "fallback": record["fallback"], "wall_ms": round(record["wall_ms"])}), flush=True)
            result = summary(pools["rows"], completed)
            result.update(model=model, pool_id=pools["pool_id"], spec_id=digest(spec),
                          lane="LOCAL_DEV_NO_WEB" if model in LOCAL_MODELS else "API_ASSISTED",
                          new_rows_this_invocation=new_rows)
            atomic_json(model_dir / "summary.json", result)
            print(json.dumps(result), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    root = Path(__file__).resolve().parents[2]
    parser.add_argument("--root", type=Path, default=root)
    parser.add_argument("--output-dir", type=Path, default=root / "benchmark_private/outputs_v2_0/rr11")
    parser.add_argument("--encoder-dir", type=Path, default=Path("D:/MA_RT/bge_m3_v1/model_snapshot/onnx"))
    parser.add_argument("--models", default="qwen2.5:7b")
    parser.add_argument("--ollama", default="http://127.0.0.1:11434")
    parser.add_argument("--api-endpoint", default="https://aihubmix.com/v1/chat/completions")
    parser.add_argument("--timeout", type=int, default=300)
    parser.add_argument("--max-new-rows", type=int)
    parser.add_argument("--pools-only", action="store_true")
    args = parser.parse_args()
    if args.timeout <= 0 or (args.max_new_rows is not None and args.max_new_rows < 0):
        parser.error("invalid bounds")
    if args.ollama.rstrip("/") not in ("http://127.0.0.1:11434", "http://localhost:11434"):
        parser.error("local lane requires loopback Ollama")
    execute(args)


if __name__ == "__main__":
    main()
