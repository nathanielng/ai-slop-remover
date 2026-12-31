#!/usr/bin/env python3
"""Check what an edit lost: numbers, links, quotations, code and em dashes.

    python3 slopcheck.py compare before.md after.md

It exits with 1 if you need to check something, 0 if you do not, and 2 if
a file cannot be read. It uses only the standard library and changes no file.
"""

from __future__ import annotations

import argparse
import ast
import io
import logging
import re
import sys
import tokenize
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

EM_DASH = "\u2014"

NUMBER_WORDS = {
    "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
    "eleven": 11, "twelve": 12, "fifteen": 15, "twenty": 20, "thirty": 30, "forty": 40, "fifty": 50,
    "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90, "hundred": 100, "thousand": 1000, "million": 1000000,
}

NUMBER = re.compile(r"(?<!\d)\d+(?:[.,:]\d+)*%?|\b(?:" + "|".join(NUMBER_WORDS) + r")\b", re.I)
WORD = re.compile(r"[^\W_]+(?:['’][^\W_]+)*")
LINK_TARGET = re.compile(r"\]\(\s*<?([^()\s>]*(?:\([^()\s]*\)[^()\s>]*)*)|^[ ]{0,3}\[[^\]\n]+\]:[ \t]*(\S+)", re.M)
BARE_URL = re.compile(r"https?://[^\s<>\"“”|]+")
FENCE = re.compile(r"^\s*(?:>\s*)*(`{3,}|~{3,})")
INLINE_CODE = re.compile(r"(?<!`)(`+)(?!`)(.+?)(?<!`)\1(?!`)")
HEADING = re.compile(r"^[ ]{0,3}#{1,6}[ \t]+(.+?)[ \t]*#*[ \t]*$", re.M)
UNDERLINED = re.compile(r"^(?![ \t]*(?:[|>#]|[-*+][ \t]))[ ]{0,3}(\S[^\n]*?)[ \t]*\n(?:=+|-{2,})[ \t]*$", re.M)
CHATBOT_TAG = re.compile(r"utm_source=chatgpt\.com&?")
TOOL_COMMENT = re.compile(
    r"noqa|type:\s*ignore|pragma:|pylint:|fmt:\s*(?:off|on|skip)|isort:|mypy:|ruff:|eslint-|@ts-|prettier-ignore|istanbul|go:build|go:generate"
    r"|nolint|SPDX-License|copyright|coding[:=]|webpackChunkName|#(?:end)?region", re.I)
# Here only the tag must stay, and the words after it can change.
TAG = re.compile(r":(?:param|type|raises|returns?|rtype)\b[^:\n]*:|@(?:param|returns?|throws)\b(?:[ \t]+\{[^}\n]*\})?(?:[ \t]+[\w.\[\]]+)?"
                 r"|\b(?:TODO|FIXME)\([^)\n]*\)|(?<!\w)#\d+")

