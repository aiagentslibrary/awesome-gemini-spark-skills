# ⏰ Gemini Schedule Ideas

Copy-ready prompts for tasks that run by themselves. Each one prepares the work and stops, so nothing is sent or changed while you are away.

## Before You Start

1. Run the skill by hand first. Add a schedule only when you like the result.
2. In Gemini, choose **Task**, paste a prompt, and type `/` to choose the skill.
3. Change the time to fit your plan:

| Your Plan | What You Can Schedule |
|---|---|
| Free or Google AI Plus | Up to once a day, in a general time: overnight, daytime, or evening |
| Google AI Pro or Ultra | An exact time, more than once a day, or when an email or news arrives |

On a free or Plus plan, write "every day in the daytime" instead of "every weekday at 7:00 AM".

Source: [Google's schedules page](https://support.google.com/gemini/answer/17094710), checked on December 31, 2026. More in [compatibility](../docs/compatibility.md#schedules).

---

## Daily

### 🌅 Morning Command Brief

**Skill:** [`spark-daily-brief`](../skills/start-here/spark-daily-brief/SKILL.md)

```text
Every weekday at 7:00 AM, use the spark-daily-brief skill. Review my calendar, important unread emails, open tasks, and recent Drive activity. Give me a short briefing with my top three priorities, blockers, and suggested time blocks. Do not create or move calendar events.
```

### 📬 Inbox Priority Scan

**Skill:** [`spark-gmail-command-center`](../skills/google-workspace/spark-gmail-command-center/SKILL.md)

```text
Every weekday at 11:30 AM, use the spark-gmail-command-center skill. Scan my inbox since the last run for urgent messages, unanswered client emails, deadlines, bills, and scheduling requests. Draft replies in this task when useful. Do not send, label, or archive anything.
```

## Weekly

### 📈 Weekly CEO Dashboard

**Skill:** [`spark-weekly-ceo-dashboard`](../skills/business-workflows/spark-weekly-ceo-dashboard/SKILL.md)

```text
Every Monday at 8:00 AM, use the spark-weekly-ceo-dashboard skill. Summarize last week's key emails, meetings, tasks, documents, deadlines, and follow-ups. Suggest three priorities for this week. Do not create calendar blocks or edit files.
```

### 📣 Weekly Content Engine

**Skill:** [`spark-content-engine`](../skills/creator-workflows/spark-content-engine/SKILL.md)

```text
Every Friday at 10:00 AM, use the spark-content-engine skill. Review my recent notes, saved ideas, and content docs. Suggest next week's themes, hooks, post ideas, and a draft calendar. Do not post anything, and do not create or edit files.
```

### 🧾 Receipt and Invoice Cleanup

**Skill:** [`spark-receipts-invoices`](../skills/business-workflows/spark-receipts-invoices/SKILL.md)

```text
Every Friday at 3:00 PM, use the spark-receipts-invoices skill. Find this week's receipts, invoices, renewal notices, and payment confirmations in Gmail. Show them in a table and suggest rows for my tracker. Do not edit Sheets, move files, or pay anything.
```

### 🔭 Competitor Check

**Skill:** [`spark-competitor-watch`](../skills/marketing-growth/spark-competitor-watch/SKILL.md)

```text
Every Tuesday, use the spark-competitor-watch skill. Compare the pricing pages of [name] and [name] with the baseline in my sheet called [sheet name]. Tell me only what changed, with links. Do not update the sheet.
```

### 🚦 Project Status

**Skill:** [`spark-project-status-report`](../skills/business-workflows/spark-project-status-report/SKILL.md)

```text
Every Thursday, use the spark-project-status-report skill for [project name]. Use the task list in [sheet or folder name]. Show what changed, what is late, and what has no proof. Do not send it to anyone.
```

## Monthly

### 📉 Website Report

**Skill:** [`spark-analytics-report`](../skills/marketing-growth/spark-analytics-report/SKILL.md)

```text
On the first day of each month, use the spark-analytics-report skill. Compare last month with the month before for [website]. Tell me what changed, how sure you are about the reason, and three next steps. Do not create a file.
```

## When an Email Arrives

This type needs Google AI Pro or Ultra.

### 🤝 New Client Inquiry

**Skill:** [`spark-client-intake`](../skills/business-workflows/spark-client-intake/SKILL.md)

```text
Whenever I get an email with the label [label name], use the spark-client-intake skill. Prepare the client summary and a reply draft in this task. Do not send the reply, save the client, or create an event.
```

---

## Keep Schedules Safe

- End each prompt with what Gemini must **not** do.
- Google says to avoid schedules for things you find sensitive. You may not be able to stop them while you are offline.
- Look at your active schedules once a month. Pause the ones you do not read.
- Monitors are not made for fast things, such as ticket sales.

Back to [Gemini Spark Skills Library](../README.md).
