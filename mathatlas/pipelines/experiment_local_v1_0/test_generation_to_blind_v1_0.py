"""Synthetic end-to-end generation -> sealed local join -> blind packet checks."""
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import generation_to_blind_v1_0 as bridge
from blind_packet_v1_0 import text_sha256
import test_generation_v1_1 as generation_tests


class BridgeTests(unittest.TestCase):
    def setUp(self):
        self.fx = generation_tests.GenerationTests()
        self.fx.setUp()
        self.addCleanup(self.fx.doCleanups)
        self.fx.execute(run=True, max_new_samples=5)
        self.tasks = self.fx.root / "tasks.jsonl"
        self.tasks.write_bytes(b"".join(bridge.canonical(row) for row in self.fx.tasks))
        self.public, self.private = self.fx.root / "public", self.fx.root / "private"

    def build(self, auth=None):
        return bridge.build_from_generation(self.fx.out, self.tasks, auth, public_dir=self.public, private_dir=self.private)

    def test_default_deny_retains_all_rows_locally(self):
        result = self.build()
        self.assertEqual(result["public_manifest"]["n_records"], 0)
        self.assertEqual(result["private_manifest"]["n_records"], 5)
        self.assertTrue((self.private / "generation_binding.json").is_file())

    def test_exact_authorized_projection_no_private_labels(self):
        tasks, answers, binding = bridge.load_generation(self.fx.out, self.tasks)
        question = tasks[0]["question"]
        auth = {row["run_id"]: {"external_allowed": True, "question_sha256": text_sha256(question),
                                "answer_sha256": text_sha256(row["answer"])} for row in answers}
        result = self.build(auth)
        self.assertEqual(result["public_manifest"]["n_records"], 5)
        raw = (self.public / "packets.jsonl").read_text(encoding="utf-8")
        self.assertNotIn("SECRET", raw)
        self.assertNotIn("fixture", raw)
        for line in raw.splitlines():
            self.assertEqual(set(json.loads(line)), {"blind_id", "question", "answer"})

    def test_changed_task_or_surface_rejected_before_writes(self):
        surface = self.fx.out / "answers.json"
        surface.write_bytes(b"{}")
        with self.assertRaisesRegex(ValueError, "answer surface"):
            self.build()
        self.assertFalse(self.public.exists())
        self.tasks.write_bytes(bridge.canonical({**self.fx.tasks[0], "question": "changed"}))
        with self.assertRaisesRegex(ValueError, "task binding"):
            self.build()

    def test_missing_seal_and_stale_authorization_rejected(self):
        _, answers, _ = bridge.load_generation(self.fx.out, self.tasks)
        auth = {answers[0]["run_id"]: {"external_allowed": True, "question_sha256": "0" * 64, "answer_sha256": "0" * 64}}
        with self.assertRaisesRegex(ValueError, "stale"):
            self.build(auth)
        self.assertFalse(self.public.exists())
        (self.fx.out / "seal.json").unlink()
        with self.assertRaises(FileNotFoundError):
            self.build()

    def test_truncated_answers_keep_denominator_but_are_not_sent(self):
        self.fx.out = self.fx.root / "truncated"
        self.fx.finish = "length"
        self.fx.execute(generation_tests.config(["K0"]), run=True, max_new_samples=1)
        _, answers, _ = bridge.load_generation(self.fx.out, self.tasks)
        row = answers[0]
        auth = {row["run_id"]: {"external_allowed": True,
                                "question_sha256": text_sha256(self.fx.tasks[0]["question"]),
                                "answer_sha256": text_sha256(row["answer"])}}
        result = self.build(auth)
        self.assertEqual(result["public_manifest"]["n_records"], 0)
        self.assertEqual(result["private_manifest"]["n_records"], 1)
        mapping = json.loads((self.private / "mapping.jsonl").read_bytes())
        self.assertEqual(mapping["source_status"], "truncated_output")


if __name__ == "__main__":
    unittest.main()
