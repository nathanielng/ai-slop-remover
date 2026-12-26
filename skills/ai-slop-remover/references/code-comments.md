# Comments, docstrings and commit messages

The words are in scope and the code is not. The program must be the same after the edit as before it.

## Leave these alone

- **Code:** every statement, name, value and string, including log messages, error messages and text that the program shows. Mention slop in those and leave it.
- **Comments that a tool reads:** shebang and encoding lines, linter, formatter, type checker and coverage directives (`# noqa: E501`, `# type: ignore`, `// eslint-disable-next-line`, `// @ts-expect-error`, `# pragma: no cover`), build tags (`//go:build`), bundler and query hints, and region markers. Leave the whole line, with any reason written after it.
- **Legal text:** licence headers, copyright lines and SPDX tags.
- **Files that others own:** generated and vendored code.
- **Parts of a docstring that a tool parses:** doctests and their output, code samples, `Args:` and `Returns:` headings, `:param x:` and `@param` tags, names, types, defaults and cross-references. The description beside a tag can be edited.
- **Tickets and warnings:** issue numbers, links, names in `TODO(sam)`, and the meaning and conditions of any warning or reason that explains odd code. Empty words in front of a warning can go.

If you cannot tell whether a tool reads a comment, leave it and say so.

A docstring can be live text. Command-line help, API pages and tool descriptions for AI models are often built from it. If the file uses it that way, keep every fact and say in the note that the visible text changes. Shorten a docstring if it needs it, but never delete a whole one, because that can break the code or the help text.

## What to fix

The patterns in [patterns.md](patterns.md) apply, and three more are common here.

**Restating the code.** The comment says what the line already says.
- `i += 1  # Increment i by one` → Delete the comment.
- Leave it in teaching material, or where the line is hard to read.

**Narrating the edit.** The comment describes a change or a conversation, not the code.
- `# Updated to use the new helper as requested` → Delete it. The history belongs in the commit.
- Leave it when it explains why the code must stay this way: `# Kept at 3 because the API bans clients after 4 failures`.

**Selling the function.** A docstring praises what it describes.
- "A powerful and flexible helper that seamlessly parses dates." → "Parse dates."

A short, plain comment is fine. Do not add comments, and do not explain the code from your own reading of it. If a comment contradicts the code, or describes something that the code does not do, leave that claim as it is and say so in the note. Empty words around the claim can still go.

## How to edit

- Touch only the words. Keep the comment marker, indentation, quote style and line width, and the way that the file writes its docstrings ("Return the..." or "Returns the...").
- When a comment goes, leave the code beside it exactly as it was, and take the empty line only if the comment had the line to itself.

Then prove that the code did not change:

1. Read the diff. Every changed line should be a comment, a docstring or a blank line left by one.
2. Where you can run code, run `scripts/slopcheck.py compare COPY FILE` from the skill's folder. For Python, it parses both versions and compares them without comments and docstrings. For other languages it only goes by comment markers, so also use a parser or minifier that is already installed. Do not install one for this.
3. Run the project's linter and doctests if the user already uses them here.

If anything else changed, undo that part. In the note, say which of these checks you ran.

## Commit messages

- Keep the project's form, such as a `fix:` prefix, the length of the subject line and the wrap of the body.
- Keep trailers exactly (`Signed-off-by:`, `Co-authored-by:`, `Change-Id:`), along with issue references such as `Fixes #12`, commit hashes and `BREAKING CHANGE:` notes.
- Say what changed and why, using only what the message says. "This commit introduces a comprehensive enhancement to retry logic, ensuring robustness. Retries now stop after 3 attempts." → "Stop retrying after 3 attempts"
- Give the new message as text. Amend a commit only if the user asked for that, and warn them first if it has been pushed, because amending rewrites shared history.
