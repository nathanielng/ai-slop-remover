"""Tests for slopcheck.py. They call no model: python3 -m unittest discover tests"""

import contextlib
import importlib.util
import io
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "ai-slop-remover"
spec = importlib.util.spec_from_file_location("slopcheck", SKILL / "scripts" / "slopcheck.py")
slopcheck = importlib.util.module_from_spec(spec)
sys.modules["slopcheck"] = slopcheck
spec.loader.exec_module(slopcheck)


def compare(old, new, suffix=".md", allow=None):
    return slopcheck.compare(slopcheck.Document(old, suffix), slopcheck.Document(new, suffix), allow)


def look(*args, **kwargs):
    return [(f.kind, f.text) for f in compare(*args, **kwargs) if f.needs_look]


class Compare(unittest.TestCase):
    def test_same_text_has_no_findings(self):
        for path in [*ROOT.glob("*.md"), *SKILL.rglob("*.md")]:
            text = path.read_text(encoding="utf-8")
            self.assertEqual(compare(text, text), [], path)

    def test_rewording_that_keeps_everything(self):
        self.assertEqual(compare("It serves as a cache of 5 items.", "It is a cache of five items."), [])

    def test_number_lost_from_a_kept_sentence(self):
        found = compare("The job runs every 6 hours on weekdays.", "The job runs every few hours on weekdays.")
        self.assertEqual([(f.kind, f.text) for f in found], [("Number", "6")])
        self.assertIn("still there", found[0].remark)

    def test_number_changed(self):
        self.assertEqual(look("Refunds take 14 days.", "Refunds take 30 days."), [("Number", "14"), ("Number", "30")])

    def test_number_cut_with_its_paragraph(self):
        found = compare("It is 2025 and speed matters.\n\nThe cap is 50 users.", "The cap is 50 users.")
        self.assertIn("so are the words beside it", found[0].remark)
        self.assertFalse(look("It is 2025 and speed matters.\n\nThe cap is 50 users.", "The cap is 50 users.", allow=["2025"]))

    def test_repeat_of_a_number_is_only_noted(self):
        found = compare("It takes 9 days. In other words, 9 days pass.", "It takes 9 days.")
        self.assertEqual([f.needs_look for f in found], [False])

    def test_list_numbers_and_thousands(self):
        self.assertEqual(look("1. Pay 1,200 now.\n2. Wait.", "1. Wait.\n2. Then 3. pay 1200 now.".replace("3. ", "")), [])

    def test_link_target(self):
        self.assertEqual(look("See [the guide](a/b.md).", "See [the guide](a/c.md)."), [("Link", "a/b.md"), ("Link", "a/c.md")])
        self.assertEqual(look("See [Foo](https://x.org/a_(b)).", "Read [Foo](https://x.org/a_(b))."), [])

    def test_chatbot_tag_may_go(self):
        old = "See https://x.org/a?id=2&utm_source=chatgpt.com."
        self.assertEqual(look(old, "See https://x.org/a?id=2."), [])
        self.assertEqual(len(look(old, "See https://x.org/a.")), 2)
        self.assertEqual(look("[a](https://x.org/?utm_source=chatgpt.com)", "[a](https://x.org/)"), [])

    def test_quotations(self):
        self.assertEqual(look('Ana said, "It broke twice last week."', 'Ana said, "It broke last week."'),
                         [("Quotation", "It broke twice last week."), ("Quotation", "It broke last week.")])
        self.assertEqual(look("> Rest is\n> training.\n\nYes.", "> Rest is training.\n\nYes."), [])
        self.assertTrue(look("> Rest is training.", "> Rest matters."))

    def test_html_attributes_are_not_quotations(self):
        self.assertEqual(look("Hi.", '<a id="easy-setup"></a>\n\nHi.'), [])

    def test_code(self):
        old = "Run `make all`:\n\n```sh\nmake  all\n```\n"
        self.assertEqual(look(old, "To build, run `make all`:\n\n```sh\nmake  all\n```\n"), [])
        self.assertEqual([k for k, _ in look(old, old.replace("make  all", "make all"))], ["Code block", "Code block"])
        self.assertEqual(look(old, old.replace("`make all`", "it")), [("Inline code", "make all")])

    def test_text_inside_code_is_not_prose(self):
        self.assertEqual(slopcheck.Document("```\n5 — \"x\"\n```").numbers(), [])

    def test_front_matter(self):
        self.assertEqual(look("---\ntitle: A\n---\nHi.", "---\ntitle: B\n---\nHi."), [("Front matter", "the block at the top")])

    def test_dash_swapped_for_another_mark(self):
        for mark in (",", ";", ":", " -", " –", "."):
            self.assertEqual([k for k, _ in look("The pump failed — the seal was old.", f"The pump failed{mark} the seal was old.")], ["Em dash"], mark)

    def test_dash_cut_with_its_words(self):
        found = compare("It copies the file — a true game changer for teams. It runs daily.", "It copies the file. It runs daily.")
        self.assertEqual([(f.kind, f.needs_look) for f in found], [("Em dash", False)])

    def test_dash_kept_while_a_word_beside_it_changes(self):
        self.assertEqual(compare("The robust pump — old as it was — ran.", "The robust engine — old as it was — ran."), [])

    def test_dash_added(self):
        self.assertEqual([k for k, _ in look("It failed. The seal was old.", "It failed — the seal was old.")], ["Em dash"])

    def test_heading_that_is_linked(self):
        old = "[Go](#easy-setup)\n\n## Easy setup\n\nRun it."
        self.assertEqual(look(old, old.replace("## Easy setup", "## Setup")), [("Heading", "Easy setup")])
        found = compare("## Easy setup\n\nRun it.", "## Setup\n\nRun it.")
        self.assertEqual([(f.kind, f.needs_look) for f in found], [("Heading", False)])
        self.assertEqual([h.text for h in slopcheck.Document("Easy setup\n---\n\n| a |\n|---|\n").headings()], ["Easy setup"])


