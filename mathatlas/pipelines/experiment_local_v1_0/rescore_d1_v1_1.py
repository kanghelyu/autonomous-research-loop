"""Local-only D1 scoring sensitivity analysis; preserve historical scores."""
import json
import argparse
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from d1_matcher_v1_1 import d1_match
from rerank_core_v1_1 import file_digest


def load(path):
    with path.open(encoding="utf-8") as stream:
        return [json.loads(line) for line in stream if line.strip()]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", choices=("v1_1", "v1_2"), default="v1_2")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[2]
    private = root / "benchmark_private"
    out = private / "outputs_v2_0"
    tasks = {row["task_id"]: row for row in load(private / "tasks_hidden_v1_0/tasks.jsonl")}
    old = {row["run_id"]: row["verified"] for row in load(out / "d1_scores.jsonl")}
    answers = load(out / "k0/answers.jsonl") + load(out / "retrieval/answers.jsonl")
    rows, changes = [], []
    for answer in answers:
        if answer["tier"] != "D1": continue
        value = False if answer.get("gen_failed") else d1_match(answer.get("answer") or "", tasks[answer["task_id"]]["gold"])
        record = {"run_id": answer["run_id"], "verified": bool(value)}
        rows.append(record)
        if old[record["run_id"]] != value:
            changes.append({**record, "previous_verified": old[record["run_id"]],
                            "model": answer["model"], "arm": answer["arm"],
                            "answer_format": tasks[answer["task_id"]]["gold"]["answer_format"]})
    if len({r["run_id"] for r in rows}) != len(rows) or {r["run_id"] for r in rows} != set(old):
        raise ValueError("D1 score coverage mismatch")
    report = {"status":"POST_HOC_SCORING_SENSITIVITY_NOT_CONFIRMATORY", "n":len(rows),
              "old_verified":sum(old.values()), "new_verified":sum(r["verified"] for r in rows),
              "changes":changes, "external_calls":0,
              "matcher_sha256":file_digest(Path(__file__).with_name("d1_matcher_v1_1.py")),
              "old_scores_sha256":file_digest(out / "d1_scores.jsonl")}
    with (out / ("d1_scores_" + args.version + ".jsonl")).open("x", encoding="utf-8") as stream:
        for row in rows: stream.write(json.dumps(row, sort_keys=True) + "\n")
    with (out / ("d1_rescore_audit_" + args.version + ".json")).open("x", encoding="utf-8") as stream:
        json.dump(report, stream, indent=2, sort_keys=True)
        stream.write("\n")
    print(json.dumps({k:v for k,v in report.items() if k != "changes"}))
    print("changed_rows", len(changes))


if __name__ == "__main__": main()
