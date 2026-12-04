import unittest
from scripts.benchmark import dataset, export, score, ROOT

class BenchmarkTests(unittest.TestCase):
    def setUp(self):
        self.inputs, self.labels = dataset()
    def oracle(self):
        # Test-only outputs: not LLM predictions.
        return [{"case_id": key, "verdict": val["verdict"], "issue_codes": val["issue_codes"][:], "evidence_ids": val["evidence_ids"][:], "retained_observation": None, "rationale": "test stub", "next_action": "test stub"} for key,val in self.labels.items()]
    def test_count(self):
        self.assertEqual(len(self.inputs), 12)
    def test_blind(self):
        self.assertNotIn("labels", export())
        self.assertTrue(all("verdict" not in c for c in export()["cases"]))
    def test_oracle(self):
        self.assertTrue(score(self.oracle())["demo_gate_pass"])
        self.assertFalse(score(self.oracle())["production_approved"])
    def test_false_approval(self):
        rows = self.oracle()
        rows[1]["verdict"] = "pass"
        self.assertEqual(score(rows)["false_approvals"], 1)
        self.assertFalse(score(rows)["demo_gate_pass"])
    def test_missing(self):
        self.assertFalse(score(self.oracle()[:-1])["demo_gate_pass"])
    def test_duplicate(self):
        rows = self.oracle()
        with self.assertRaises(ValueError):
            score(rows + [rows[0]])
    def test_evidence(self):
        rows = self.oracle()
        rows[0]["evidence_ids"] = ["invented"]
        self.assertFalse(score(rows)["demo_gate_pass"])
    def test_critical_reason(self):
        rows = self.oracle()
        rows[1]["issue_codes"] = []
        self.assertLess(score(rows)["critical_detection"], 1)
    def test_skill_contract(self):
        skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
        self.assertEqual(len(skills), 5)
        for path in skills:
            content = path.read_text()
            self.assertTrue(content.startswith("---\nname: " + path.parent.name + "\n"))
            for heading in ("Inputs", "Preconditions", "Procedure", "Output contract", "Evidence and safeguards", "Acceptance criteria"):
                self.assertIn("## " + heading, content)
