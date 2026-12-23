import unittest
import json
from pathlib import Path
import public_study

class PublicStudyTests(unittest.TestCase):
    def test_case_invariants(self):
        r=public_study.run()
        self.assertEqual(r["central_expenditure_be"],"4016002.53")
        self.assertEqual(r["central_expenditure_re"],"4119301.32")
        self.assertEqual(r["net_revision_crore"],"103298.79")
    def test_published_output_reproducible(self):
        expected=json.loads(Path(__file__).with_name("public_results.json").read_text())
        self.assertEqual(public_study.run(),expected)

if __name__ == "__main__":
    unittest.main()
