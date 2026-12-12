import tempfile
import unittest
from pathlib import Path
from scripts.validate_agent_contract import check_terms

class KhdmContractTests(unittest.TestCase):
    def test_required_terms_are_detected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "module.md").write_text("No messages without approval.", encoding="utf-8")
            self.assertEqual(check_terms(root, "module.md", ["no messages", "approval"]), [])

    def test_missing_terms_are_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "module.md").write_text("Draft only.", encoding="utf-8")
            issues = check_terms(root, "module.md", ["explicit approval"])
            self.assertEqual(len(issues), 1)
            self.assertIn("explicit approval", issues[0])

if __name__ == "__main__":
    unittest.main()