SLASH = {".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".java", ".c", ".h", ".cc", ".cpp", ".hpp", ".cs", ".go", ".rs", ".swift", ".kt", ".scala", ".php", ".dart", ".css", ".scss"}
HASH = {".sh", ".bash", ".zsh", ".rb", ".yaml", ".yml", ".toml", ".r", ".pl", ".tf", ".ps1"}
DASHES = {".sql", ".lua", ".hs"}


def comment_marker(suffix: str) -> str | None:
    if suffix in SLASH:
        return r"//|/\*|\*/|\*(?=\s|$)"
    if suffix in HASH:
        return r"#"
    if suffix in DASHES:
        return r"--"
    return None


# ----------------------------------------------------------------- reading


def blank(text: str) -> str:
    """Replace everything but line breaks with spaces, so positions still match."""
    return re.sub(r"[^\n]", " ", text)


@dataclass
class Item:
    line: int
    start: int
    end: int
    text: str


class Document:
    """One version of a file, split into prose and the parts that must not change."""

    def __init__(self, text: str, suffix: str = ".md") -> None:
        self.text = text.replace("\r\n", "\n")
        self.suffix = suffix.lower()
        self.front_matter = ""
        self.blocks: list[Item] = []
        self.spans: list[Item] = []
        self.tool_lines: list[Item] = []
        self.tree: str | None = None
        self.docstrings: list[str] = []
        self.problem = ""
        self.is_code = self.suffix in {".py", ".pyi"} or comment_marker(self.suffix) is not None
        if self.suffix in {".py", ".pyi"}:
            self.prose = self._read_python()
        elif self.is_code:
            self.prose = self._read_comments()
        else:
            self.prose = self._read_markup()
        if self.is_code:
            self._find_tool_lines()
        self.links, self.plain = self._read_links()
        self.words = list(WORD.finditer(self.plain))
        self.word_text = " " + " ".join(m.group().lower() for m in self.words) + " "
        self.flat = self.flatten(self.text)

    @staticmethod
    def flatten(text: str) -> str:
        return " ".join(re.sub(r"^[ \t]*(?:>[ \t]?)+", "", text, flags=re.M).split())

    def line_of(self, position: int) -> int:
        return self.text.count("\n", 0, position) + 1

    def item(self, start: int, end: int, text: str | None = None) -> Item:
        return Item(self.line_of(start), start, end, self.text[start:end] if text is None else text)

    def _read_markup(self) -> str:
        text = self.text
        front = re.match(r"---\n.*?\n(?:---|\.\.\.)[ \t]*(?:\n|$)", text, re.S)
        if front:
            self.front_matter = front.group()
            text = blank(front.group()) + text[front.end():]
        out: list[str] = []
        fence = ""
        begin = position = 0
        for line in text.splitlines(keepends=True):
            match = FENCE.match(line)
            if fence:
                out.append(blank(line))
                if match and match[1].startswith(fence) and not line[match.end():].strip():
                    self.blocks.append(self.item(begin, position + len(line.rstrip("\n"))))
                    fence = ""
            elif match and "`" not in line[match.end():]:
                fence, begin = match[1], position
                out.append(blank(line))
            else:
                out.append(line)
            position += len(line)
        if fence:
            self.blocks.append(self.item(begin, len(text)))
        prose = "".join(out)
        self.spans = [self.item(m.start(), m.end(), m[2].strip()) for m in INLINE_CODE.finditer(prose)]
        return INLINE_CODE.sub(lambda m: blank(m.group()), prose)

    def _keep(self, ranges: list[tuple[int, int]]) -> str:
        out, position = [], 0
        for start, end in sorted(ranges):
            out += [blank(self.text[position:start]), self.text[start:end]]
            position = max(position, end)
        return "".join(out) + blank(self.text[position:])

    def _read_python(self) -> str:
        lines = self.text.splitlines(keepends=True)
        starts = [0]
        for line in lines:
            starts.append(starts[-1] + len(line))
        ranges = []
        try:
            tree = ast.parse(self.text)
            for node in ast.walk(tree):
                if not isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
                    continue
                if ast.get_docstring(node, clean=False) is None:
                    continue
                value = node.body[0].value  # type: ignore[attr-defined]
                begin = len(lines[value.lineno - 1].encode()[: value.col_offset].decode())
                finish = len(lines[value.end_lineno - 1].encode()[: value.end_col_offset].decode())
                ranges.append((starts[value.lineno - 1] + begin, starts[value.end_lineno - 1] + finish))
                self.docstrings.append(getattr(node, "name", "the module"))
                node.body = node.body[1:]
            self.tree = ast.dump(tree)
            for token in tokenize.generate_tokens(io.StringIO(self.text).readline):
                if token.type == tokenize.COMMENT:
                    begin = starts[token.start[0] - 1] + token.start[1]
                    ranges.append((begin, begin + len(token.string)))
        except (SyntaxError, tokenize.TokenError) as error:
            self.problem = f"Python could not parse it: {error}"
            return blank(self.text)
        return self._keep(ranges)

    def _read_comments(self) -> str:
        """Comments in other languages, found by their marker. This is approximate."""
        marker = re.compile(r"(?:^[ \t]*|(?<=\s))(?:" + str(comment_marker(self.suffix)) + ")", re.M)
        ranges, inside, position = [], False, 0
        for line in self.text.splitlines(keepends=True):
            end = position + len(line)
            if inside:
                ranges.append((position, end))
                inside = "*/" not in line
            elif match := marker.search(line):
                ranges.append((position + match.start(), end))
                inside = "/*" in line[match.start():] and "*/" not in line[match.start():]
            position = end
        return self._keep(ranges)

    def _find_tool_lines(self) -> None:
        position, doctest = 0, False
        for number, line in enumerate(self.prose.splitlines(keepends=True), 1):
            doctest = bool(line.strip(" \t\n\"'")) and (doctest or line.strip().startswith(">>>"))
            if doctest or TOOL_COMMENT.search(line) or (number == 1 and self.text.startswith("#!")):
                self.tool_lines.append(Item(number, position, position + len(line), line.strip()))
            else:
                self.tool_lines += [self.item(position + m.start(), position + m.end()) for m in TAG.finditer(line)]
            position += len(line)

    def _read_links(self) -> tuple[list[Item], str]:
        found: list[Item] = []
        text = self.prose
        for match in LINK_TARGET.finditer(self.prose):
            group = 1 if match[1] is not None else 2
            if match[group]:
                found.append(self.item(*match.span(group)))
        for link in found:
            text = text[: link.start] + " " * (link.end - link.start) + text[link.end:]
        for match in BARE_URL.finditer(text):
            url = match.group().rstrip(".,;:!?'*_)]")
            found.append(self.item(match.start(), match.start() + len(url)))
        for link in found:
            text = text[: link.start] + " " * (link.end - link.start) + text[link.end:]
        text = re.sub(r"^[ \t]*(?:>[ \t]*)*\d+[.)](?=[ \t])", lambda m: blank(m.group()), text, flags=re.M)
        return sorted(found, key=lambda link: link.start), text

    def headings(self) -> list[Item]:
        if self.is_code:
            return []
        found = [self.item(m.start(), m.end(), m[1]) for pattern in (HEADING, UNDERLINED) for m in pattern.finditer(self.text) if self.prose[m.start():m.end()].strip()]
        return sorted(found, key=lambda heading: heading.start)

    def numbers(self) -> list[Item]:
        return [self.item(m.start(), m.end()) for m in NUMBER.finditer(self.plain)]

    def quotations(self) -> list[Item]:
        found = [self.item(m.start(1), m.end(1)) for m in re.finditer(r"“([^”]+)”", self.plain)]
        for paragraph in re.finditer(r"(?:[^\n]*\S[^\n]*(?:\n|$))+", self.plain):
            for match in re.finditer(r'(?<![\w=])"(?!"")([^"]*\w[^"]*)"(?!")', paragraph.group()):
                offset = paragraph.start()
                found.append(self.item(offset + match.start(1), offset + match.end(1)))
        if not self.is_code:
            for match in re.finditer(r"(?:^[ \t]*>[^\n]*(?:\n|$))+", self.prose, re.M):
                found.append(self.item(match.start(), match.end(), self.flatten(match.group())))
        return [item for item in sorted(found, key=lambda item: item.start) if item.text.strip()]

    def neighbours(self, item: Item, count: int = 3) -> tuple[list[str], list[str]]:
        """The words on each side, within the same paragraph."""
        def near(first: int, last: int) -> bool:
            return not re.search(r"\n[ \t]*\n", self.plain[first:last])
        before = [w.group().lower() for w in self.words if w.end() <= item.start and item.start - w.end() < 200 and near(w.end(), item.start)]
        after = [w.group().lower() for w in self.words if w.start() >= item.end and w.start() - item.end < 200 and near(item.end, w.start())]
        return before[-count:], after[:count]

    def has_words(self, words: list[str]) -> bool:
        return bool(words) and f" {' '.join(words)} " in self.word_text


# ----------------------------------------------------------------- compare


@dataclass
class Finding:
    kind: str
    line: int  # in the old file, or in the new one for something added
    text: str
    remark: str
    needs_look: bool = True


def number_key(text: str) -> str:
    text = text.lower()
    return str(NUMBER_WORDS[text]) if text in NUMBER_WORDS else re.sub(r",(?=\d{3}\b)", "", text)


def slug(heading: str) -> str:
    heading = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading)
    return re.sub(r"\s", "-", re.sub(r"[^\w\s-]", "", heading.strip().lower()))


