"""Read-only engineering summary of a fully sealed development generation run."""
import argparse
from collections import Counter
import json
from pathlib import Path
import statistics
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from generation_to_blind_v1_0 import load_generation
from safe_judge_v1_0 import strict_json


def summarize(run_dir, tasks_file):
    _, _, binding = load_generation(run_dir, tasks_file)
    rows = [strict_json(path.read_bytes()) for path in sorted((Path(run_dir) / "checkpoints").glob("*.json"))]
    samples = []
    for row in rows:
        attempt = row["attempts"][-1]
        result = row["generation"]
        samples.append({"sample_id": row["sample_id"], **row["control"], "status": row["status"],
                        "attempt_count": len(row["attempts"]), "finish_reason": result["finish_reason"],
                        "prompt_tokens": result["prompt_tokens"], "completion_tokens": result["completion_tokens"],
                        "routing": attempt["trace"]["routing"], "reranking": attempt["trace"]["reranking"],
                        "timings_final_attempt": attempt["timings"],
                        "all_attempts_wall_ms": (sum(a["timings"]["request_end_to_end_ms"] for a in row["attempts"])
                                                 if all(a["timings"].get("request_end_to_end_ms") is not None
                                                        for a in row["attempts"]) else None),
                        "component_call_count": sum(len(a["component_calls"]) for a in row["attempts"]),
                        "component_call_wall_ms": sum(c["wall_ms"] for a in row["attempts"] for c in a["component_calls"]),
                        "observed_component_completion_tokens": sum(c["completion_tokens"] for a in row["attempts"]
                                                                     for c in a["component_calls"] if c.get("completion_tokens") is not None),
                        "component_token_observed_calls": sum(c.get("completion_tokens") is not None
                                                              for a in row["attempts"] for c in a["component_calls"])})
    observed_wall = [row["all_attempts_wall_ms"] for row in samples if row["all_attempts_wall_ms"] is not None]
    return {"schema": "mathatlas.generation_engineering_summary.v1", "data_scope": "LOCAL_PRIVATE",
            "generation_binding": binding, "n_samples": len(samples),
            "counts": dict(Counter(row["status"] for row in samples)),
            "request_wall_observed_rows": len(observed_wall),
            "request_wall_ms_median_observed": statistics.median(observed_wall) if observed_wall else None,
            "request_wall_ms_sum_observed": sum(observed_wall), "samples": samples,
            "goal_evidence": False, "mathematical_scoring_performed": False,
            "limits": ["DEVELOPMENT only", "no answer quality estimate", "not TTVC or isolated hardware benchmark",
                       "missing interrupted-stage timing remains null; component receipts preserve observed calls"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", type=Path, required=True)
    parser.add_argument("--tasks", type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(summarize(args.run_dir, args.tasks), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
