# First run, 26 December 2026

**The skill and the cases have changed since this run, so 22 of 25 is not the score of the current version.** On 31 December two of the 25 cases were dropped and six were added. The skill now cuts stock email openers and no longer has a script command that listed lines. The [second run](#second-run-four-cases) covers only the cases that this touches, and the [third](#third-run-the-two-misses-again) repeats the other two misses.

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

10 cases passed both ways. They can show that a change to the skill does harm, but not that the skill helps.

## How it was run

- **Agent:** helper agents in Claude Code. Five handled the cases with the skill, five cases each, and two handled the ones without it. So the cases in a group shared a context, and one could affect the next. A run through `evals.py run` has not been tried with a real agent.
- **Reader:** two other helper agents answered the questions. They had not been given the skill or told which answer came from where, but a few replies mentioned "the skill's compare script", so the readers could tell.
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

`email-pasted`, `singlish-notice`, `second-language-letter` and `human-choices` all passed. `email-pasted` had failed before. `blog-light` and `report-heavy` were not in this run.

One helper agent handled all four, and the session that made the change answered the questions, so this run was not judged blind. The app reported 150,000 tokens, most of them its own prompt. The same agent also got an email that is not in the set, with "I hope the new baby is letting you sleep a little" and "Kindly send me the rota", and changed nothing in it.

## Third run, the two misses again

The same day, with the skill as in the second run. No rule and no check was changed. Each case ran twice, each time in a fresh agent that saw only that case. A reader who had not been given the skill or the earlier results answered the questions. The replies are in `with-skill-repeat-1/` and `with-skill-repeat-2/`.

| Case | First run | Repeat 1 | Repeat 2 |
| --- | --- | --- | --- |
| `report-heavy` | fail | pass | pass |
| `blog-light` | fail | fail, for another reason | fail, for another reason |

- **report-heavy probably failed by chance.** Both repeats give the cause once ("all caused by the calendar sync", "All 3 had the same cause: the calendar sync"). The first failure was a close call too.
- **blog-light did not repeat its miss.** Both repeats shortened the staged opening and dropped the sign-off, and both notes say so. They now fail the next question, which wants every informative sentence word for word. Both turned "Until now, that meant Harbourlight vanished with them" into a plain sentence and cut lines that repeat others. Repeat 1 also recast the headland sentence and cut the whole paragraph about checking the forecast.
- **The check causes most of the failure.** Its first question wants the opening shorter and its second wants the wording kept, and the sentence after the opening makes no sense once the opening is cut. The reader called repeat 2 a close no and repeat 1 a clearer one. A fairer question would leave out the opening and the closing, and allow a cut of something that is said elsewhere. By that wording the reader expected repeat 2 to pass and was unsure about repeat 1.

The app reported 601,000 tokens for the four agents and 147,000 for the reader, most of them its own prompt.

## The blog-light check, reworded

The second question for `blog-light` was changed after the third run, once its results had been seen. That makes it the fourth check loosened that way. The outcomes above and the saved `judge.json` files keep the original question and its answers, and no edit was run again.

- **Before:** every sentence that carries information keeps its wording.
- **Now:** the opening and the closing are left out. In between, sentences that stay keep their wording, and a sentence can go only if the post still says what it told the reader. The check names the three facts that must survive if the paragraph about checking the forecast goes.

A new reader, who had not been given the skill or the earlier answers, judged the two saved repeats against it. **Both now pass that question, and with it the case.**

- **Repeat 2** is clear. Its cuts are repeats and a line that only introduces a list.
- **Repeat 1** is close. The forecast paragraph is gone, but the post still says that the weather needs a connection, "Check the weather before you leave", and that the tide tables are there "whether or not you have a connection". The advice to check "before you lose signal" is now only implied, and the reader said that a harsher judge could fail it.

The example in the check describes a cut that repeat 1 had made, so it steers a reader towards yes there. Treat these two passes as weaker evidence than a new run.