def beside(old: Document, new: Document, item: Item) -> str:
    before, after = old.neighbours(item)
    if new.has_words(before) or new.has_words(after):
        return "gone, but the words beside it are still there"
    return "gone, and so are the words beside it. Fine only if the cut was padding"


def compare_sets(kind: str, old: Document, new: Document, old_items: list[Item], new_items: list[Item], key=lambda text: text) -> list[Finding]:
    old_count = Counter(key(item.text) for item in old_items)
    new_count = Counter(key(item.text) for item in new_items)
    found, seen = [], set()
    for item in old_items:
        name = key(item.text)
        if name in seen or new_count[name] >= old_count[name]:
            continue
        if new_count[name]:
            seen.add(name)
            found.append(Finding(kind, item.line, item.text, f"appears {new_count[name]} time(s), was {old_count[name]}", False))
        else:
            found.append(Finding(kind, item.line, item.text, beside(old, new, item)))
    for item in new_items:
        if key(item.text) not in old_count:
            found.append(Finding(kind, item.line, item.text, "added: not in the old version"))
    return found


def compare_dashes(old: Document, new: Document) -> list[Finding]:
    def dashes(document: Document) -> list[tuple[Item, list[str], list[str]]]:
        items = [document.item(m.start(), m.end()) for m in re.finditer(EM_DASH, document.plain)]
        return [(item, *document.neighbours(item)) for item in items]

    left, right = dashes(old), dashes(new)
    # Pair dashes that have the same words on both sides, then on either side.
    for same in (lambda a, b: a[1][-1:] == b[1][-1:] and a[2][:1] == b[2][:1],
                 lambda a, b: (a[1] and a[1][-1:] == b[1][-1:]) or (a[2] and a[2][:1] == b[2][:1])):
        for mine in list(left):
            twin = next((theirs for theirs in right if same(mine, theirs)), None)
            if twin:
                left.remove(mine)
                right.remove(twin)
    found = []
    for item, before, after in left:
        shown = " ".join([*before, EM_DASH, *after])
        joined = before[-2:] + after[:2]
        if new.has_words(joined) or (len(before) > 1 and len(after) > 1 and new.has_words(before) and new.has_words(after)):
            found.append(Finding("Em dash", item.line, shown, "gone, but the words on both sides are still there. Put it back"))
        else:
            found.append(Finding("Em dash", item.line, shown, "went with the words around it", False))
    for item, before, after in right:
        found.append(Finding("Em dash", item.line, " ".join([*before, EM_DASH, *after]), "added: not in the old version"))
    return found


