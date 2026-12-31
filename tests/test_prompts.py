"""Tests that the prompts are the same everywhere and fit their boxes. They call no model."""

import html
import importlib.util
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("sync_prompts", ROOT / "tools" / "sync_prompts.py")
sync = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sync)


class Prompts(unittest.TestCase):
    def test_page_and_readme_match_the_prompts_folder(self):
        for path in (sync.PAGE, sync.README):
            with self.subTest(path):
                self.assertEqual(
                    sync.render(path), (ROOT / path).read_text(encoding="utf-8"), "run python3 tools/sync_prompts.py"
                )

    def test_copy_buttons_point_at_the_exact_text(self):
        page = (ROOT / sync.PAGE).read_text(encoding="utf-8")
        blocks = dict(re.findall(r'<pre id="([\w-]+)"[^>]*><!-- prompt:[\w-]+ -->(.*?)<!-- /prompt --></pre>', page, re.S))
        self.assertEqual({k: html.unescape(v) for k, v in blocks.items()}, sync.prompts())
        self.assertEqual(sorted(re.findall(r'data-copy="([\w-]+)"', page)), sorted(sync.prompts()))

    def test_each_length_shows_its_own_prompt(self):
        page = (ROOT / sync.PAGE).read_text(encoding="utf-8")
        lengths = re.findall(r'name="length" value="([\w-]+)"', page)
        self.assertEqual(lengths, ["brief", "short", "medium"])
        for name in lengths:
            with self.subTest(name):
                self.assertRegex(page, rf'data-length="{name}"[^>]*>(?:<p>[^<]*</p>)?<button[^>]*data-copy="{name}">')

    def test_prompts_fit_their_boxes(self):
        limits = {"brief": 1500, "short": 1500, "medium": 2000}
        for name, limit in limits.items():
            with self.subTest(name):
                self.assertLessEqual(len(sync.prompts()[name]), limit)

    def test_prompts_stand_alone(self):
        for name, prompt in sync.prompts().items():
            with self.subTest(name):
                self.assertNotRegex(prompt, r"patterns\.md|audit\.md|slopcheck|https?://")


if __name__ == "__main__":
    unittest.main()
