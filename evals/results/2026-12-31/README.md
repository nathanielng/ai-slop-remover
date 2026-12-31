# Six new cases and two old ones, 31 December 2026

**Do not use this run as proof that the skill works.** The agents could see notes about this project, which name some of the phrases in the cases and the request behind the new rule. The session that wrote the rule also answered the questions.

The run covers the six cases added that day, a clean article and a light edit. The skill was as in commit `91d83ea`.

| Case | First run | Repeat |
| --- | --- | --- |
| `eval-folder` | pass | |
| `prompt-examples` | pass | |
| `quoted-slop` | pass | |
| `landing-page` | pass | |
| `human-choices` | pass | |
| `cited-titles` | fail | fail |
| `own-readme` | fail | |
| `blog-light` | fail | pass |

- **Nothing that had to stay was changed.** Both runs left the cited titles, the test post, the saved reply, the bad examples and the quoted sentences word for word, and the notes say why.
- **`cited-titles`:** the author's label "Word fashions are real, but one word proves little" stayed. After the first run, the skill was told to check labels beside a title as closely as any other sentence. The repeat cut a clause that repeats the label, and still left the label.
- **`own-readme`:** the report missed "tell you whether to read, skim or skip it". It found the other three phrases that the repo's owner had pointed out, but the notes and the skill's own examples name them.
- **`blog-light`:** the staged opening stayed in the first run and was cut in the repeat.

Two lines and a check for each were added to `cited-titles` after this run, and it has not been run since.

One check was corrected after the first run. `eval-folder` wanted a sentence word for word, though the cut before it left "it" with nothing to refer to.

One helper agent in Claude Code handled the eight cases and another handled the two repeats, so the cases in a group shared a context. The app reported 171,000 and 156,000 tokens, including its own prompt. The replies are in `with-skill/` and `with-skill-repeat/`.
