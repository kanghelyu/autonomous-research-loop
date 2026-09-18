"""Local adapter from a sealed generation run to the default-deny blind builder.

This command creates files, never sends requests. Authorization remains an
explicit per-sample exact-text mapping; a seal is not authorization or truth.
"""
import argparse
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from blind_packet_v1_0 import build_blind_packet
from rerank_core_v1_1 import canonical, digest, file_digest
from run_generation_v1_1 import (TERMINAL, checked_output, generation_seal, load_checkpoint,
                                 load_tasks, project_answers, validate_config, validate_plan)
from safe_judge_v1_0 import strict_json


def load_generation(run_dir, tasks_file):
    run = checked_output(run_dir)
    if (run / "RUNNING.lock").exists():
        raise ValueError("generation writer lock exists; do not read for judging")
    tasks = load_tasks(tasks_file)
    spec = strict_json(checked_output(run / "config.json").read_bytes())
    if (spec.get("schema") != "mathatlas.local_generation_run.v1" or spec.get("lane") != "LOCAL_DEV_NO_WEB"
            or spec.get("api_generation_enabled") is not False or spec.get("confirmation_evidence") is not False
            or spec.get("tasks_sha256") != digest(tasks)):
        raise ValueError("generation/task binding mismatch")
    config = validate_config(spec["config"])
    for name, expected_hash in spec["code"].items():
        if Path(name).name != name or file_digest(Path(__file__).with_name(name)) != expected_hash:
            raise ValueError("generation validator/code version mismatch")
    spec_id = digest(spec)
    expected = {(t["task_id"], model, arm) for t in tasks for model in config["models"] for arm in config["arms"]}
    control = strict_json(checked_output(run / "control.json").read_bytes())
    plan = validate_plan(control, expected, spec_id, config["seed"])
    rows = [load_checkpoint(run, item, spec_id, config["max_attempts_total"]) for item in plan]
    if any(row is None or row["status"] not in TERMINAL for row in rows):
        raise ValueError("generation must be complete before creating judge packets")
    sealed = strict_json(checked_output(run / "seal.json").read_bytes())
    if sealed != generation_seal(spec_id, {row["sample_id"]: row for row in rows}):
        raise ValueError("generation seal mismatch")
    surface = strict_json(checked_output(run / "answers.json").read_bytes())
    if surface != {"schema": "mathatlas.answer_surface.v1", "records": project_answers(rows)}:
        raise ValueError("answer surface differs from sealed records")
    answers = [{"run_id": row["sample_id"], **{key: row["control"][key] for key in ("task_id", "model", "arm")},
                "answer": row["generation"]["answer"], "status": row["status"]} for row in rows]
    binding = {"schema": "mathatlas.generation_to_blind.v1", "generation_spec_id": spec_id,
               "generation_seal_sha256": file_digest(run / "seal.json"), "control_sha256": digest(control),
               "tasks_file_sha256": file_digest(tasks_file), "adapter_sha256": file_digest(__file__),
               "n_source_rows": len(rows), "confirmation_evidence": False}
    return tasks, answers, binding


def build_from_generation(run_dir, tasks_file, authorizations=None, *, public_dir, private_dir):
    for output in (public_dir, private_dir):
        checked_output(output, (run_dir, tasks_file))
    tasks, answers, binding = load_generation(run_dir, tasks_file)
    result = build_blind_packet(tasks, answers, authorizations, public_dir=public_dir, private_dir=private_dir)
    # Private provenance only; no run/control identity is added to the public pack.
    with (Path(private_dir) / "generation_binding.json").open("xb") as stream:
        stream.write(canonical(binding))
    return {**result, "generation_binding": binding}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", type=Path, required=True)
    parser.add_argument("--tasks", type=Path, required=True)
    parser.add_argument("--authorizations", type=Path)
    parser.add_argument("--public-dir", type=Path, required=True)
    parser.add_argument("--private-dir", type=Path, required=True)
    args = parser.parse_args()
    auth = strict_json(args.authorizations.read_bytes()) if args.authorizations else None
    result = build_from_generation(args.run_dir, args.tasks, auth,
                                   public_dir=args.public_dir, private_dir=args.private_dir)
    print(canonical(result).decode(), end="")


if __name__ == "__main__":
    main()
