"""Recompute archived ladder scores; write a separate, exploratory report."""
import argparse
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from analysis_core_v1_1 import join_scores, paired_cluster_interval, describe_interval


def load_rows(path):
    with path.open(encoding="utf-8") as stream:
        return [json.loads(line) for line in stream if line.strip()]


def analyze(root, d1_scores=None):
    private = root / "benchmark_private"
    out = private / "outputs_v2_0"
    paths = [private / "tasks_hidden_v1_0/tasks.jsonl", out / "k0/answers.jsonl",
             out / "retrieval/answers.jsonl", d1_scores or out / "d1_scores.jsonl", out / "d2_scores_api.jsonl"]
    # Project only task metadata. Neither question nor gold is written to reports.
    tasks = [{"task_id": r["task_id"], "tier": r["task_tier"],
              "contamination_family_id": r["contamination_family_id"]}
             for r in load_rows(paths[0])]
    answers = load_rows(paths[1]) + load_rows(paths[2])
    scores = load_rows(paths[3]) + load_rows(paths[4])
    # Explicit recovery of an unpersisted terminal empty answer, not a new judge.
    scored = {s["run_id"] for s in scores}
    recovered = []
    for answer in answers:
        if answer["run_id"] not in scored and not (answer.get("answer") or "").strip():
            recovered.append(answer["run_id"])
            scores.append({"run_id": answer["run_id"], "verified": False,
                           "detail": {"empty_answer_recovery": True}})
    task_map, groups = join_scores(tasks, answers, scores)
    families = {tid: t["contamination_family_id"] for tid, t in task_map.items()}
    report = {"analysis": "ladder_v2_1_reanalysis", "status": "EXPLORATORY_ONLY",
              "minimum_goal_demonstrated": False, "seed": 20260903, "draws": 10000,
              "estimand": "equal_task_weight_cluster_resampled_ratio",
              "network_evidence": "LOCAL_DEV_NO_WEB_NOT_VERIFIED_E0",
              "quality_source": "historical_D1_and_API_D2_scores_not_rescored" if d1_scores is None else "posthoc_D1_sensitivity_and_historical_API_D2",
              "intervals_multiplicity_adjusted": False,
              "limitations": ["selection_set_reused", "runtime_changed_during_generation",
                              "D2_same_model_family_reviewers", "D2_gold_egress_path_in_old_scorer",
                              "no_verified_OS_egress_receipt", "no_fresh_confirmatory_split"],
              "input_sha256": {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
              "code_sha256": {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (Path(__file__), Path(__file__).with_name("analysis_core_v1_1.py"))},
              "n_answers": len(answers), "generation_failures": sum(bool(a.get("gen_failed")) for a in answers),
              "empty_answers": sum(not (a.get("answer") or "").strip() for a in answers),
              "judge_failures": sum(bool(s.get("detail", {}).get("judge_failed")) for s in scores),
              "recovered_missing_empty_answer_scores": recovered,
              "original_score_rows": len(scores) - len(recovered),
              "rates": {}, "delta_deploy": {}, "cross_model_descriptive": []}
    for (model, arm), group in sorted(groups.items()):
        strata = {}
        for tier in ("ALL", "D1", "D2"):
            values = [v for tid, v in group.items() if tier == "ALL" or task_map[tid]["tier"] == tier]
            strata[tier] = {"n": len(values), "verified": sum(values), "rate": sum(values) / len(values)}
        report["rates"].setdefault(model, {})[arm] = strata
    for model in sorted(report["rates"]):
        result = paired_cluster_interval(groups[model, "K2D"], groups[model, "K0"], families)
        result["description"] = describe_interval(result)
        report["delta_deploy"][model] = result
    models = sorted(report["rates"])
    for model in models:
        for reference in models:
            if model == reference:
                continue
            result = paired_cluster_interval(groups[model, "K2D"], groups[reference, "K0"], families)
            result.update(model=model, reference=reference, description=describe_interval(result))
            report["cross_model_descriptive"].append(result)
    report["cross_model_comparison_count"] = len(report["cross_model_descriptive"])
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--output", type=Path)
    parser.add_argument("--d1-scores", type=Path)
    args = parser.parse_args()
    dest = args.output or args.root / "benchmark_private/outputs_v2_0/ladder_analysis_v2_1.json"
    report = analyze(args.root, args.d1_scores)
    with dest.open("x", encoding="utf-8") as stream:
        json.dump(report, stream, indent=2, sort_keys=True)
        stream.write("\n")
    print(json.dumps({"status": report["status"], "n": report["n_answers"], "delta": report["delta_deploy"]}))


if __name__ == "__main__":
    main()
