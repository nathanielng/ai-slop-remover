# ai-slop-remover

A skill for coding agents that finds AI slop in prose and rewrites it. It cuts padding, unsupported claims and stock phrasing, and it keeps the author's facts and voice. It works in Claude Code, Kiro and Codex, which all read the same `SKILL.md` format.

It also points out sentences that a reader could not follow and claims that go further than the text supports, and leaves you to fix them.

It can also audit a post or article that someone else wrote, and tell you whether to read, skim or skip it.

It covers READMEs, docs, blog posts, emails, reports, social posts and web articles, along with the words in code comments, docstrings and commit messages. It never changes the code itself.

## Examples

### Rewriting a draft

Before:

> In today's fast-paced world, backups are more important than ever. Our tool serves as a robust solution that seamlessly copies your database every six hours, ensuring peace of mind.

After:

> Our tool copies your database every six hours.

### Flagging what is unclear

The draft:

> The implementation resulted in a 30% improvement, which significantly reduced support tickets.

From the note:

> - "a 30% improvement": in what? Run time, failure rate or something else, and compared with when?
> - "which significantly reduced support tickets": what ties the drop to this change?

The draft itself stays as it was, because a rewrite would be a guess.

### Questioning a claim

The draft:

> Every action is logged, so you can always trace a change.
>
> Read requests are not recorded, to keep the log small.

From the note:

> - "Every action is logged": the next paragraph says that read requests are not recorded. Should this say every change is logged?

It asks only when the text, or another file it has opened, goes against the claim. Words like "all" and "always" are not flagged by themselves.

### Checking first, then choosing

Ask it to check a draft, and each fix gets a number:

> 1. Line 3, "In today's fast-paced world, backups matter": says nothing about this tool. Delete.
> 2. Line 9, "serves as a scheduler": "is a scheduler".
> 3. Line 14, "ensuring peace of mind": a vague benefit. Delete.
>
> Q1. Line 20, "a 30% improvement": in what?
>
> Left alone: "A queue hides a slow worker" on line 17, because it gives the reason for the limit.

Reply "apply 1 and 3" and it makes those two changes and no others.

### Auditing a post

The post:

> 99% of runners get this wrong. I studied 100+ training plans. Here's what nobody tells you: rest is training. Read that again. Agree? Comment PLAN and I'll send you mine.

The audit, shortened:

> **Skip.** Its only point is that rest matters, and it doesn't say how much or when. It names none of the 100 plans, and anything useful is held back for a comment.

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

## Use

Ask in your own words, such as "remove the AI slop from docs/intro.md", or call the skill by name:

- Claude Code and Kiro: `/ai-slop-remover docs/intro.md`
- Codex: `$ai-slop-remover docs/intro.md`

To set the strength, add it: `/ai-slop-remover docs/intro.md medium`.

Ask it to "check" a file and it lists numbered fixes without changing anything. Reply with the numbers you want, such as "apply 1, 3 and 5". Questions are numbered Q1, Q2 and so on. Answer one, as in "Q1: it's 14 days", and it corrects the text to match. Ask it to "fix" or "rewrite" one and it edits the file, so commit your work first if you want to compare.

In a source file, it edits only the comments and docstrings, then checks that the code is the same as before. Linter directives, licence headers, doctests and commit trailers such as `Signed-off-by:` stay as they are. For a commit message, it gives you the new text and amends nothing unless you ask.

Before it edits a project file, it searches the project for links to the file's headings and for tests or scripts that read its text, and leaves those words alone. It cannot see links from other sites, so it tells you when it renames or removes a heading.

Every check and rewrite ends with a look for unclear sentences: who has to act, what a number measures, what "it" refers to, and whether one thing really caused another. It also looks for claims that go too far: "every" where the text shows an exception, a likely result stated as certain, and figures that disagree. For a long document that must stand alone, such as a README or a report, it also reads as someone who has only that document, and flags terms and steps that it never explains.

After it edits a file, it runs a small script that compares the two versions and lists any number, link, quotation, code or em dash that was lost or added. The script needs Python 3.13 or later and nothing else. Without it, the agent checks by eye.

For something you are reading, paste the text or give a link and ask "is this worth reading?" The answer starts with read, skim or skip, then gives the useful points and what gets in their way. A link works only if your agent can open the page, and many social sites need a sign-in, so pasting is safer.

## Use it in a chatbot

A chatbot that takes no skills may still have a box for instructions. Paste one of these into it:

| Version | Characters | What it covers |
| --- | --- | --- |
| [`brief.txt`](prompts/brief.txt) | 483 | Three sentences: plain replies, light edits, and no edits that you did not ask for |
| [`short.txt`](prompts/short.txt) | 1,050 | The same as a list, with more on what must stay in a draft |
| [`medium.txt`](prompts/medium.txt) | 1,851 | Adds the two tests for slop, numbered checks, and read, skim or skip |

