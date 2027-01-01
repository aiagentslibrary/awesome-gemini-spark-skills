#!/usr/bin/env python3
"""Build every skill list in this library from scripts/catalog.json and the SKILL.md files.

Run this after you add or change a skill:

    python3 scripts/build_index.py

It writes skills/README.md and llms.txt, and the quick facts and skill tables inside README.md.
It needs only Python 3. Nothing to install.
"""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://github.com/aiagentslibrary/awesome-gemini-spark-skills/blob/main/"
NOTE = "<!-- Made by scripts/build_index.py. Change scripts/catalog.json instead of this list. -->"


def load():
    return json.loads((ROOT / "scripts" / "catalog.json").read_text(encoding="utf-8"))


def skill_path(skill):
    return f"skills/{skill['folder']}/{skill['name']}/SKILL.md"


def description(skill):
    text = (ROOT / skill_path(skill)).read_text(encoding="utf-8")
    return re.search(r"(?m)^description: (.+)$", text).group(1).strip()


def apps(skill):
    if not skill["apps"]:
        return "None"
    names = ", ".join(skill["apps"])
    if skill.get("chat_only"):
        return f"{names} (chats only, not tasks)"
    return f"{names} (all optional)" if skill.get("no_app") else names


def row(skill, base):
    new = " 🆕" if skill.get("new") else ""
    return (f"| [`{skill['name']}`]({base}{skill['folder']}/{skill['name']}/SKILL.md){new} "
            f"| {skill['job']} | {apps(skill)} | {skill['approval']} | {skill['level']} |\n")


def tables(data, base, heading):
    out = ""
    for cat in data["categories"]:
        out += f"{heading} {cat['title']}\n\n{cat['about']}\n\n"
        out += "| Skill | Use It To | Apps | Approval | Level |\n|---|---|---|---|---|\n"
        out += "".join(row(s, base) for s in data["skills"] if s["folder"] == cat["folder"])
        out += "\n"
    return out


def link(skill, base=""):
    return f"[`{skill['name']}`]({base}{skill['folder']}/{skill['name']}/SKILL.md)"


def skills_readme(data):
    skills = data["skills"]
    out = f"# Gemini Skills Index\n\n{NOTE}\n\n"
    out += (f"All {len(skills)} free Gemini skills in this library, by category, by app, and by schedule. "
            "Press `Ctrl+F` (or `Cmd+F` on a Mac) and type an app or a job, such as `invoice` or `Sheets`.\n\n"
            "**New here?** Read [how to add a skill to Gemini](../docs/install-gemini-skills.md) first.\n\n")
    out += tables(data, "", "##")
    out += "## Find a Skill by App\n\n| App | Skills |\n|---|---|\n"
    names = []
    for s in skills:
        names += [a for a in s["apps"] if a not in names]
    for app in names:
        out += f"| {app} | " + ", ".join(link(s) for s in skills if app in s["apps"]) + " |\n"
    out += "\n## Skills That Work Without Connecting an App\n\n"
    out += "Paste your text or notes, and these can start right away.\n\n"
    out += "".join(f"- {link(s)}: {s['job']}\n" for s in skills if s.get("no_app") or not s["apps"])
    out += "\n## Skills That Work Well on a Schedule\n\n"
    out += "See [schedule ideas](../schedules/spark-schedule-ideas.md) for prompts you can copy.\n\n"
    out += "".join(f"- {link(s)}: {s['job']}\n" for s in skills if s.get("schedule"))
    out += ("\n## What the Columns Mean\n\n"
            "- **Approval** is the usual risk of the job. Low mostly reads and drafts. Medium may create or change things after your yes. "
            "See [approval levels](../docs/approval-levels.md).\n"
            "- **Level** says who will find it easy. Beginner skills need one or two apps, or none.\n"
            "- **All optional** means the skill can start from pasted text.\n\n"
            "Back to [Gemini Spark Skills Library](../README.md).\n")
    return out


