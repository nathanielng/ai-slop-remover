"""Tests for the eval set itself. They call no model: python3 -m unittest discover tests"""

import argparse
import contextlib
import importlib.util
import io
import unittest
from collections import Counter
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

    def test_saved_runs_still_print(self):
        """A case may be dropped later, and the runs that used it stay."""
        self.assertEqual(evals.kind("no-such-case"), "dropped")
        for run in evals.HERE.glob("results/*/*/judge.json"):
            with self.subTest(run.parent.name), contextlib.redirect_stdout(io.StringIO()):
                evals.summary(argparse.Namespace(run=run.parent))

    def test_the_counts_in_the_docs_are_right(self):
        kinds = Counter(evals.kind(name) for name in evals.names([]))
        guide = (evals.HERE / "README.md").read_text(encoding="utf-8")
        self.assertIn(f"{kinds.total()} cases that show", guide)
        self.assertIn(f"{kinds['clean']} cases are clean text", guide)
        self.assertIn(f"{kinds['sloppy']} are mostly slop, and {kinds['mixed']} mix", guide)
        self.assertIn(f"holds {kinds.total()} sloppy", (ROOT / "README.md").read_text(encoding="utf-8"))

    def test_real_writing_names_its_licence(self):
        for name in evals.names([]):
            case = evals.load(name)
            if "human writing" in case["covers"]:
                self.assertIn("CC0", case["source"])


if __name__ == "__main__":
    unittest.main()
