"""Tests for the eval set itself. They call no model: python3 -m unittest discover tests"""

import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("evals", ROOT / "evals" / "evals.py")
evals = importlib.util.module_from_spec(spec)
spec.loader.exec_module(evals)


class Cases(unittest.TestCase):
    def test_every_case_is_complete(self):
        for name in evals.names([]):
            with self.subTest(name):
                case = evals.load(name)
                for field in ("title", "covers", "request", "source", "why", "judge"):
                    self.assertTrue(case.get(field), field)
                self.assertIn(case["kind"], ("sloppy", "mixed", "clean"))
                for question in case["judge"]:
                    self.assertTrue(question["ask"] and question["because"])

    def test_checks_match_the_original(self):
        """What must stay or go has to be in the original, or the check proves nothing."""
        for name in evals.names([]):
            with self.subTest(name):
                checks = evals.load(name)["checks"]
                original = evals.files(evals.CASES / name / "project")
                if target := checks.get("result"):
                    text = " ".join(original[target].split())
                    for phrase in checks.get("stay", []):
                        self.assertIn(phrase, text)
                    for phrase in checks.get("go", []):
                        self.assertIn(phrase.lower(), text.lower())

    def test_real_writing_names_its_licence(self):
        for name in evals.names([]):
            case = evals.load(name)
            if "human writing" in case["covers"]:
                self.assertIn("CC0", case["source"])


if __name__ == "__main__":
    unittest.main()