def compare_code_lines(old: Document, new: Document) -> list[Finding]:
    """For languages without a parser here: does any changed line hold more than a comment?"""
    def strip(document: Document) -> list[tuple[int, str]]:
        out = []
        for number, (line, prose) in enumerate(zip(document.text.split("\n"), document.prose.split("\n")), 1):
            code = "".join(" " if kept != " " else char for char, kept in zip(line, prose.ljust(len(line)))).rstrip()
            if code:
                out.append((number, code))
        return out

    before, after = strip(old), strip(new)
    gone = Counter(code for _, code in before) - Counter(code for _, code in after)
    come = Counter(code for _, code in after) - Counter(code for _, code in before)
    found = [Finding("Code", n, code.strip(), "this line of code changed or went") for n, code in before if gone[code] > 0]
    found += [Finding("Code", n, code.strip(), "added: not in the old version") for n, code in after if come[code] > 0]
    if not found and [c for _, c in before] != [c for _, c in after]:
        found.append(Finding("Code", 1, "the order of lines", "changed"))
    return found


def compare(old: Document, new: Document, allow: list[str] | None = None) -> list[Finding]:
    found: list[Finding] = []

    if old.is_code:
        if old.tree is not None or old.problem or new.problem:
            if old.problem or new.problem:
                found.append(Finding("Code", 1, old.problem or new.problem, "the code could not be compared"))
            elif old.tree != new.tree:
                found.append(Finding("Code", 1, "the program", "changed: the two versions differ beyond comments and docstrings"))
            for name in (Counter(old.docstrings) - Counter(new.docstrings)):
                found.append(Finding("Code", 1, name, "lost its whole docstring"))
        else:
            found += compare_code_lines(old, new)
        kept = Counter(item.text for item in new.tool_lines)
        for item in old.tool_lines:
            if not kept[item.text]:
                found.append(Finding("Comment", item.line, item.text, "changed or gone. It may matter to a tool, a ticket or a licence"))
    else:
        if old.front_matter != new.front_matter:
            found.append(Finding("Front matter", 1, "the block at the top", "changed"))
        found += compare_sets("Code block", old, new, old.blocks, new.blocks)
        # Formatting a word that was already there as code is not an addition.
        spans = [item for item in new.spans if item.text in old.text]
        found += compare_sets("Inline code", old, new, old.spans, spans)
        found += [Finding("Inline code", i.line, i.text, "added: not in the old version") for i in new.spans if i.text not in old.text]

    found += compare_sets("Number", old, new, old.numbers(), new.numbers(), number_key)

    def untagged(url: str) -> str:
        return CHATBOT_TAG.sub("", url).rstrip("?&")

    found += compare_sets("Link", old, new, old.links, new.links, untagged)
    was, now = (sum(bool(CHATBOT_TAG.search(link.text)) for link in d.links) for d in (old, new))
    if now < was:
        found.append(Finding("Link", 1, "utm_source=chatgpt.com", "tracking tag removed, which the skill allows", False))

    for item in old.quotations():
        if Document.flatten(item.text) not in new.flat:
            found.append(Finding("Quotation", item.line, item.text, beside(old, new, item)))
    for item in new.quotations():
        if Document.flatten(item.text) not in old.flat:
            found.append(Finding("Quotation", item.line, item.text, "added: not in the old version"))

    slugs_old, slugs_new = {slug(h.text) for h in old.headings()}, {slug(h.text) for h in new.headings()}
    for heading in old.headings():
        name = slug(heading.text)
        if name in slugs_new:
            continue
        linked = any(link.text == f"#{name}" for link in new.links)
        found.append(Finding("Heading", heading.line, heading.text,
                             "renamed or gone, and a link in this file still points to it" if linked
                             else "renamed or gone. Search the project for links to it", linked))
    for link in new.links:
        if link.text.startswith("#") and link.text[1:] not in slugs_new | slugs_old and link.text not in {i.text for i in old.links}:
            found.append(Finding("Link", link.line, link.text, "points to no heading here"))

    found += compare_dashes(old, new)

    for finding in found:
        if finding.needs_look and any(text and text in finding.text for text in allow or []):
            finding.needs_look = False
            finding.remark += " (allowed)"
    return sorted(found, key=lambda f: (not f.needs_look, f.line))


