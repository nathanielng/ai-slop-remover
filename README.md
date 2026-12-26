# ai-slop-remover

A skill for coding agents that finds AI slop in prose and rewrites it. It cuts padding, unsupported claims and stock phrasing, and it keeps the author's facts and voice. It works in Claude Code, Kiro and Codex, which all read the same `SKILL.md` format.

It covers prose only: READMEs, docs, blog posts, emails and reports. It does not clean up source code.

## Example

Before:

> In today's fast-paced world, backups are more important than ever. Our tool serves as a robust solution that seamlessly copies your database every six hours, ensuring peace of mind.

After:

> Our tool copies your database every six hours.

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

## Use

Ask in your own words, such as "remove the AI slop from docs/intro.md", or call the skill by name:

- Claude Code and Kiro: `/ai-slop-remover docs/intro.md`
- Codex: `$ai-slop-remover docs/intro.md`

Ask it to "check" a file and it lists the problems without changing anything. Ask it to "fix" or "rewrite" one and it edits the file, so commit your work first if you want to compare.

## What it will not do

- **Invent details.** If a sentence is vague, the skill cuts it or says it plainly, then tells you what is missing.
- **Change quotations, code, commands or names.** Links stay too, except for a ChatGPT tracking tag on the end.
- **Judge who wrote the text.** Dashes, formal grammar and words like "crucial" also appear in good human writing, so one of them alone does not trigger an edit.
- **Promise to pass an AI detector.** Detectors make mistakes, and one study found that they flagged 61% of essays by non-native English writers.

An agent follows these rules by judgement, so read the result before you publish it.

## How it is organised

- [`SKILL.md`](skills/ai-slop-remover/SKILL.md) has the rules and the steps.
- [`references/patterns.md`](skills/ai-slop-remover/references/patterns.md) lists the patterns, each with an example, a fix and when to leave it alone.

## Sources

The guidance is written from scratch and draws on these:

- [Measuring AI "Slop" in Text](https://arxiv.org/abs/2509.19163): relevance, density and tone were the strongest signs of slop for readers.
- [Can AI writing be salvaged?](https://arxiv.org/abs/2409.14509): what professional writers changed when they edited AI text.
- [People who frequently use ChatGPT for writing tasks are accurate and robust detectors of AI-generated text](https://arxiv.org/abs/2501.15654): the clues that experienced readers use, and the ones that mislead.
- [Do LLMs write like humans?](https://arxiv.org/abs/2410.16107): differences in grammar, such as more "-ing" clauses and more nouns made from verbs.
- [Delving into LLM-assisted writing in biomedical publications through excess vocabulary](https://arxiv.org/abs/2406.07016): how word fashions shifted across millions of abstracts, and why that says little about a single text.
- [TechCrunch on Wikipedia's guide to AI writing](https://techcrunch.com/2025/11/20/the-best-guide-to-spotting-ai-writing-comes-from-wikipedia/): patterns that Wikipedia's editors report.
- [AI detectors biased against non-native English writers](https://hai.stanford.edu/news/ai-detectors-biased-against-non-native-english-writers): the source of the 61% figure.

The skill format follows the [Agent Skills specification](https://agentskills.io/specification).

## Licence

[MIT](LICENSE)
