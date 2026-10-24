"""Behavioral regression tests for revision eligibility, never mathematical proof tests."""
import contextlib
import copy
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest

SOURCE = Path(__file__).resolve().parents[1] / 'claim_acceptance.py'
SPEC = importlib.util.spec_from_file_location('claim_acceptance', SOURCE)
GATE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(GATE)


class AcceptanceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.pins = {}
        for name in ('proof', 'review', 'prerequisite'):
            p = self.root / (name + '.txt')
            p.write_text('Software-only fixture: ' + name, encoding='utf-8')
            self.pins[name] = {'path': str(p), 'sha256': GATE.digest(p)}
        statement = {key: 'Explicit software fixture: ' + key for key in GATE.STATEMENT_FIELDS}
        statement_sha = hashlib.sha256(json.dumps(statement, sort_keys=True, ensure_ascii=False,
                                                  separators=(',', ':')).encode()).hexdigest()
        self.packet = {
            'schema': 'arl-claim-acceptance-v1', 'claim_id': 'test-claim',
            'producer': 'instance-one', 'reviewer': 'instance-two', 'statement': statement,
            'profiles': [], 'pins': self.pins, 'final_sources': ['proof', 'prerequisite'],
            'review_pin': 'review', 'review': {
                'result': 'ACCEPT_SCOPED', 'entry_id': 'a' * 24, 'entry_sha256': 'b' * 64,
                'reviewed_statement_sha256': statement_sha,
                'reviewed_sources': {k: self.pins[k]['sha256'] for k in ('proof', 'prerequisite')},
                'findings': [], 'checks': {k: self.check() for k in GATE.PROFILES['base']}},
            'dependencies': [{'claim_id': 'previous-claim', 'status': 'ACCEPTED_SCOPED',
                              'scope': 'Only the fixture prerequisite', 'pin': 'prerequisite'}],
            'impact': {'reconciled': True, 'consumers': ['fixture consumer'],
                       'residual': 'Software fixture; no scientific target is closed.'}}

    @staticmethod
    def check():
        return {'result': 'PASS', 'argument_locator': 'Fixture derivation/control paragraph',
                'evidence': ['proof', 'review']}

    def assertBlocked(self):
        result = GATE.validate(self.packet)
        self.assertEqual(result['status'], 'BLOCKED', result)
        self.assertEqual(result['mathematical_acceptance'], 'NOT_DECIDED')

    def test_complete_packet_is_eligible_without_claiming_truth(self):
        result = GATE.validate(self.packet)
        self.assertEqual(result['status'], 'ELIGIBLE_FOR_INTEGRATION')
        self.assertEqual(result['mathematical_acceptance'], 'NOT_DECIDED')

    def test_changed_proof_bytes_block(self):
        Path(self.pins['proof']['path']).write_text('new unrevised proof', encoding='utf-8')
        self.assertBlocked()

    def test_refreshed_source_pin_does_not_refresh_review(self):
        self.pins['proof']['sha256'] = '0' * 64
        self.assertBlocked()

    def test_changed_quantifier_without_new_review_blocks(self):
        self.packet['statement']['quantifiers'] = 'Every volume rather than one finite volume'
        self.assertBlocked()

    def test_missing_structured_statement_review_binding_blocks(self):
        del self.packet['review']['reviewed_statement_sha256']
        self.assertBlocked()

    def test_same_file_under_review_alias_blocks(self):
        self.pins['review'] = copy.deepcopy(self.pins['proof'])
        self.assertBlocked()

    def test_review_copy_of_proof_under_new_path_blocks(self):
        p = Path(self.pins['review']['path'])
        p.write_bytes(Path(self.pins['proof']['path']).read_bytes())
        self.pins['review']['sha256'] = GATE.digest(p)
        self.assertBlocked()

    def test_prerequisite_must_be_in_final_review(self):
        self.packet['final_sources'].remove('prerequisite')
        del self.packet['review']['reviewed_sources']['prerequisite']
        self.assertBlocked()

    def test_direct_self_dependency_blocks(self):
        self.packet['dependencies'][0]['claim_id'] = self.packet['claim_id']
        self.assertBlocked()

    def test_candidate_dependency_blocks(self):
        self.packet['dependencies'][0]['status'] = 'CANDIDATE'
        self.assertBlocked()

    def test_same_agent_blocks(self):
        self.packet['reviewer'] = self.packet['producer']
        self.assertBlocked()

    def test_review_open_blocks(self):
        self.packet['review']['result'] = 'OPEN'
        self.assertBlocked()

    def test_unresolved_major_blocks_despite_accept_heading(self):
        self.packet['review']['findings'] = [dict(severity='MAJOR', resolved=False,
            correctness_or_scope=True, reason='Missing tail witnesses')]
        self.assertBlocked()

    def test_minor_correctness_defect_also_blocks(self):
        self.packet['review']['findings'] = [dict(severity='MINOR', resolved=False,
            correctness_or_scope=True, reason='Bound has the wrong normalization')]
        self.assertBlocked()

    def test_reasoned_editorial_note_can_remain(self):
        self.packet['review']['findings'] = [dict(severity='NOTE', resolved=False,
            correctness_or_scope=False, reason='Editorial preference only')]
        self.assertEqual(GATE.validate(self.packet)['status'], 'ELIGIBLE_FOR_INTEGRATION')

    def test_all_profiles_require_decisive_checks(self):
        for profile in GATE.PROFILES:
            if profile == 'base':
                continue
            with self.subTest(profile=profile):
                p = copy.deepcopy(self.packet)
                p['profiles'] = [profile]
                result = GATE.validate(p)
                self.assertEqual(result['status'], 'BLOCKED')
                self.assertTrue(any('missing required checks' in e for e in result['errors']))

    def test_complete_classification_includes_value_and_fibre_checks(self):
        self.packet['profiles'] = ['classification']
        for profile in ('classification', 'optimization'):
            self.packet['review']['checks'].update({k: self.check() for k in GATE.PROFILES[profile]})
        self.assertEqual(GATE.validate(self.packet)['status'], 'ELIGIBLE_FOR_INTEGRATION')
        del self.packet['review']['checks']['attainment']
        self.assertBlocked()

    def test_missing_derivation_locator_blocks(self):
        self.packet['review']['checks']['decisive_implication']['argument_locator'] = ''
        self.assertBlocked()

    def test_inapplicability_without_reason_blocks(self):
        self.packet['review']['checks']['boundary_control']['result'] = 'NOT_APPLICABLE'
        self.assertBlocked()

    def test_unreconciled_consumers_block(self):
        self.packet['impact']['reconciled'] = False
        self.assertBlocked()

    def test_unknown_profile_blocks(self):
        self.packet['profiles'] = ['anything-goes']
        self.assertBlocked()

    def test_cli_malformed_inputs_return_blocked(self):
        for value in ([], None, {'profiles': [[]]}, {'review': {'findings': [{'severity': []}]}}):
            with self.subTest(value=value):
                p = self.root / 'malformed.json'
                p.write_text(json.dumps(value), encoding='utf-8')
                out = io.StringIO()
                with contextlib.redirect_stdout(out):
                    code = GATE.main(['--packet', str(p)])
                self.assertEqual(code, 2)
                self.assertEqual(json.loads(out.getvalue())['status'], 'BLOCKED')


if __name__ == '__main__':
    unittest.main()