These are on in every chat, so they also shape how the chatbot writes its own replies. They tell it to edit a draft only when you ask. They leave out most of the skill's patterns and steps, so use the skill itself where you can.

| Where | Limit | Fits |
| --- | --- | --- |
| Claude Duet: a channel's instructions | 2,000 characters | All three |
| Claude.ai: Settings > Your Claude > Instructions, or a project's instructions | None stated | All three |
| ChatGPT Free and Go: Settings > Personalization > Custom instructions | 1,500 characters | Brief, short |
| ChatGPT paid plans: the same place | 5,000 characters | All three |
| Gemini: Settings > Personal Intelligence > Instructions for Gemini | None stated | Not known |

These limits were read in December 2026 and may change. Text that is already in the box counts towards them.

## What it will not do

- **Invent details.** If a sentence is vague, the skill cuts it or says it plainly, then tells you what is missing.
- **Change quotations, code, commands or names.** Links stay too, except for a ChatGPT tracking tag on the end.
- **Judge who wrote the text.** An audit rates how useful a piece is to you. Formal grammar and words like "crucial" also appear in good human writing, so one of them alone does not trigger an edit.
- **Fact-check.** It points out claims that the text itself does not support or contradicts. It does not prove them true or false.
- **Promise to pass an AI detector.** Detectors make mistakes, and one study found that they flagged 61% of essays by non-native English writers.

An agent follows these rules by judgement, so read the result before you publish it.

## How it is organised

- [`SKILL.md`](skills/ai-slop-remover/SKILL.md) has the rules and the steps.
- [`references/audit.md`](skills/ai-slop-remover/references/audit.md) covers posts and articles: how to choose the verdict, the signals, and when a hook or a question is fine.
- [`references/code-comments.md`](skills/ai-slop-remover/references/code-comments.md) covers comments, docstrings and commit messages: what to protect and how to check that the code did not change.
- [`references/patterns.md`](skills/ai-slop-remover/references/patterns.md) lists the patterns, each with an example, a fix and when to leave it alone. It also lists the claims to question.
- [`scripts/slopcheck.py`](skills/ai-slop-remover/scripts/slopcheck.py) is the script that the skill runs. You can also run it yourself.

## Run the script yourself

```bash
python3 skills/ai-slop-remover/scripts/slopcheck.py compare before.md after.md
```

It separates what needs a look from losses that the skill allows, such as a dash that went with the words around it. It exits with 1 if anything needs a look. When a number went on purpose, repeat the command with `--allow 2024`. For Python files, it also checks that the code is the same. For other languages it goes by comment markers, so read the diff too. It cannot see a changed unit, name or meaning.

## Evals

[`evals/`](evals/README.md) holds 25 sloppy, clean and mixed samples, with what should change, what must stay and why. Use it to see whether a change makes the skill better or worse. You run it by hand and can run a few cases at a time, because a full run uses a lot of tokens.

In the [first run](evals/results/2026-12-26/README.md), 22 cases passed with the skill and 12 without it. Most samples were written by the same session that worked on the skill, so read that as a starting point and not as proof. The skill has changed a little since, and only a few cases were run again.

The tests for the script and the cases use no model:

```bash
python3 -m unittest discover tests
```

## Sources

The guidance is written from scratch and draws on these:

- [Measuring AI "Slop" in Text](https://arxiv.org/abs/2509.19163): relevance, density and tone were the strongest signs of slop for readers.
- [Can AI writing be salvaged?](https://arxiv.org/abs/2409.14509): what professional writers changed when they edited AI text.
- [People who frequently use ChatGPT for writing tasks are accurate and robust detectors of AI-generated text](https://arxiv.org/abs/2501.15654): the clues that experienced readers use, and the ones that mislead.
- [Do LLMs write like humans?](https://arxiv.org/abs/2410.16107): differences in grammar, such as more "-ing" clauses and more nouns made from verbs.
- [Delving into LLM-assisted writing in biomedical publications through excess vocabulary](https://arxiv.org/abs/2406.07016): how word fashions shifted across millions of abstracts, and why that says little about a single text.
- [TechCrunch on Wikipedia's guide to AI writing](https://techcrunch.com/2025/11/20/the-best-guide-to-spotting-ai-writing-comes-from-wikipedia/): patterns that Wikipedia's editors report.
- [AI detectors biased against non-native English writers](https://hai.stanford.edu/news/ai-detectors-biased-against-non-native-english-writers): the source of the 61% figure.
- [Meta on engagement bait](https://transparency.meta.com/en-gb/features/approach-to-ranking/content-distribution-guidelines/engagement-bait/): what counts as asking for a reaction, and the exceptions for petitions, fundraising and missing people.
- [Google on helpful, people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content): questions about first-hand knowledge, exaggerated headlines and whether readers learn enough.

The skill format follows the [Agent Skills specification](https://agentskills.io/specification).

## Licence

[MIT](LICENSE)
