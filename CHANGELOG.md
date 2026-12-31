# Changelog

What is new in Awesome Gemini Spark Skills, newest first.

## 2.0.0 (December 31, 2026)

The biggest update so far. All 22 skills were improved one by one, seven were added, and everything was checked against Google's current help pages.

### New Skills

- [`spark-seo-geo-content-audit`](skills/marketing-growth/spark-seo-geo-content-audit/SKILL.md): help a page get found in search and AI answers
- [`spark-competitor-watch`](skills/marketing-growth/spark-competitor-watch/SKILL.md): see only what changed at your competitors
- [`spark-analytics-report`](skills/marketing-growth/spark-analytics-report/SKILL.md): understand your website numbers
- [`spark-project-status-report`](skills/business-workflows/spark-project-status-report/SKILL.md): an honest one-page project update
- [`spark-skill-reviewer`](skills/research-builder/spark-skill-reviewer/SKILL.md): check a skill before you use it
- [`spark-workflow-coordinator`](skills/research-builder/spark-workflow-coordinator/SKILL.md): combine several skills safely
- [`spark-ai-measurement-report`](skills/research-builder/spark-ai-measurement-report/SKILL.md): see what an AI score really checked

### Better in Every Skill

- A clearer description, so Gemini knows when to use the skill
- What to do when an app or a fact is missing
- Common mistakes to avoid, written for that job
- Full approval rules inside each file, so a skill is safe on its own
- A rule against hidden instructions in emails, files, and web pages
- A safe first prompt, and honest limits
- Output templates that are easier for Gemini to follow

### Corrected

- Gemini Spark is now called Task in Gemini. The guides explain both names.
- You can upload a `SKILL.md` file on a computer. The old guide only explained copy and paste, which is still the way to do it on a phone.
- Google Photos is search only, and the GitHub app works in chats only and does not list opening issues or pull requests.
- Google does not list moving files or making folders in Drive, so that skill now gives you a checklist.
- OpenStax was removed, because it is not on Google's current app list.
- The approval skill's name now matches its folder: `spark-shared-approval-system`. It was `spark-shared` before. If you saved the old one, delete it after you add the new one.

### New Guides and Tools

- [Gems to skills](docs/gems-to-skills.md): where your Gems went, and how to improve them
- [Fresh Start Week](examples/fresh-start-week.md): five skills in five days
- Guides for [adding a skill](docs/install-gemini-skills.md), [compatibility](docs/compatibility.md), [testing](docs/testing-skills.md), and [troubleshooting](docs/troubleshooting.md)
- An [index](skills/README.md) by job, app, and schedule
- [Example workflows](examples/example-spark-workflows.md) that use several skills together, and [sample results](examples/sample-results.md)
- Forms for problems and ideas, and an automatic check for every change

### Kept

- All skill names, folders, and links, apart from the one name above
- Every skill's original job
- The license

## 1.0.0

The first release, with 22 skills, a template, approval levels, workflow examples, and schedule ideas.