# ----------------------------------------------------------------- command


def shorten(text: str, limit: int = 90) -> str:
    text = " ".join(text.split())
    return text if len(text) <= limit else text[: limit - 3] + "..."


def read(path: str) -> Document:
    return Document(Path(path).read_text(encoding="utf-8"), Path(path).suffix or ".md")


def main(argv: list[str] | None = None) -> int:
    logging.basicConfig(level=logging.INFO, format="%(message)s", stream=sys.stderr)
    parser = argparse.ArgumentParser(description="Check what an edit lost.")
    commands = parser.add_subparsers(dest="command", required=True)
    comparer = commands.add_parser("compare", help="compare a file before and after an edit")
    comparer.add_argument("old")
    comparer.add_argument("new")
    comparer.add_argument("--allow", action="append", default=[], metavar="TEXT",
                          help="a loss that you have judged to be fine (can be repeated)")
    options = parser.parse_args(argv)

    try:
        old, new = read(options.old), read(options.new)
    except (OSError, UnicodeDecodeError) as error:
        logging.error("%s", error)
        return 2

    if old.suffix != new.suffix:
        logging.info("The file types differ, so both are read as %s.", old.suffix)
        new = Document(new.text, old.suffix)
    found = compare(old, new, options.allow)
    look = [f for f in found if f.needs_look]
    if look:
        print("Check these, and put back what the edit should have kept:")
        for f in look:
            print(f"  line {f.line}  {f.kind}: {shorten(f.text)}\n      {f.remark}")
    if notes := [f for f in found if not f.needs_look]:
        print("For information:")
        for f in notes:
            print(f"  line {f.line}  {f.kind}: {shorten(f.text)}\n      {f.remark}")
    if not look:
        print("No number, link, quotation, code or em dash was lost or added without an explanation above."
              if notes else "No number, link, quotation, code or em dash was lost or added.")
    if old.is_code and old.tree is None and not old.problem:
        logging.info("Comments in %s files are found by their marker only, so read the diff as well.", old.suffix)
    logging.info("This does not check units, names or meaning.")
    return 1 if look else 0


if __name__ == "__main__":
    sys.exit(main())