PY = '''\
"""A powerful helper."""
import os  # noqa: F401


def add(a, b):
    """Seamlessly add two numbers.

    :param a: the first robust number

    >>> add(1, 2)
    3
    """
    # Return the sum
    return a + b  # TODO(sam): see #41
'''


class Code(unittest.TestCase):
    def test_python_words_may_change(self):
        new = PY.replace("Seamlessly add", "Add").replace("the first robust number", "the first number").replace("    # Return the sum\n", "")
        self.assertEqual(look(PY, new, ".py"), [])

    def test_python_code_may_not(self):
        self.assertEqual(look(PY, PY.replace("a + b", "b + a"), ".py"), [("Code", "the program")])
        self.assertEqual(look(PY, PY.replace("return a + b", "return (a + b"), ".py")[0][0], "Code")

    def test_python_docstring_may_not_go(self):
        self.assertIn(("Code", "the module"), look(PY, PY.replace('"""A powerful helper."""\n', ""), ".py"))

    def test_lines_that_tools_read(self):
        self.assertIn(("Comment", "# noqa: F401"), look(PY, PY.replace("  # noqa: F401", ""), ".py"))
        self.assertIn(("Comment", "TODO(sam)"), look(PY, PY.replace("TODO(sam)", "TODO"), ".py"))
        self.assertIn(("Comment", ">>> add(1, 2)"), look(PY, PY.replace(">>> add(1, 2)", ">>> add(2, 1)"), ".py"))
        self.assertIn(("Comment", ":param a:"), look(PY, PY.replace(":param a:", ":param b:"), ".py"))

    def test_other_languages(self):
        old = 'const url = "https://x.org"; // a robust address\n/* Seamless\n   loader. */\nload(url, 3);\n'
        self.assertEqual(look(old, old.replace("a robust address", "the address").replace("Seamless\n   loader.", "Loader."), ".js"), [])
        self.assertEqual([k for k, _ in look(old, old.replace("load(url, 3)", "load(url, 4)"), ".js")], ["Code", "Code"])
        self.assertEqual([k for k, _ in look(old, old.replace("x.org", "y.org"), ".js")], ["Code", "Code"])


class List(unittest.TestCase):
    def names(self, text, suffix=".md"):
        return [name for _, name, _ in slopcheck.candidates(slopcheck.Document(text, suffix))]

    def test_names_are_the_ones_in_the_guide(self):
        guide = (SKILL / "references" / "patterns.md").read_text(encoding="utf-8")
        headings = set(re.findall(r"^\*\*(.+?)\.\*\*", guide, re.M)) | set(re.findall(r"^## \d+\. (.+)", guide, re.M))
        for name, _ in slopcheck.PATTERNS + slopcheck.CLUSTERS:
            self.assertIn(name, headings)

    def test_finds_candidates_with_line_numbers(self):
        found = slopcheck.candidates(slopcheck.Document("The cap is 5.\n\nIn today's fast-paced world, caps matter.\n"))
        self.assertEqual([(line, name) for line, name, _ in found], [(3, "Warm-up opening")])

    def test_one_fashionable_word_is_not_listed(self):
        self.assertEqual(self.names("We used a robust estimator."), [])
        self.assertEqual(self.names("A robust, seamless tool."), ["Fashionable filler"])

    def test_dashes_and_regional_english_are_not_listed(self):
        self.assertEqual(self.names("The pump — old as it was — ran — just.\nKindly revert by Friday, can or not? Cannot lah."), [])

    def test_code_and_quotations_are_skipped(self):
        self.assertEqual(self.names("```\nserves as a\n```\n> It serves as a hub.\n\n`serves as a`"), [])
        self.assertEqual(self.names('x = "serves as a hub"  # serves as a hub\n', ".py"), ["Dressed-up verbs"])


class Command(unittest.TestCase):
    def run_it(self, *args):
        with contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(io.StringIO()):
            return slopcheck.main(list(args)), out.getvalue()

    def test_exit_status(self):
        with tempfile.TemporaryDirectory() as folder:
            old, new = Path(folder, "old.md"), Path(folder, "new.md")
            old.write_text("The cap is 5. It serves as a limit.", encoding="utf-8")
            new.write_text("The cap is 6. It serves as a limit.", encoding="utf-8")
            self.assertEqual(self.run_it("compare", str(old), str(old))[0], 0)
            self.assertEqual(self.run_it("compare", str(old), str(new))[0], 1)
            self.assertEqual(self.run_it("compare", str(old), "missing.md")[0], 2)
            code, out = self.run_it("list", str(old))
            self.assertEqual(code, 0)
            self.assertIn("candidate", out)


if __name__ == "__main__":
    unittest.main()
