"""Institution separation tests, no roster, benchmark, model or network access."""
import copy
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from run_generation_v1_1 import read_domains, router_prompt

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("profile_contract", ROOT / "pipelines/mathatlas_institution_profile_candidate_v0_1/validator.py")
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


class InstitutionTests(unittest.TestCase):
    def test_profiles_are_valid_distinct_and_non_authorizing(self):
        ids = []
        for relative in ("nuu/profile_v0_1.empty.json", "sustech/profile_v0_1.empty.json",
                         "synthetic_university/profile_v0_1.fixture.json"):
            raw = (ROOT / "institutions" / relative).read_bytes()
            validator.validate_bytes(raw)
            profile = json.loads(raw)
            ids.append(profile["institution_id"])
            self.assertFalse(any(profile["authority_effects"].values()))
            self.assertFalse(profile["acceptance"]["accepted"])
        self.assertEqual(len(set(ids)), 3)

    def test_sustech_has_no_inherited_nuu_facts_or_domains(self):
        profile = json.loads((ROOT / "institutions/sustech/profile_v0_1.empty.json").read_bytes())
        self.assertEqual(profile["ancestor_bindings"], [])
        self.assertEqual(profile["ordered_domain_taxonomy_bindings"], [])
        self.assertTrue(all(value is None for value in profile["facts"].values()))
        changed = copy.deepcopy(profile)
        changed["facts"]["gpu_id"] = "invented"
        with self.assertRaises(ValueError):
            validator.validate_profile(changed)

    def test_taxonomy_projection_is_replaceable_not_person_driven(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "taxonomy.json"
            projections = []
            for institution in ("one", "two"):
                path.write_text(json.dumps({"institution_id": institution, "person": "NOT_FOR_ROUTING",
                    "parents": [{"parent_id": "pack.synthetic_domain", "description": "Synthetic mathematics",
                                 "source_topics": ["synthetic topic"]}]}), encoding="utf-8")
                projections.append(read_domains(path))
            self.assertEqual(projections[0], projections[1])
            self.assertNotIn("NOT_FOR_ROUTING", router_prompt("question", projections[0]))
            path.write_text('{"parents":[]}', encoding="utf-8")
            with self.assertRaises(ValueError):
                read_domains(path)


if __name__ == "__main__":
    unittest.main()
