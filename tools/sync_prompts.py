"""Copy each prompt from prompts/ into the page and the README.

The files in prompts/ are the only place to edit a prompt. Run this afterwards:

    python3 tools/sync_prompts.py
"""

import html
import logging
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGE = Path("docs/index.html")
README = Path("README.md")
MARKER = r"(<!-- {kind}:{name} -->).*?(<!-- /{kind} -->)"


def prompts() -> dict[str, str]:
    return {p.stem: p.read_text(encoding="utf-8").rstrip("\n") for p in sorted((ROOT / "prompts").glob("*.txt"))}


def fill(text: str, kind: str, name: str, new: str, where: Path) -> str:
    pattern = MARKER.format(kind=kind, name=re.escape(name))
    text, count = re.subn(pattern, lambda m: m[1] + new + m[2], text, flags=re.DOTALL)
    if not count:
        raise ValueError(f"{where} has no {kind} marker for {name}")
    return text


def render(path: Path) -> str:
    """Return the file with every prompt and character count brought up to date."""
    text = (ROOT / path).read_text(encoding="utf-8")
    for name, prompt in prompts().items():
        block = html.escape(prompt, quote=False) if path == PAGE else f"\n\n```text\n{prompt}\n```\n\n"
        text = fill(text, "prompt", name, block, path)
        text = fill(text, "count", name, f"{len(prompt):,}", path)
    return text


def main() -> int:
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    for path in (PAGE, README):
        new = render(path)
        if new == (ROOT / path).read_text(encoding="utf-8"):
            logging.info("%s is up to date", path)
        else:
            (ROOT / path).write_text(new, encoding="utf-8")
            logging.info("%s updated", path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
