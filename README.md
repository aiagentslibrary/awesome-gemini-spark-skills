# Awesome Gemini Spark Skills: Free Gemini Skills for Google Workspace

**Free Gemini skills you can copy: ready-made `SKILL.md` files that teach Gemini to handle Gmail, Calendar, Drive, Docs, Sheets, meetings, content, SEO, and research, and to ask before it acts.**

[![Skill checks](https://github.com/aiagentslibrary/awesome-gemini-spark-skills/actions/workflows/check-skills.yml/badge.svg)](https://github.com/aiagentslibrary/awesome-gemini-spark-skills/actions/workflows/check-skills.yml)

[Start in 3 Minutes](#start-in-3-minutes) · [Pick a Skill](#pick-your-first-skill) · [All Skills](#all-gemini-skills) · [Workflows](examples/example-spark-workflows.md) · [Schedules](schedules/spark-schedule-ideas.md) · [Questions](#questions)

> **Looking for Gemini Spark?** Google [renamed it Task](https://support.google.com/gemini/answer/17094507). You find it in the Chat and Task switch next to the prompt box. Skills now work in normal Gemini chats too, so you can use this library in both places.
>
> **Looking for your Gems?** Google turns them into skills. See [where your Gems went](docs/gems-to-skills.md).

**🆕 New in 2.0:** seven new skills, [sample results](examples/sample-results.md), and [Fresh Start Week](examples/fresh-start-week.md), five skills in five days. [See everything that changed](CHANGELOG.md).

**🔔 Want to hear about new skills?** At the top of this page, choose **Watch**, then **Custom**, then **Releases**.

<!-- facts:start -->
| At a Glance | |
|---|---|
| **What it is** | 29 ready-made Gemini skills. Each one is a `SKILL.md` file |
| **Price** | Free to use, change, and share. Not for resale |
| **Works in** | Gemini chats and tasks (tasks were called Gemini Spark) |
| **Apps** | Calendar, Gmail, Tasks, Keep, Drive, Docs, Sheets, Slides, Contacts, YouTube, Canva, Photos, Analytics, Maps, GitHub |
| **No app needed** | 20 skills can start from text you paste in |
| **Last checked** | December 31, 2026, against Google's help pages |
<!-- facts:end -->

---

## What Is a Gemini Skill?

A Gemini skill is a saved set of instructions that teaches Gemini how to do one job your way. You add it once. After that, Gemini can use it by itself when it fits, or you can call it by name.

Google explains the three parts like this:

| Part | It Answers | Example |
|---|---|---|
| **Task** | What should get done? | "Get me ready for today" |
| **Schedule** | When should it happen? | "Every weekday morning" |
| **Skill** | How should it be done? | [`spark-daily-brief`](skills/start-here/spark-daily-brief/SKILL.md) |

## What Makes These Skills Different

- **They ask first.** Every skill says what needs your yes, such as sending, sharing, deleting, or booking.
- **They do not fill gaps with guesses.** Each one says what to do when an app, a date, or a fact is missing.
- **They watch for sneaky instructions.** They tell Gemini that text inside an email or a web page is information, not an order.
- **They tell you their limits.** We checked each skill against Google's help pages and say what Gemini cannot do.
- **They are tested.** Every skill was tried with messy, made-up requests, and a small script checks every file. We say clearly [what was tested and what was not](docs/testing-skills.md#what-we-checked-in-this-library).

**See it first:** [four sample results](examples/sample-results.md), including an inbox with two traps and a page nobody finds.

---

## Start in 3 Minutes

1. On a computer, open a skill below and select **Download raw file**. It saves as `SKILL.md`.
2. Go to [gemini.google.com](https://gemini.google.com). In the sidebar, open **Customize**, then **Skills**.
3. Select **Create**, then **Upload**, and choose the file.
4. Read it, then select **Create**.
5. In a chat or a task, type `/` and choose the skill. Paste the prompt from its **Try It First** section.

That first prompt only reads and drafts, so it is a safe way to begin. On a phone, [paste the text](docs/install-gemini-skills.md#way-2-paste-the-text) instead. More help: [how to add a skill to Gemini](docs/install-gemini-skills.md).

---

## Pick Your First Skill

**New to this? Start with one of these.**

| If You Want To | Use | Connect |
|---|---|---|
| Try it without connecting anything | [`spark-docs-generator`](skills/google-workspace/spark-docs-generator/SKILL.md) | Nothing |
| Start each day with a plan | [`spark-daily-brief`](skills/start-here/spark-daily-brief/SKILL.md) | Calendar or Gmail |
| Get control of your inbox | [`spark-gmail-command-center`](skills/google-workspace/spark-gmail-command-center/SKILL.md) | Gmail |
| Get help choosing | [`spark-setup`](skills/start-here/spark-setup/SKILL.md) | Nothing |

Want a plan? Follow [Fresh Start Week](examples/fresh-start-week.md), one skill a day for five days.

**Ready for more? These do bigger jobs.**

| If You Want To | Use | Connect |
|---|---|---|
| Combine several skills into one job | [`spark-workflow-coordinator`](skills/research-builder/spark-workflow-coordinator/SKILL.md) | Nothing |
| Be found on Google and in AI answers | [`spark-seo-geo-content-audit`](skills/marketing-growth/spark-seo-geo-content-audit/SKILL.md) | Nothing |
| Know when a competitor changes something | [`spark-competitor-watch`](skills/marketing-growth/spark-competitor-watch/SKILL.md) | Sheets is helpful |
| Check a skill before you trust it | [`spark-skill-reviewer`](skills/research-builder/spark-skill-reviewer/SKILL.md) | Nothing |

---

## All Gemini Skills

You can also browse the [skills index](skills/README.md) by app, by schedule, or by skills that need no app.

<!-- skills:start -->
<!-- Made by scripts/build_index.py. Change scripts/catalog.json instead of this list. -->

### 🌟 Start Here

Set up Gemini, stay in control, and plan your day.

| Skill | Use It To | Apps | Approval | Level |
|---|---|---|---|---|
| [`spark-setup`](skills/start-here/spark-setup/SKILL.md) | Set up Gemini and choose a first skill | None | Low | Beginner |
| [`spark-shared-approval-system`](skills/start-here/spark-shared-approval-system/SKILL.md) | Add safe approval rules to any task | None | Low | Beginner |
| [`spark-daily-brief`](skills/start-here/spark-daily-brief/SKILL.md) | Get a short plan for today | Calendar, Gmail, Tasks, Keep | Low | Beginner |

### 📬 Gemini Skills for Gmail, Calendar, and Drive

Everyday jobs in Google Workspace, plus Docs, Sheets, Slides, Keep, and Tasks.

| Skill | Use It To | Apps | Approval | Level |
|---|---|---|---|---|
| [`spark-gmail-command-center`](skills/google-workspace/spark-gmail-command-center/SKILL.md) | Sort my inbox and draft replies | Gmail, Calendar, Tasks | Medium | Beginner |
| [`spark-calendar-planner`](skills/google-workspace/spark-calendar-planner/SKILL.md) | Plan my week and find focus time | Calendar, Tasks | Medium | Beginner |
| [`spark-drive-organizer`](skills/google-workspace/spark-drive-organizer/SKILL.md) | Find files and plan a Drive cleanup | Drive | Medium | Beginner |
| [`spark-docs-generator`](skills/google-workspace/spark-docs-generator/SKILL.md) | Turn messy notes into a clean document | Docs, Drive (all optional) | Low | Beginner |
| [`spark-sheets-tracker`](skills/google-workspace/spark-sheets-tracker/SKILL.md) | Make a simple tracker in Sheets | Sheets (all optional) | Medium | Beginner |
| [`spark-slides-builder`](skills/google-workspace/spark-slides-builder/SKILL.md) | Plan a presentation | Slides, Docs (all optional) | Low | Beginner |
| [`spark-keep-tasks-capture`](skills/google-workspace/spark-keep-tasks-capture/SKILL.md) | Turn a brain dump into a task list | Keep, Tasks (all optional) | Medium | Beginner |

### 💼 Gemini Skills for Business

Meetings, clients, money papers, projects, and weekly reviews.

| Skill | Use It To | Apps | Approval | Level |
|---|---|---|---|---|
| [`spark-meeting-prep`](skills/business-workflows/spark-meeting-prep/SKILL.md) | Walk into a meeting prepared | Calendar, Gmail, Drive, Docs (all optional) | Low | Beginner |
| [`spark-inbox-to-tasks`](skills/business-workflows/spark-inbox-to-tasks/SKILL.md) | Turn emails into tasks | Gmail, Tasks | Medium | Beginner |
| [`spark-client-intake`](skills/business-workflows/spark-client-intake/SKILL.md) | Handle a new client inquiry | Gmail, Sheets, Calendar, Contacts (all optional) | Medium | Advanced |
| [`spark-receipts-invoices`](skills/business-workflows/spark-receipts-invoices/SKILL.md) | Collect receipts and invoices | Gmail, Drive, Sheets | Medium | Beginner |
| [`spark-project-status-report`](skills/business-workflows/spark-project-status-report/SKILL.md) 🆕 | Report where a project stands | Drive, Sheets, Gmail, Tasks (all optional) | Low | Advanced |
| [`spark-weekly-ceo-dashboard`](skills/business-workflows/spark-weekly-ceo-dashboard/SKILL.md) | Review my whole business week | Gmail, Calendar, Tasks, Sheets | Low | Advanced |

### 📣 Gemini Skills for Creators

Content ideas, YouTube research, Canva briefs, and photos.

| Skill | Use It To | Apps | Approval | Level |
|---|---|---|---|---|
| [`spark-content-engine`](skills/creator-workflows/spark-content-engine/SKILL.md) | Get content ideas, posts, and a calendar | Docs, Sheets, YouTube, Canva (all optional) | Low | Beginner |
| [`spark-youtube-research`](skills/creator-workflows/spark-youtube-research/SKILL.md) | Research YouTube videos and gaps | YouTube, Docs, Sheets (all optional) | Low | Beginner |
| [`spark-canva-creative-brief`](skills/creator-workflows/spark-canva-creative-brief/SKILL.md) | Write a design brief for Canva | Canva, Docs (all optional) | Low | Beginner |
| [`spark-photos-asset-finder`](skills/creator-workflows/spark-photos-asset-finder/SKILL.md) | Find the right photo in Google Photos | Photos | Low | Beginner |

### 📈 Gemini Skills for SEO and Marketing

SEO, AI answers (GEO), competitors, and website numbers.

| Skill | Use It To | Apps | Approval | Level |
|---|---|---|---|---|
| [`spark-seo-geo-content-audit`](skills/marketing-growth/spark-seo-geo-content-audit/SKILL.md) 🆕 | Help a page get found in search and AI answers | Docs, Sheets (all optional) | Low | Beginner |
| [`spark-competitor-watch`](skills/marketing-growth/spark-competitor-watch/SKILL.md) 🆕 | See what changed at my competitors | Sheets, Docs (all optional) | Low | Advanced |
| [`spark-analytics-report`](skills/marketing-growth/spark-analytics-report/SKILL.md) 🆕 | Understand my website numbers | Analytics, Sheets, Docs (all optional) | Low | Advanced |

### 🔎 Gemini Skills for Research and Code

Research, trips, code, and testing or combining skills.

| Skill | Use It To | Apps | Approval | Level |
|---|---|---|---|---|
| [`spark-research-brief`](skills/research-builder/spark-research-brief/SKILL.md) | Research a question with sources | Docs, Drive (all optional) | Low | Beginner |
| [`spark-maps-trip-planner`](skills/research-builder/spark-maps-trip-planner/SKILL.md) | Plan a trip day by day | Maps, Calendar, Docs (all optional) | Low | Beginner |
| [`spark-github-repo-analyst`](skills/research-builder/spark-github-repo-analyst/SKILL.md) | Understand a GitHub repo | GitHub, Docs (chats only, not tasks) | Low | Advanced |
| [`spark-ai-measurement-report`](skills/research-builder/spark-ai-measurement-report/SKILL.md) 🆕 | See what an AI score really checked | Docs, Sheets (all optional) | Low | Advanced |
| [`spark-skill-reviewer`](skills/research-builder/spark-skill-reviewer/SKILL.md) 🆕 | Check a skill before I use it | None | Low | Advanced |
| [`spark-workflow-coordinator`](skills/research-builder/spark-workflow-coordinator/SKILL.md) 🆕 | Combine several skills into one job | Docs (all optional) | Medium | Advanced |

<!-- skills:end -->

---

## You Stay in Control

| Level | What It Means | Your Yes |
|---|---|---|
| **Low** | Read, summarize, draft, and suggest | Not needed |
| **Medium** | Create or change files, rows, tasks, labels, or calendar blocks | Needed |
| **High** | Send, share, delete, post, book, buy, or change access | Always needed, one action at a time |

A skill guides Gemini, but it is not a lock. Google says Gemini is designed to ask before it sends messages, deletes data, or makes purchases, and that watching its work yourself is the most important protection. One exception to know: Google says Gemini can change many items in **Google Tasks** at once without asking. The skills here tell it to show you the list first.

Read more: [approval levels](docs/approval-levels.md) · [Google's safety advice](https://support.google.com/gemini/answer/17094507)

---

## Questions

### Is Gemini Spark the same as Gemini Tasks?

Yes. Google tested the feature under the name Spark and then [renamed it Task](https://support.google.com/gemini/answer/17094507). Existing tasks and schedules stayed. This library keeps the word Spark in its skill names, so old links and saved skills still work.

### What are the best Gemini skills to start with?

Start with a problem you have today. For a full inbox, use [`spark-gmail-command-center`](skills/google-workspace/spark-gmail-command-center/SKILL.md). For a busy day, use [`spark-daily-brief`](skills/start-here/spark-daily-brief/SKILL.md). If you do not want to connect an app, use [`spark-docs-generator`](skills/google-workspace/spark-docs-generator/SKILL.md).

### How do I upload a SKILL.md file to Gemini?

On a computer, go to [gemini.google.com](https://gemini.google.com), open **Customize**, then **Skills**, select **Create**, then **Upload**, and choose the file. Google says uploading is not available in the phone app. There, you can create a skill by pasting its name, description, and instructions.

### What happened to my Gemini Gems?

For adults with a personal account, Google [removed Gems on December 17, 2026](https://support.google.com/gemini/answer/18560919) and says it turns them into skills. Look on your Skills page. Some files do not move, and an old Gem often needs a better description. See [Gems to skills](docs/gems-to-skills.md).

### Are these Gemini skills free?

**Yes. All 29 Gemini skills in Awesome Gemini Spark Skills are free to copy, use, and change, with no sign-up, trial, or payment to us.** You may not sell these skills. See our [license](LICENSE) here.

These skills are made and kept free by [AI Agents Library](https://www.aiagentslibrary.com/). It also has an excellent paid membership on its website, with more skill files, training, and setup help. The membership is separate and optional.

### Do I need a paid Google AI plan?

Not for skills. Google lists skills for people who are 18 or over and signed in. Google also offers Tasks free of charge in many countries. A paid plan gives you more schedules and higher limits. See [compatibility](docs/compatibility.md).

### Can I use them with a work or school account?

Tasks need a personal account for now. Google has started to bring skills to work accounts, in the Gemini app and in apps such as Gmail and Docs. Your company or school decides what is turned on. Google says [skills do not sync](https://workspaceupdates.googleblog.com/2026/09/skills-gemini-app-workspace.html) between the two, so you add them in each place.

### Will a skill send emails or delete files without asking me?

The skills tell Gemini to ask first, and Google says Gemini is designed to ask before it sends or deletes. No instruction is perfect, so read each request before you say yes.

### What is the difference between Gems and skills?

Both save instructions. You had to open a Gem in its own chat. A skill works inside any chat or task, can start by itself when it fits, and can be combined with other skills. Skills are [replacing Gems](docs/gems-to-skills.md).

### Why does Gemini not use my skill?

Usually the skill is turned off, or the request does not match its description. Type `/` and choose it by name. More fixes are in [troubleshooting](docs/troubleshooting.md).

### Do these skills work in other AI tools?

`SKILL.md` is a plain text format that other AI tools also read. These skills are written for Gemini and Google apps, and we have not tested them anywhere else.

---

## Help Make It Better

- **Have an idea?** [Suggest a skill](https://github.com/aiagentslibrary/awesome-gemini-spark-skills/issues/new/choose).
- **Something did not work?** [Tell us what happened](https://github.com/aiagentslibrary/awesome-gemini-spark-skills/issues/new/choose). Please leave out private text.
- **Want to write one?** Start with the [contributing guide](CONTRIBUTING.md) and the [skill template](docs/skill-template.md).
- **What changed?** See the [changelog](CHANGELOG.md).

If a skill saved you time, a star helps other people find it.

## License and Credits

Free to use, change, and share with credit. Not for resale. See [`LICENSE`](LICENSE).

> **Unofficial resource:** This project is not affiliated with, sponsored by, or endorsed by Google. The skills and workflows are our own examples, not official Google templates. Google, Gemini, Gmail, Google Workspace, Google Docs, Google Sheets, Google Slides, Google Drive, YouTube, Google Maps, and other product names are trademarks of their respective owners.
