"""Local-only unblinding after validating two complete, sealed judge packages.

No network, model or credential access. Consensus describes two reference-free
judging opinions, not mathematical truth. Unscored rows never become zero scores.
Inputs must remain immutable during this operation; local seals are not ACLs.
"""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import stat
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import safe_judge_v1_0 as judge
from rerank_core_v1_1 import canonical, digest, file_digest

THRESHOLD = 3
PROTOCOL = {
    "schema": "mathatlas.reference_free_consensus.v1",
    "correctness_pass_threshold": THRESHOLD,
    "binary_rule": "both SCORED; correctness >= 3 for each; agreement required",
    "completeness_rule": "retained separately, not a binary threshold",
    "unscored_rule": "consensus_supported=null; never implicitly incorrect",
    "status_precedence": ["NOT_OUTBOUND", "JUDGE_OUTPUT_FAILED", "JUDGE_ABSTAIN",
                          "DISAGREEMENT", "CONSENSUS_PASS", "CONSENSUS_FAIL"],
    "meaning": "two reference-free judge opinions without gold; not mathematical truth",
    "goal_evidence": False,
}


def _checked_path(value):
    path = Path(value).absolute()
    for part in (path, *path.parents):
        try:
            info = part.lstat()
        except FileNotFoundError:
            continue
        if (stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0)
                & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400)):
            raise ValueError("symlink/reparse input or output is unsupported")
    return path.resolve()


def _read(path):
    return judge.strict_json(_checked_path(path).read_bytes())


def _validate_judge(directory, manifest, packets):
    if (directory / "RUNNING.lock").exists():
        raise ValueError("judge results still locked")
    config = _read(directory / "config.json")
    fields = {"schema", "packet_manifest", "judge_model", "lane", "endpoint", "max_tokens",
              "timeout", "parse_attempts", "rubric_sha256", "code_sha256", "utility_sha256"}
    if (type(config) is not dict or set(config) != fields
            or config["schema"] != "mathatlas.safe_judge.v1"
            or digest(config["packet_manifest"]) != digest(manifest)
            or type(config["judge_model"]) is not str or not config["judge_model"].strip()
            or config["lane"] not in ("local", "api")
            or type(config["max_tokens"]) is not int or config["max_tokens"] <= 0
            or type(config["timeout"]) not in (int, float) or config["timeout"] <= 0
            or type(config["parse_attempts"]) is not int or config["parse_attempts"] != 3
            or config["rubric_sha256"] != hashlib.sha256(judge.RUBRIC.encode()).hexdigest()
            or config["code_sha256"] != file_digest(Path(judge.__file__))
            or config["utility_sha256"] != file_digest(Path(judge.__file__).with_name("rerank_core_v1_1.py"))):
        raise ValueError("judge config incompatible with this packet/protocol implementation")
    judge.validate_endpoint(config["endpoint"], config["lane"])
    spec_id = digest(config)
    expected_files = {"config.json", "summary.json", "seal.json"}
    records = {}
    for row in packets:
        item = {"blind_id": row["blind_id"], "request_sha256": digest(judge.make_request(
            row, config["judge_model"], config["lane"], config["max_tokens"]))}
        filename = digest(row["blind_id"])[:24] + ".json"
        if filename in expected_files:
            raise ValueError("judge record filename collision")
        expected_files.add(filename)
        record = judge.validate_record(_read(directory / filename), item, spec_id)
        if record["status"] == "PENDING":
            raise ValueError("pending judge row cannot be unblinded")
        records[row["blind_id"]] = record
    if {p.name for p in directory.glob("*.json")} != expected_files:
        raise ValueError("judge record file set does not match the packet")
    summary = _read(directory / "summary.json")
    if (type(summary) is not dict or summary.get("status") != "COMPLETE"
            or summary.get("spec_id") != spec_id
            or any(type(summary.get(k)) is not int or summary[k] != len(packets)
                   for k in ("n_expected", "n_completed"))
            or digest(summary.get("counts")) != digest(dict(Counter(r["status"] for r in records.values())))
            or summary.get("goal_evidence") is not False):
        raise ValueError("judge summary is incomplete or inconsistent")
    seal = _read(directory / "seal.json")
    if digest(seal) != digest(judge.seal_for(records, spec_id)):
        raise ValueError("judge result seal does not match validated records")
    return {"model": config["judge_model"], "spec_id": spec_id,
            "seal": seal, "records": records}


