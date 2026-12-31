#!/usr/bin/env python3
"""Run the skill on the cases in evals/cases, by hand and a few at a time.

    python3 evals/evals.py list
    python3 evals/evals.py prepare RUN [CASE ...]
    python3 evals/evals.py run RUN [CASE ...] --agent "claude -p --permission-mode acceptEdits"
    python3 evals/evals.py check RUN
    python3 evals/evals.py summary RUN
    python3 evals/evals.py diff RUN_A RUN_B
    python3 evals/evals.py save RUN evals/results/NAME

Only `run` calls a model, through the command that you give it. See README.md.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import logging
import shlex
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

HERE = Path(__file__).resolve().parent
CASES = HERE / "cases"
SKILL = HERE.parent / "skills" / "ai-slop-remover"

spec = importlib.util.spec_from_file_location("slopcheck", SKILL / "scripts" / "slopcheck.py")
slopcheck = importlib.util.module_from_spec(spec)
sys.modules["slopcheck"] = slopcheck
spec.loader.exec_module(slopcheck)

# The skill leaves test samples alone, so the prompt says that project/ is a project like any other.
PROJECT = "Treat that folder as the user's whole project, and ignore the folders around it.\n\n"
WITH_SKILL = "Read skill/SKILL.md first and follow it for this request. The files are in the folder project/. " + PROJECT
WITHOUT_SKILL = "The files for this request, if it has any, are in the folder project/. " + PROJECT


def load(name: str) -> dict:
    with open(CASES / name / "case.toml", "rb") as file:
        return tomllib.load(file)


def kind(name: str) -> str:
    """The kind of a case, also for a saved run whose case has been dropped since."""
    return load(name)["kind"] if (CASES / name / "case.toml").exists() else "dropped"


def names(chosen: list[str]) -> list[str]:
    every = sorted(path.parent.name for path in CASES.glob("*/case.toml"))
    if unknown := set(chosen) - set(every):
        sys.exit(f"No such case: {', '.join(sorted(unknown))}")
    return chosen or every


def in_run(run: Path) -> list[str]:
    found = sorted(path.parent.name for path in run.glob("*/prompt.md"))
    return found or sys.exit(f"{run} holds no cases. Use prepare first.")


def files(folder: Path) -> dict[str, str]:
    return {str(p.relative_to(folder)): p.read_text(encoding="utf-8", errors="replace")
            for p in sorted(folder.rglob("*")) if p.is_file()} if folder.exists() else {}


# ---------------------------------------------------------------- commands


def show_list(_: argparse.Namespace) -> None:
    skill = sum(len(t) for f, t in files(SKILL).items() if f in ("SKILL.md", "references/patterns.md"))
    total = 0
    for name in names([]):
        case = load(name)
        size = len(case["request"]) + sum(map(len, files(CASES / name / "project").values()))
        total += size + skill
        print(f"{name:24} {case['kind']:7} {', '.join(case['covers'])}")
    print(f"\n{len(names([]))} cases. The skill and the cases come to about {round(total / 4000) * 1000:,} tokens of input for a full run,"
          "\nat 4 characters a token. The agent's own prompt, its steps and its replies come on top.")


def prepare(options: argparse.Namespace) -> None:
    for name in names(options.cases):
        folder = options.run / name
        if folder.exists():
            sys.exit(f"{folder} exists already. Use a new run name, so that old results stay.")
        folder.mkdir(parents=True)
        shutil.copytree(CASES / name / "project", folder / "project") if (CASES / name / "project").exists() else (folder / "project").mkdir()
        if not options.baseline:
            shutil.copytree(options.skill, folder / "skill", ignore=shutil.ignore_patterns("__pycache__"))
        prompt = (WITHOUT_SKILL if options.baseline else WITH_SKILL) + load(name)["request"]
        (folder / "prompt.md").write_text(prompt + "\n", encoding="utf-8")
    logging.info("Prepared %s. Give each prompt.md to a fresh agent in its case folder, and save the answer as reply.md there.", options.run)


def run(options: argparse.Namespace) -> None:
    for name in options.cases or in_run(options.run):
        folder = options.run / name
        if (folder / "reply.md").exists():
            logging.info("%s: has a reply already, skipped", name)
            continue
        logging.info("%s: running", name)
        done = subprocess.run(shlex.split(options.agent), input=(folder / "prompt.md").read_text(encoding="utf-8"),
                              cwd=folder, capture_output=True, text=True, encoding="utf-8")
        if done.returncode:
            sys.exit(f"{name}: the agent stopped with {done.returncode}\n{done.stderr.strip()[-2000:]}")
        (folder / "reply.md").write_text(done.stdout, encoding="utf-8")


def check_case(name: str, folder: Path) -> list[str]:
    """What a script can tell: the failures, in words."""
    checks = load(name).get("checks", {})
    if not (folder / "reply.md").exists():
        return ["no reply.md"]
    reply = (folder / "reply.md").read_text(encoding="utf-8")
    before, after = files(CASES / name / "project"), files(folder / "project")
    target = checks.get("result")
    failures = []

    keep = before if checks.get("unchanged") else {f: t for f, t in before.items() if f != target}
    if target is None or checks.get("other_files_unchanged") or checks.get("unchanged"):
        failures += [f"{f} was changed" for f, text in keep.items() if after.get(f) != text]
    failures += [f"{f} was left behind in the project" for f in after if f not in before]

    if target:
        if target not in after:
            return [*failures, f"{target} is gone"]
        old, new = (slopcheck.Document(side[target], Path(target).suffix) for side in (before, after))
        # Line breaks may move, so both sides are compared on one line.
        flat = " ".join(new.text.split())
        failures += [f"lost: {text}" for text in checks.get("stay", []) if " ".join(text.split()) not in flat]
        failures += [f"still there: {text}" for text in checks.get("go", []) if text.lower() in flat.lower()]
        if checks.get("headings_stay") and [h.text for h in old.headings()] != [h.text for h in new.headings()]:
            failures.append("the headings changed")
        failures += [f"{f.kind.lower()}: {slopcheck.shorten(f.text)} ({f.remark})"
                     for f in slopcheck.compare(old, new, checks.get("allow")) if f.needs_look]
    failures += [f"the reply lacks: {text}" for text in checks.get("reply_has", []) if text not in reply]
    failures += [f"the reply holds: {text}" for text in checks.get("reply_lacks", []) if text in reply]
    return failures


def save(options: argparse.Namespace) -> None:
    """Copy a run without its copies of the skill, so that it can be committed."""
    shutil.copytree(options.run, options.target, ignore=lambda folder, _: ["skill"] if Path(folder).parent == options.run else [])
    logging.info("Saved to %s. Note the date, the commit, the agent and its model beside it.", options.target)


def check(options: argparse.Namespace) -> None:
    """Write checks.json, and judge.json with the questions for a reader."""
    results = {name: check_case(name, options.run / name) for name in in_run(options.run)}
    (options.run / "checks.json").write_text(json.dumps(results, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    path = options.run / "judge.json"
    sheet = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    for name in results:
        sheet.setdefault(name, [{"ask": q["ask"], "because": q["because"], "yes": None, "note": ""} for q in load(name).get("judge", [])])
    path.write_text(json.dumps(sheet, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for name, failures in results.items():
        print(f"{'FAIL' if failures else 'ok':5} {name}")
        for failure in failures:
            print(f"        {failure}")
    logging.info("Now answer the questions in %s: true, false, or null if you cannot tell. Yes is always the good answer.", path)


def score(run: Path) -> dict[str, dict]:
    if not (run / "checks.json").exists():
        sys.exit(f"{run} has no checks.json. Use check first.")
    checks = json.loads((run / "checks.json").read_text(encoding="utf-8"))
    sheet = json.loads((run / "judge.json").read_text(encoding="utf-8"))
    out = {}
    for name, failures in checks.items():
        answers = sheet.get(name, [])
        failed = [*failures, *(f"{a['ask']} {a['note'] or 'No.'}" for a in answers if a["yes"] is False)]
        unanswered = sum(a["yes"] is None for a in answers)
        out[name] = {"failed": failed, "open": unanswered, "state": "fail" if failed else "open" if unanswered else "pass"}
    return out


def summary(options: argparse.Namespace) -> None:
    scores = score(options.run)
    lines = ["| Case | Kind | Result |", "| --- | --- | --- |"]
    lines += [f"| {name} | {kind(name)} | {s['state']} |" for name, s in scores.items()]
    count = {state: sum(s["state"] == state for s in scores.values()) for state in ("pass", "fail", "open")}
    lines += ["", f"{count['pass']} passed, {count['fail']} failed, {count['open']} not judged yet, of {len(scores)}.", ""]
    for name, s in scores.items():
        if s["failed"]:
            lines += [f"**{name}**", "", *(f"- {failure}" for failure in s["failed"]), ""]
    print("\n".join(lines).rstrip())


def diff(options: argparse.Namespace) -> None:
    a, b = score(options.run), score(options.other)
    for name in sorted(a.keys() | b.keys()):
        was, now = (side.get(name, {"state": "not run", "failed": []}) for side in (a, b))
        if was["state"] != now["state"] or was["failed"] != now["failed"]:
            print(f"{name}: {was['state']} -> {now['state']}")
            for failure in now["failed"]:
                print(f"    {'still' if failure in was['failed'] else 'new'}: {failure}")
    logging.info("One run is one sample. Repeat a case a few times before you trust a change in it.")


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(message)s", stream=sys.stderr)
    parser = argparse.ArgumentParser(description="Run the skill on the eval cases, by hand and a few at a time.")
    commands = parser.add_subparsers(required=True)

    def add(name: str, action, text: str) -> argparse.ArgumentParser:
        command = commands.add_parser(name, help=text)
        command.set_defaults(action=action)
        if name != "list":
            command.add_argument("run", type=Path, help="a folder for this run, such as evals/runs/new-wording")
        return command

    add("list", show_list, "list the cases and the size of a full run")
    command = add("prepare", prepare, "copy cases into a run folder, with a prompt for each")
    command.add_argument("cases", nargs="*")
    command.add_argument("--skill", type=Path, default=SKILL, help="another version of the skill's folder")
    command.add_argument("--baseline", action="store_true", help="leave the skill out, to see what the agent does without it")
    command = add("run", run, "call an agent on each prepared case (this uses tokens)")
    command.add_argument("cases", nargs="*")
    command.add_argument("--agent", required=True, help="a command that reads a prompt on standard input and prints its answer")
    add("check", check, "check what a script can, and write the questions for a reader")
    add("summary", summary, "print the results as Markdown")
    command = add("save", save, "copy a run without the skill, to commit it")
    command.add_argument("target", type=Path)
    command = add("diff", diff, "show which cases changed between two runs")
    command.add_argument("other", type=Path)
    options = parser.parse_args()
    options.action(options)


if __name__ == "__main__":
    main()
