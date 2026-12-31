# Gemini Skills Compatibility: Plans, Countries, Apps, and Limits

This page says what Google officially offers, what this library adds, and where the limits are.

**Checked on December 31, 2026.** Google changes these features often. If this page and Google disagree, Google is right.

## Official or Ours?

| Official Google Feature | Our Unofficial Work |
|---|---|
| Skills, tasks, and schedules in Gemini | The skill files in this library |
| Connected apps, such as Gmail and Canva | The workflows, prompts, and templates |
| Gemini's own requests for confirmation | The approval levels, Low, Medium, and High |

We checked the skills against Google's help pages. We have not run every skill in every country, plan, or app. See [testing skills](testing-skills.md).

## What You Need

| | Skills | Tasks (Before: Gemini Spark) |
|---|---|---|
| **Age** | 18 or over | 18 or over |
| **Account** | Signed in to the Gemini app. Work and school accounts are being added step by step | Personal Google Account. Not work or school, for now |
| **Setting** | Keep Activity on, if the skill uses connected apps | History on |
| **Where it runs** | Web, mobile app, and Mac app | Web, mobile app, and Mac app |
| **Uploading a file** | On a computer. Not in the phone app | |
| **How many** | Up to 100 turned on at once | Up to 15 running at once |
| **Not available in** | Not stated on the page we checked | The European Economic Area, Nigeria, Switzerland, and the United Kingdom |

Sources: [skills](https://support.google.com/gemini/answer/17094296), [tasks](https://support.google.com/gemini/answer/17094507)

**Is it free?** Google's pages give two answers. The [overview page](https://gemini.google/overview/skills/) says Tasks are free for adults in 190 countries and territories. The [release notes](https://gemini.google/release-notes/) from November 17, 2026 name six: the US, India, Canada, Australia, Japan, and South Korea. Open Gemini and look for the **Task** switch to see what you have.

## What Skills Cannot Do Yet

Google says skills do not work yet with some Gemini tools, such as Canvas, Deep Research, Guided Learning, and making videos or music.

**Skills in Gmail, Docs, Slides, Drive, and Chat:** Google started to bring skills to these apps on November 9, 2026, for some Workspace plans. They do not sync with the Gemini app, so a skill has to be made in each place. We have not tested this library there.

Sources: [Gems to skills](https://support.google.com/gemini/answer/18560919), [skills at work](https://workspaceupdates.googleblog.com/2026/09/skills-gemini-app-workspace.html)

## Schedules

| | Free or Google AI Plus | Google AI Pro or Ultra |
|---|---|---|
| **How often** | Up to once a day | Once, hourly, daily, weekly, monthly, or yearly |
| **When** | A general time: overnight, daytime, or evening | An exact time, though it may run a little late |
| **When an email arrives** | No | Yes |
| **When news happens** | No | Yes |
| **Active schedules** | 10 | 50 |

At most 15 tasks can run at the same time. A schedule keeps the time zone of the place where you made it. Source: [schedules](https://support.google.com/gemini/answer/17094710)

## What Gemini Can Do in Each App

This is what Google lists. If an action is not here, our skills give you a draft or a checklist instead.

| App | Google Lists | Not Listed, So Do It Yourself |
|---|---|---|
| Gmail | Search, summarize, draft, reply, forward, and label | |
| Calendar | Check, answer invitations, create, move, and cancel events | |
| Drive | Search, read, rename, and delete files | Moving files, making folders |
| Docs | Create, edit, and read comments | |
| Sheets | Create, format, and edit, with tables and formulas | |
| Slides | Create a deck, and add, edit, or remove slides | |
| Keep | Find and create notes | Editing or deleting notes |
| Tasks | Find, add, update, and delete. **Many at once, without asking** | |
| Contacts | Find, add, edit, and delete | |
| Photos | Search only. Some countries only | Editing, sharing, downloading |
| YouTube and Maps | Public information | Private channel numbers, saved places |
| Canva | Create designs, manage assets, and collaborate | |
| Google Analytics | Read traffic and key numbers | |
| GitHub | Import a repo and ask about the code. **Chats only, not tasks** | Opening issues or pull requests |

Sources: [Workspace actions](https://support.google.com/gemini/answer/17094507), [connected apps](https://support.google.com/gemini/table/17434654)

Google says it asks you to review edits before it changes a **shared** document, spreadsheet, or presentation.

## Custom Apps (MCP)

You can connect other tools with a custom app. Google lists this for people 18 or over in the US, in English, with a personal account.

Be careful. Google says it does not control, monitor, or secure these apps, and that they may receive details from your chat and from other sources. Connect only what you trust. Source: [custom apps](https://support.google.com/gemini/answer/17209137)

No skill in this library needs a custom app.

## Rules for Skill Files

- The main file is named `SKILL.md`.
- The name uses lowercase words with hyphens.
- The description has 1,024 characters or fewer.
- All files together are 100 MB or smaller.
- Scripts cannot use the internet. The skills here have no scripts.
- Hidden files, such as `.DS_Store`, can make an upload fail.

Sources: [upload rules](https://support.google.com/gemini/answer/17094296), [writing skills](https://support.google.com/gemini/answer/17102773)

## Safety Notes From Google

- Gemini's ability to do tasks is experimental, and it can make mistakes.
- Hidden instructions in a website, an email, or a file can mislead an AI agent. This is called prompt injection.
- Do not type sign-in or payment details into a task.
- Do not schedule tasks that you find sensitive. You may not be able to stop them while you are offline.

---

See also: [connector map](connector-map.md) · [approval levels](approval-levels.md) · [troubleshooting](troubleshooting.md)

Back to [Gemini Spark Skills Library](../README.md).