def _load_mapping(directory, public_dir, manifest, packets):
    """Called only after both complete judge packages have been validated."""
    private = _read(directory / "manifest.json")
    if (type(private) is not dict
            or private.get("schema") != "mathatlas.blind_packet.local_map.v1"
            or private.get("data_scope") != "LOCAL_PRIVATE"
            or private.get("package_id") != manifest["package_id"]
            or private.get("records_file") != "mapping.jsonl"
            or private.get("packets_sha256") != manifest["packets_sha256"]
            or private.get("public_manifest_sha256") != file_digest(public_dir / "manifest.json")
            or type(private.get("n_records")) is not int or private["n_records"] < 0
            or type(private.get("n_outbound_records")) is not int
            or private["n_outbound_records"] != len(packets)):
        raise ValueError("private mapping manifest binding mismatch")
    raw = _checked_path(directory / "mapping.jsonl").read_bytes()
    if hashlib.sha256(raw).hexdigest() != private.get("mapping_sha256"):
        raise ValueError("private mapping hash mismatch")
    rows = [judge.strict_json(line) for line in raw.splitlines() if line.strip()]
    if len(rows) != private["n_records"]:
        raise ValueError("private denominator count mismatch")
    fields = {"blind_id", "run_id", "task_id", "model", "arm", "status", "source_status",
              "disposition", "external_allowed", "question_sha256", "answer_sha256"}
    dispositions = {"outbound_authorized", "not_outbound_generation_failed", "not_outbound_empty_answer",
                    "not_outbound_status", "not_outbound_unauthorized"}
    seen_ids, seen_runs, outbound = set(), set(), set()
    packet_map = {p["blind_id"]: p for p in packets}
    for row in rows:
        if (type(row) is not dict or set(row) != fields
                or any(type(row[k]) is not str or not row[k].strip() for k in fields - {"external_allowed"})
                or type(row["external_allowed"]) is not bool
                or row["disposition"] not in dispositions
                or row["blind_id"] in seen_ids or row["run_id"] in seen_runs):
            raise ValueError("invalid/duplicate private mapping row")
        for key in ("question_sha256", "answer_sha256"):
            if len(row[key]) != 64 or any(c not in "0123456789abcdef" for c in row[key]):
                raise ValueError("invalid private content hash")
        seen_ids.add(row["blind_id"])
        seen_runs.add(row["run_id"])
        if row["disposition"] == "outbound_authorized":
            outbound.add(row["blind_id"])
            public = packet_map.get(row["blind_id"])
            if (public is None or not row["external_allowed"] or row["status"] != "ok"
                    or row["source_status"] not in ("ok", "success", "completed")
                    or any(hashlib.sha256(public[k].encode()).hexdigest() != row[k + "_sha256"]
                           for k in ("question", "answer"))):
                raise ValueError("outbound mapping is not bound to authorized public text")
    if outbound != set(packet_map):
        raise ValueError("mapping outbound ID set differs from complete judge packet")
    return private, rows


