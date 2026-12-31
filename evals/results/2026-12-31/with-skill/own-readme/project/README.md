# ai-slop-remover

A skill for coding agents that finds AI slop in prose and rewrites it. It cuts padding, unsupported claims and stock phrasing, and it keeps the author's facts and voice. It works in Claude Code, Kiro and Codex, which all read the same `SKILL.md` format.

It also points out sentences that a reader could not follow and claims that go further than the text supports, and leaves you to fix them.

It can also audit a post or article that someone else wrote, and tell you whether to read, skim or skip it.

It covers READMEs, docs, blog posts, emails, reports, social posts and web articles, along with the words in code comments, docstrings and commit messages. It never changes the code itself.

## How much it changes

A rewrite is light unless you ask for more. Add "medium" or "heavy" to your request to change that.

| Strength | What changes |
| --- | --- |
| Light (default) | Empty sentences, claims credited to nobody, flattery, chat leftovers and repetition go. The other sentences and the layout stay. |
| Medium | Sentences are also reworked where weak signs gather, along with uneven rhythm, repeated openings, runs of paragraphs built on the same three beats, and chopped-up bullets. |
| Heavy | Paragraphs and sections can also be merged, split and reordered. |

The facts stay the same at every strength, and nothing is invented. Em dashes stay too, and a check or an audit never counts them as a problem. Regional English is also kept, so "can or not?" and "kindly revert by Friday" are left as the author wrote them.

## Whose style wins

If you give it a style guide or a sample of your writing, it follows the first of these that covers the point: what you ask for now, the style guide, your samples, the draft, then its own preferences. This applies to the sentences it is already changing. It names other mismatches with a guide in the note and leaves them.

Em dashes stay even if the guide bans them, unless you ask outright for fewer. A sample shows how you write, and nothing in it is copied into the text.

## Install

Copy the folder `skills/ai-slop-remover` into the place where your agent looks for skills:

| Agent | For all your projects | For one project |
| --- | --- | --- |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Kiro | `~/.kiro/skills/` | `.kiro/skills/` |
| Codex | `~/.agents/skills/` | `.agents/skills/` |

For example, for Claude Code:

```bash
git clone https://github.com/nathanielng/ai-slop-remover
mkdir -p ~/.claude/skills
cp -r ai-slop-remover/skills/ai-slop-remover ~/.claude/skills/
```

## Use it without the repo

### As a prompt that makes a skill

Send this as a message to make a small version of this skill.

## How it is organised

- [`SKILL.md`](skills/ai-slop-remover/SKILL.md) has the rules and the steps.
- [`references/audit.md`](skills/ai-slop-remover/references/audit.md) covers posts and articles: how to choose the verdict, the signals, and when a hook or a question is fine.
- [`references/patterns.md`](skills/ai-slop-remover/references/patterns.md) lists the patterns, each with an example, a fix and when to leave it alone. It also lists the claims to question.
- [`scripts/slopcheck.py`](skills/ai-slop-remover/scripts/slopcheck.py) is the script that the skill runs. You can also run it yourself.