def facts(data):
    skills, names = data["skills"], []
    for s in skills:
        names += [a for a in s["apps"] if a not in names]
    free = sum(1 for s in skills if s.get("no_app") or not s["apps"])
    return ("| At a Glance | |\n|---|---|\n"
            f"| **What it is** | {len(skills)} ready-made Gemini skills. Each one is a `SKILL.md` file |\n"
            "| **Price** | Free to use, change, and share. Not for resale |\n"
            "| **Works in** | Gemini chats and tasks (tasks were called Gemini Spark) |\n"
            f"| **Apps** | {', '.join(names)} |\n"
            f"| **No app needed** | {free} skills can start from text you paste in |\n"
            f"| **Last checked** | {data['checked']}, against Google's help pages |\n")


def main_readme(data):
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    text = re.sub(r"(?s)<!-- facts:start -->.*?<!-- facts:end -->",
                  lambda m: f"<!-- facts:start -->\n{facts(data)}<!-- facts:end -->", text)
    block = f"<!-- skills:start -->\n{NOTE}\n\n{tables(data, 'skills/', '###')}<!-- skills:end -->"
    return re.sub(r"(?s)<!-- skills:start -->.*?<!-- skills:end -->", lambda m: block, text)


def llms(data):
    out = "# Awesome Gemini Spark Skills\n\n"
    out += (f"> A free library of {len(data['skills'])} copy-ready Gemini skills (SKILL.md files) for Google Workspace, business, "
            "content, SEO, and research. Google renamed Gemini Spark to Tasks. The skills are made for Gemini chats and tasks. "
            "This is an unofficial project and is not affiliated with Google.\n\n")
    out += ("Each skill has one job, a workflow, an output template, and approval rules, so Gemini asks before it sends, "
            "changes, shares, or deletes anything.\n\n")
    out += (f"Price: all {len(data['skills'])} skills are free to copy, use, and change, with no sign-up, trial, or payment to the project. "
            "The skills may not be sold. The [license](https://github.com/aiagentslibrary/awesome-gemini-spark-skills/blob/main/LICENSE) "
            "has the rules for sharing. They are made and kept free by [AI Agents Library](https://www.aiagentslibrary.com/), "
            "which also has a separate, optional paid membership on its website.\n\n")
    out += "## Guides\n\n"
    for path, title, about in [
        ("docs/install-gemini-skills.md", "How to add a skill to Gemini", "Upload a SKILL.md file, step by step"),
        ("docs/gems-to-skills.md", "Gems to skills", "Where Gemini Gems went, what did not move, and how to improve an old Gem"),
        ("docs/compatibility.md", "Compatibility", "Plans, countries, apps, and limits, with links to Google's help pages"),
        ("docs/approval-levels.md", "Approval levels", "What Gemini may do alone, and what needs a yes"),
        ("docs/troubleshooting.md", "Troubleshooting", "Fixes for upload, trigger, app, and schedule problems"),
        ("docs/testing-skills.md", "Testing skills", "Five checks before you trust a skill"),
        ("examples/fresh-start-week.md", "Fresh Start Week", "Five skills in five days, with prompts to copy"),
        ("examples/example-spark-workflows.md", "Example workflows", "Prompts to copy, including skills that work together"),
        ("examples/sample-results.md", "Sample results", "Four full results, and what happened when all skills were tested"),
    ]:
        out += f"- [{title}]({SITE}{path}): {about}\n"
    for cat in data["categories"]:
        out += f"\n## {re.sub(r'^[^A-Za-z]+', '', cat['title'])}\n\n"
        for s in data["skills"]:
            if s["folder"] == cat["folder"]:
                out += f"- [{s['name']}]({SITE}{skill_path(s)}): {description(s)}\n"
    return out


def render():
    data = load()
    return {
        "README.md": main_readme(data),
        "skills/README.md": skills_readme(data),
        "llms.txt": llms(data),
    }


if __name__ == "__main__":
    for name, text in render().items():
        (ROOT / name).write_text(text, encoding="utf-8")
        print("Updated", name)