def _combine(mapping, judges):
    result = {k: mapping[k] for k in ("blind_id", "run_id", "task_id", "model", "arm",
                                      "source_status", "disposition", "external_allowed")}
    result.update(source_result_status=mapping["status"], consensus_supported=None, judgments=[])
    if mapping["disposition"] != "outbound_authorized":
        result["status"] = "NOT_OUTBOUND"
        return result
    for package in judges:
        record = package["records"][mapping["blind_id"]]
        result["judgments"].append({"judge_model": package["model"], "status": record["status"],
                                     "judgment": record.get("judgment")})
    statuses = {r["status"] for r in result["judgments"]}
    if "JUDGE_OUTPUT_FAILED" in statuses:
        result["status"] = "JUDGE_OUTPUT_FAILED"
    elif "ABSTAIN" in statuses:
        result["status"] = "JUDGE_ABSTAIN"
    else:
        decisions = [r["judgment"]["correctness"] >= THRESHOLD for r in result["judgments"]]
        if decisions[0] != decisions[1]:
            result["status"] = "DISAGREEMENT"
        else:
            result["consensus_supported"] = decisions[0]
            result["status"] = "CONSENSUS_PASS" if decisions[0] else "CONSENSUS_FAIL"
    return result


def _write_new(path, raw):
    with path.open("xb") as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())


def join_blind_judgments(packet_dir, private_dir, judge_dirs, output_dir):
    if len(judge_dirs) != 2:
        raise ValueError("exactly two judge packages are required")
    public = _checked_path(packet_dir)
    private = _checked_path(private_dir)
    directories = [_checked_path(p) for p in judge_dirs]
    output = _checked_path(output_dir)
    roots = [public, private, *directories, output]
    if any(a == b or a in b.parents or b in a.parents
           for i, a in enumerate(roots) for b in roots[i + 1:]):
        raise ValueError("all input/output trees must be disjoint")
    if output.exists():
        raise FileExistsError("summary output must be new")
    if not output.parent.is_dir():
        raise ValueError("summary parent must already exist")
    manifest, packets = judge.load_packet(public)
    packages = [_validate_judge(path, manifest, packets) for path in directories]
    if packages[0]["model"] == packages[1]["model"]:
        raise ValueError("judges must have two distinct model identifiers")
    # This is the first access to private mapping file contents.
    private_manifest, mapping = _load_mapping(private, public, manifest, packets)
    rows = [_combine(row, packages) for row in mapping]
    records_bytes = b"".join(canonical(row) for row in rows)
    summary = {
        "schema": "mathatlas.unblinded_judgment_summary.v1", "data_scope": "LOCAL_PRIVATE",
        "package_id": manifest["package_id"], "protocol": PROTOCOL,
        "n_records": len(rows), "n_outbound_records": len(packets),
        "n_consensus_evaluable": sum(type(r["consensus_supported"]) is bool for r in rows),
        "n_consensus_supported": sum(r["consensus_supported"] is True for r in rows),
        "counts": dict(Counter(r["status"] for r in rows)),
        "records_file": "joined.jsonl", "records_sha256": hashlib.sha256(records_bytes).hexdigest(),
        "judge_bindings": [{"judge_model": p["model"], "spec_id": p["spec_id"],
                            "seal_sha256": digest(p["seal"])} for p in packages],
        "public_manifest_sha256": file_digest(public / "manifest.json"),
        "private_manifest_sha256": file_digest(private / "manifest.json"),
        "mapping_sha256": private_manifest["mapping_sha256"],
        "join_code_sha256": file_digest(Path(__file__)),
        "limitations": ["not_math_truth", "no_gold_reference", "not_os_acl",
                        "two_names_do_not_prove_independent_training_or_providers",
                        "inputs_must_be_immutable_no_concurrent_filesystem_mutation"],
    }
    output.mkdir()
    _write_new(output / "joined.jsonl", records_bytes)
    _write_new(output / "manifest.json", canonical(summary))
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--packet-dir", type=Path, required=True)
    parser.add_argument("--private-dir", type=Path, required=True)
    parser.add_argument("--judge-dirs", type=Path, nargs=2, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    result = join_blind_judgments(args.packet_dir, args.private_dir, args.judge_dirs, args.output_dir)
    print(json.dumps({"data_scope": result["data_scope"], "n_records": result["n_records"],
                      "n_outbound_records": result["n_outbound_records"]}))


if __name__ == "__main__":
    main()
