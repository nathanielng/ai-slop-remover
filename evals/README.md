# Evals

29 cases that show what the skill does, so that you can compare a change to it with the version before. You run them by hand, with any agent that can read files.

6 cases are clean text that should come back unchanged or nearly so, 5 are mostly slop, and 18 mix the two. `python3 evals/evals.py list` shows them all with what they cover.

## Run some cases

You need Python 3.13 or later. Nothing has to be installed.

```bash
python3 evals/evals.py prepare evals/runs/try1 blog-light human-choices
python3 evals/evals.py run evals/runs/try1 --agent "claude -p --permission-mode acceptEdits"
python3 evals/evals.py check evals/runs/try1
python3 evals/evals.py summary evals/runs/try1
```

Leave out the case names to prepare all 29. `run` is the only command that uses tokens. It starts your command once for each case, in that case's folder, with the prompt on standard input, and saves what it prints. It skips a case that already has a reply. For Codex, try `--agent "codex exec --skip-git-repo-check --sandbox workspace-write -"`. Neither command has been tried here, so start with one case.

For an agent without such a command, open each case folder in it, paste `prompt.md`, and save the answer as `reply.md` in the same folder.

The prompt tells the agent to read the copy of the skill in the folder. So the cases test what the skill does once it is loaded, and not whether the agent would pick it by itself.

### What a full run costs

The skill and the cases come to about 257,000 tokens of input. The agent's own prompt, its steps and its replies come on top, and for some agents they are most of the cost. Three or four cases are enough for a small change: the ones that cover it, and always a clean one.

## Judge the results

`check` does the part that a script can decide:

- text that must stay is still there, and text that must go is gone
- files that must not change did not
- [`slopcheck.py`](../skills/ai-slop-remover/scripts/slopcheck.py) finds no lost number, link, quotation, code or em dash

It writes the rest to `judge.json` as questions for a reader. Yes is always the good answer. Put `true` or `false` after `"yes"`, with a note on each false. A case passes when every check holds and every answer is yes.

You can hand the questions to another agent. Use a fresh one that has not read the skill, tell it to look for reasons to say no, and read its reasons for each no.

## Compare two versions

Run the same cases with both versions of the skill, then:

```bash
git worktree add --detach ../before origin/main
python3 evals/evals.py prepare evals/runs/before --skill ../before/skills/ai-slop-remover
python3 evals/evals.py diff evals/runs/before evals/runs/after
```

An agent gives a different answer each time, so repeat a case that changed before you believe it. `prepare --baseline` leaves the skill out, which shows what the agent does without it. A case that passes both ways says little about the skill.

To keep a run, use `save RUN evals/results/NAME`, and write down the date, the commit, the agent and the model. `evals/runs/` is not committed.

## Add a case

Make a folder in `cases/` with a `case.toml` and, if the request needs files, a `project/` folder. Copy an existing case for the form. Each needs a `source`, a `why`, and a reason for every question.

- Look for a case that already tests the same thing the same way. If there is one, add to it or replace it.
- Leave the slop in the samples. The rest of the case, such as its reasons and questions, should be plain.
- Write the checks before you see what the skill does with the text.
- Take text from somewhere else when you can. A sample written by whoever wrote the rule tends to pass.
- For real writing, use only text whose licence or age allows it here, and record both.

`python3 -m unittest discover tests` checks the form of the cases without a model.

## Where the text comes from

- **2 cases are real articles** from 2014 and 2016, by people at 18F, a US government office. They are in the public domain and under CC0.
- **4 are drafts by a model** that got only the facts and had not seen the skill.
- **3 come from this repo's own README and web page**, as a model first wrote them. The repo's owner found some of the slop in them by hand, after the skill had missed it.
- **1 is a prompt put together from skills that ChatGPT and Claude wrote**, with one example added.
- **19 were written for this set** by sessions that worked on the skill, so they are the easiest to pass. Two of these borrow sample lines that chatbots wrote.

Two cases were dropped on 31 December 2026, because an agent without the skill passed them and other cases test the same: `readme-light` (see `blog-light` and `landing-page`) and `js-comments` (see `python-comments`). Their replies are still in `results/`.
