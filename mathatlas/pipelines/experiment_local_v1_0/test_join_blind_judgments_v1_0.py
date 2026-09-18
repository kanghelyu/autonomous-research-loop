"""Synthetic local join regressions. No model, credential or network access."""
from argparse import Namespace
from contextlib import redirect_stdout
import hashlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import join_blind_judgments_v1_0 as joiner
import safe_judge_v1_0 as judge
from blind_packet_v1_0 import build_blind_packet, text_sha256
from rerank_core_v1_1 import atomic_json, canonical, digest


def score(correctness):
    return {"correctness": correctness, "completeness": 2, "abstain": False}


def fixture(root, models=("synthetic-judge-A", "synthetic-judge-B")):
    tasks = [{"task_id": "t" + str(i), "question": "Synthetic public question " + str(i)} for i in range(8)]
    answers = [{"run_id": "r" + str(i), "task_id": "t" + str(i), "model": "generator",
                "arm": "K0" if i % 2 else "K2D", "answer": "synthetic answer"} for i in range(8)]
    answers[5]["answer"] = ""
    answers[6].update(gen_failed=True, answer="")
    authorizations = {a["run_id"]: {"external_allowed": True,
                      "question_sha256": text_sha256(tasks[i]["question"]),
                      "answer_sha256": text_sha256(a["answer"])} for i, a in enumerate(answers[:7])}
    public, private = root / "public", root / "private"
    build_blind_packet(tasks, answers, authorizations, public_dir=public, private_dir=private)
    pair = [
        [score(3), score(2), score(3), score(4), score(3)],
        [score(4), score(1), score(2), {"correctness": None, "completeness": None, "abstain": True}, {"bad": "format"}],
    ]
    dirs = [root / "judge0", root / "judge1"]
    for index, directory in enumerate(dirs):
        def transport(endpoint, raw, headers, timeout, index=index):
            data = json.loads(json.loads(raw)["messages"][1]["content"])
            i = int(data["question"].rsplit(" ", 1)[1])
            return {"message": {"content": json.dumps(pair[index][i])}}
        args = Namespace(packet_dir=public, output_dir=directory, endpoint="http://127.0.0.1:11434/api/chat",
                         lane="local", model=models[index], max_tokens=300, timeout=10,
                         max_new_rows=99, send=True)
        with redirect_stdout(io.StringIO()), patch("socket.socket", side_effect=AssertionError("network forbidden")):
            judge.execute(args, transport=transport)
    return public, private, dirs


class JoinTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.public, self.private, self.judges = fixture(self.root)
        self.output = self.root / "joined"

    def run_join(self):
        with patch("socket.socket", side_effect=AssertionError("network forbidden")):
            return joiner.join_blind_judgments(self.public, self.private, self.judges, self.output)

    def record_path(self, number=0, judge_index=0):
        packets = [json.loads(l) for l in (self.public / "packets.jsonl").read_text("utf-8").splitlines()]
        row = next(p for p in packets if p["question"].endswith(" " + str(number)))
        return self.judges[judge_index] / (digest(row["blind_id"])[:24] + ".json")

    def fail_before_mapping(self):
        with patch.object(joiner, "_load_mapping", side_effect=AssertionError("private read before judge validation")) as read:
            with self.assertRaises((ValueError, FileNotFoundError)):
                self.run_join()
            read.assert_not_called()
        self.assertFalse(self.output.exists())

    def test_consensus_states_original_scores_and_all_denominators(self):
        summary = self.run_join()
        self.assertEqual(summary["data_scope"], "LOCAL_PRIVATE")
        self.assertEqual(summary["n_records"], 8)
        self.assertEqual(summary["n_outbound_records"], 5)
        self.assertEqual(summary["n_consensus_evaluable"], 2)
        self.assertEqual(summary["n_consensus_supported"], 1)
        self.assertEqual(summary["counts"], {"CONSENSUS_PASS": 1, "CONSENSUS_FAIL": 1,
            "DISAGREEMENT": 1, "JUDGE_ABSTAIN": 1, "JUDGE_OUTPUT_FAILED": 1, "NOT_OUTBOUND": 3})
        raw = (self.output / "joined.jsonl").read_bytes()
        self.assertEqual(summary["records_sha256"], hashlib.sha256(raw).hexdigest())
        rows = {r["run_id"]: r for r in map(json.loads, raw.splitlines())}
        self.assertIs(rows["r0"]["consensus_supported"], True)
        self.assertIs(rows["r1"]["consensus_supported"], False)
        for i in range(2, 8):
            self.assertIsNone(rows["r" + str(i)]["consensus_supported"])
        self.assertEqual(rows["r0"]["judgments"][0]["judgment"], score(3))
        self.assertEqual(rows["r0"]["judgments"][1]["judgment"], score(4))
        self.assertEqual(rows["r5"]["disposition"], "not_outbound_empty_answer")
        self.assertEqual(rows["r6"]["disposition"], "not_outbound_generation_failed")
        self.assertEqual(rows["r7"]["disposition"], "not_outbound_unauthorized")
        self.assertEqual(summary["protocol"]["correctness_pass_threshold"], 3)
        self.assertFalse(summary["protocol"]["goal_evidence"])
        self.assertNotIn(b'"verified"', raw)
        self.assertNotIn(b"synthetic answer", raw)

    def test_missing_seal_prevents_private_reads(self):
        (self.judges[1] / "seal.json").unlink()
        self.fail_before_mapping()

    def test_partial_summary_prevents_private_reads(self):
        path = self.judges[1] / "summary.json"
        changed = json.loads(path.read_bytes())
        changed["status"] = "PARTIAL"
        atomic_json(path, changed)
        self.fail_before_mapping()

    def test_pending_record_prevents_private_reads(self):
        path = self.record_path()
        changed = json.loads(path.read_bytes())
        changed.update(status="PENDING", attempts=[])
        del changed["judgment"]
        atomic_json(path, changed)
        self.fail_before_mapping()

    def test_wrong_request_hash_prevents_private_reads(self):
        path = self.record_path()
        changed = json.loads(path.read_bytes())
        changed["request_sha256"] = "0" * 64
        atomic_json(path, changed)
        self.fail_before_mapping()

    def test_changed_judgment_without_new_seal_prevents_private_reads(self):
        path = self.record_path()
        changed = json.loads(path.read_bytes())
        changed["judgment"]["correctness"] = 0
        atomic_json(path, changed)
        self.fail_before_mapping()

    def test_unexpected_record_set_prevents_private_reads(self):
        atomic_json(self.judges[1] / "unexpected.json", {"status": "SCORED"})
        self.fail_before_mapping()

    def test_mismatched_packet_config_prevents_private_reads(self):
        path = self.judges[1] / "config.json"
        changed = json.loads(path.read_bytes())
        changed["packet_manifest"]["package_id"] = "another-package"
        atomic_json(path, changed)
        self.fail_before_mapping()

    def test_duplicate_judge_model_prevents_private_reads(self):
        other = self.root / "duplicate"
        other.mkdir()
        self.public, self.private, self.judges = fixture(other, models=("same", "same"))
        self.fail_before_mapping()

    def test_mapping_hash_mismatch_creates_no_output(self):
        path = self.private / "mapping.jsonl"
        path.write_bytes(path.read_bytes() + b"\n")
        with self.assertRaisesRegex(ValueError, "mapping hash"):
            self.run_join()
        self.assertFalse(self.output.exists())

    def mutate_mapping(self, update):
        path = self.private / "mapping.jsonl"
        rows = [json.loads(l) for l in path.read_bytes().splitlines()]
        update(rows)
        raw = b"".join(canonical(r) for r in rows)
        path.write_bytes(raw)
        manifest_path = self.private / "manifest.json"
        manifest = json.loads(manifest_path.read_bytes())
        manifest["mapping_sha256"] = hashlib.sha256(raw).hexdigest()
        atomic_json(manifest_path, manifest)

    def test_mapping_outbound_set_mismatch_rejected(self):
        def update(rows):
            row = next(r for r in rows if r["disposition"] == "outbound_authorized")
            row.update(disposition="not_outbound_unauthorized", external_allowed=False)
        self.mutate_mapping(update)
        with self.assertRaisesRegex(ValueError, "outbound ID set"):
            self.run_join()
        self.assertFalse(self.output.exists())

    def test_mapping_exact_text_binding_rejected(self):
        def update(rows):
            next(r for r in rows if r["disposition"] == "outbound_authorized")["answer_sha256"] = "0" * 64
        self.mutate_mapping(update)
        with self.assertRaisesRegex(ValueError, "public text"):
            self.run_join()
        self.assertFalse(self.output.exists())

    def test_private_public_manifest_reference_mismatch(self):
        path = self.private / "manifest.json"
        manifest = json.loads(path.read_bytes())
        manifest["public_manifest_sha256"] = "0" * 64
        atomic_json(path, manifest)
        with self.assertRaisesRegex(ValueError, "manifest binding"):
            self.run_join()
        self.assertFalse(self.output.exists())

    def test_create_new_output_only(self):
        self.run_join()
        original = (self.output / "joined.jsonl").read_bytes()
        with self.assertRaises(FileExistsError):
            self.run_join()
        self.assertEqual((self.output / "joined.jsonl").read_bytes(), original)

    def test_exactly_two_disjoint_judge_directories(self):
        for dirs in (self.judges[:1], self.judges * 2, [self.judges[0], self.judges[0]]):
            with self.subTest(dirs=dirs), self.assertRaises(ValueError):
                joiner.join_blind_judgments(self.public, self.private, dirs, self.output)


if __name__ == "__main__":
    unittest.main()
