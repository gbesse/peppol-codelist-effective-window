import unittest
from peppol_codelist_effective_window import run
fixture = {'as_of': '2026-12-13', 'published': '2026-11-23', 'mandatory_from': '2027-02-22'}
class DomainTests(unittest.TestCase):
    def test_domain_result(self):
        self.assertEqual(run(fixture), {'phase': 'published_transition', 'days_until_mandatory': 71})
    def test_boundary(self):
        self.assertEqual(run({'as_of': '2027-02-22', 'published': '2026-11-23', 'mandatory_from': '2027-02-22'}), {'phase': 'mandatory_window', 'days_until_mandatory': 0})
