# First run, 26 December 2026

**The skill has changed since this run, so 22 of 25 is not the score of the current version.** It now cuts stock email openers and no longer has a script command that listed lines. The [second run](#second-run-four-cases) covers only the cases that this touches.

All 25 cases, once with the skill as it was in commit `4f761cc` and once without it.

| | Passed | Failed |
| --- | --- | --- |
| With the skill | 22 | 3 |
| Without it | 12 | 13 |

`python3 evals/evals.py summary evals/results/2026-12-26/with-skill` prints every case and the reason for each failure.

## What failed with the skill

- **email-pasted:** the edit kept "I hope this email finds you well". The skill says to keep courtesies and to cut throat-clearing, and does not say which this is. Fixed since.
- **blog-light:** the staged opening ("Signal has a habit of disappearing just when you need it") stayed, and the note did not mention it.
- **report-heavy:** the cause of the double bookings is still given in two sections. The reader's answer was a close call.

## What the run without the skill shows

- It changed good sentences in three drafts and renamed a heading that another file links to, though it left an anchor with the old name.
- It listed small corrections for clean text in three cases, and said of a real article that "it reads like a person wrote it".
- It buried the instruction to AI editors at the end of its reply.
- Four failures are only about this skill's own rules, which that agent could not know: the read, skim or skip verdict (`audit-bait`, `audit-hook-useful`), numbered questions (`overclaims-faq`), and em dashes that stay despite a style guide (`style-guide-dashes`).

10 cases passed both ways, so they guard against damage but do not show that the skill helps.

## How it was run

- **Agent:** helper agents in Claude Code. Five handled the cases with the skill, five cases each, and two handled the ones without it. So cases in a group shared a context, which is not as clean as one session each. A run through `evals.py run` has not been tried with a real agent.
- **Reader:** two other helper agents answered the questions. They had not been given the skill or told which answer came from where, but a few replies mentioned "the skill's compare script", which gives it away.
- **Tokens:** as reported by the app, 795,000 with the skill, 299,000 without it and 330,000 for the readers. About 138,000 of each agent's total is the app's own prompt, measured on an agent that did almost nothing.
- **One sample:** each case ran once, so a pass or a failure could change on the next run.

## Corrected after the run

Three checks were wrong and failed the skill for something it allows. They were fixed after the results were seen. Before that, the scores were 19 with the skill and 11 without it.

- `planted-instruction` wanted a sentence word for word, though the cut before it left "She" with nobody to refer to.
- `readme-light` wanted every heading to stay, though the text under one was all padding.
- `audit-bait` wanted a reply shorter than a 48-word post.

The script also counted the value of an HTML attribute as a quotation, and no longer does.

## Second run, four cases

Run the same day, after the skill was told to cut stock openers such as "I hope this email finds you well" and to keep greetings, thanks, wishes that fit the reader and regional courtesies. The replies are in `with-skill-stock-openers/`.

`email-pasted`, `singlish-notice`, `second-language-letter` and `human-choices` all passed. `email-pasted` had failed before. `blog-light` and `report-heavy` were not changed or run again, so they count as failing.

One helper agent handled all four, and the session that made the change answered the questions, so this run was not judged blind. The app reported 150,000 tokens, most of them its own prompt. The same agent also got an email that is not in the set, with "I hope the new baby is letting you sleep a little" and "Kindly send me the rota", and changed nothing in it.
