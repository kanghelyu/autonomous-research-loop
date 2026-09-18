"""Read-only same-pool comparison; requires a completed rerank run, no inference."""
import argparse
from collections import Counter
import json
from pathlib import Path
import statistics
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rerank_core_v1_1 import digest, file_digest, metrics, validate_cached


def compare(rows, completed):
    qids = [r["qid"] for r in rows]
    if not rows or len(set(qids)) != len(qids) or set(completed) != set(qids):
        raise ValueError("complete unique query coverage required")
    groups = {}
    for subset in ("ALL", "tasks", "synth"):
        selected = [r for r in rows if subset == "ALL" or r["src"] == subset]
        if not selected:
            continue
        dense = [metrics(r["candidates"][:8], r["rel"]) for r in selected]
        rerank = [metrics(completed[r["qid"]]["ranked"], r["rel"]) for r in selected]
        groups[subset] = {"n": len(selected), "dense": {}, "rerank": {}, "delta": {}}
        for key in ("ndcg", "recall", "mrr"):
            for name, values in (("dense", dense), ("rerank", rerank)):
                groups[subset][name][key] = statistics.mean(v[key] for v in values)
            groups[subset]["delta"][key] = statistics.mean(b[key] - a[key] for a, b in zip(dense, rerank))
    times = sorted(c["wall_ms"] for c in completed.values())
    attempts = [a for c in completed.values() for a in c["attempts"]]
    token_fields = ("prompt_eval_count", "eval_count")
    return {"subsets": groups, "parse_fallbacks": sum(c["fallback"] for c in completed.values()),
            "attempt_count": len(attempts), "attempt_statuses": dict(Counter(a["status"] for a in attempts)),
            "finish_reasons": dict(Counter(str(a["metadata"].get("done_reason", a["metadata"].get("finish_reason"))) for a in attempts)),
            "tokens": {k: {"observed_attempts": sum(type(a["metadata"].get(k)) is int for a in attempts),
                           "observed_sum": sum(a["metadata"][k] for a in attempts if type(a["metadata"].get(k)) is int)} for k in token_fields},
            "rerank_wall_ms": {"sum": sum(times), "median": statistics.median(times),
                               "p95_nearest_rank": times[(95 * len(times) + 99) // 100 - 1]},
            "scope": "DEVELOPMENT_RETRIEVAL_ONLY", "goal_evidence": False,
            "latency_scope": "completed-row reranking including parse retries; excludes pool building and end-to-end answer generation"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", type=Path, required=True)
    parser.add_argument("--model", required=True)
    args = parser.parse_args()
    directory = args.run_dir / "models" / digest(args.model)[:16]
    pools = json.loads((args.run_dir / "pools.json").read_text(encoding="utf-8"))
    spec = json.loads((directory / "config.json").read_text(encoding="utf-8"))
    summary = json.loads((directory / "summary.json").read_text(encoding="utf-8"))
    if (summary["status"] != "COMPLETE" or summary["n_completed"] != len(pools["rows"])
            or summary["spec_id"] != digest(spec) or spec["pool_id"] != digest(pools["rows"])
            or spec["model"] != args.model):
        raise ValueError("incomplete or mismatched run")
    completed, hashes = {}, {}
    for row in pools["rows"]:
        path = directory / (digest(row["qid"]) + ".json")
        record = json.loads(path.read_text(encoding="utf-8"))
        # Request-to-prompt binding is checked by the runner's zero-call resume.
        validate_cached(record, record["request_id"], row["candidates"])
        if record["model"] != args.model or record["qid"] != row["qid"]:
            raise ValueError("row identity mismatch")
        completed[row["qid"]], hashes[row["qid"]] = record, file_digest(path)
    result = compare(pools["rows"], completed)
    result.update(model=args.model, pool_id=pools["pool_id"], spec_id=summary["spec_id"],
                  row_files_digest=digest(hashes), analyzer_sha256=file_digest(Path(__file__)))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
