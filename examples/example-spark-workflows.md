# Example Gemini Workflows

Copy-ready prompts for real jobs with Gmail, Calendar, Drive, Docs, Sheets, and more. The first part uses one skill at a time. The second part puts several skills together.

These are our own examples, not official Google templates. [Add the skill](../docs/install-gemini-skills.md) first, then paste the prompt.

**Jump to:** [One skill](#one-skill-at-a-time) · [Several skills](#several-skills-together) · [What a result looks like](sample-results.md)

---

## One Skill at a Time

### 1. Daily Business Brief

**Apps:** Gmail, Calendar, Drive, Tasks  
**Skill:** [`spark-daily-brief`](../skills/start-here/spark-daily-brief/SKILL.md)

```text
Use the spark-daily-brief skill. Review my Gmail, Calendar, recent Drive activity, and open tasks. Create a short daily business brief with priorities, meetings, urgent emails, follow-ups, and suggested next actions. Do not send emails, change calendar events, or edit files without approval.
```

### 2. Inbox to Task List

**Apps:** Gmail, Tasks  
**Skill:** [`spark-inbox-to-tasks`](../skills/business-workflows/spark-inbox-to-tasks/SKILL.md)

```text
Use the spark-inbox-to-tasks skill. Review my unread and important emails from the last 48 hours. Extract action items, group them by urgency, and draft a prioritized task list. Show me the list before you create any tasks.
```

### 3. Meeting Prep

**Apps:** Calendar, Gmail, Docs, Drive  
**Skill:** [`spark-meeting-prep`](../skills/business-workflows/spark-meeting-prep/SKILL.md)

```text
Use the spark-meeting-prep skill for my next meeting. Review the calendar event, related emails, and recent documents. Create a brief with context, agenda suggestions, open questions, and follow-up items from past conversations. Ask before editing or sharing anything.
```

### 4. Weekly Content Calendar

**Apps:** YouTube, Docs, Sheets  
**Skill:** [`spark-content-engine`](../skills/creator-workflows/spark-content-engine/SKILL.md)

```text
Use the spark-content-engine skill. Create a weekly content calendar from my recent ideas and saved notes. Organize the ideas into hooks, post formats, captions, and design briefs. Ask before posting or creating public assets.
```

### 5. Client Intake Summary

**Apps:** Gmail, Sheets, Calendar  
**Skill:** [`spark-client-intake`](../skills/business-workflows/spark-client-intake/SKILL.md)

```text
Use the spark-client-intake skill. Review the latest client inquiry emails and organize each one into a simple summary. Include business type, need, urgency, missing details, suggested reply, and next step. Ask before replying or adding calendar events.
```

### 6. Google Drive Cleanup

**Apps:** Drive  
**Skill:** [`spark-drive-organizer`](../skills/google-workspace/spark-drive-organizer/SKILL.md)

```text
Use the spark-drive-organizer skill on my folder called [folder name]. Suggest a cleaner folder structure. Point out possible duplicates, old drafts, unclear file names, and files that belong together. Do not move, delete, rename, or share files without approval.
```

### 7. Weekly CEO Dashboard

**Apps:** Gmail, Calendar, Sheets, Tasks  
**Skill:** [`spark-weekly-ceo-dashboard`](../skills/business-workflows/spark-weekly-ceo-dashboard/SKILL.md)

```text
Use the spark-weekly-ceo-dashboard skill. Create a weekly business dashboard from my emails, meetings, tasks, and my tracker called [sheet name]. Summarize wins, blockers, missed follow-ups, money and admin items, and priorities for next week. Ask before changing any source files.
```

### 8. SEO and GEO Page Check

**Apps:** None needed  
**Skill:** [`spark-seo-geo-content-audit`](../skills/marketing-growth/spark-seo-geo-content-audit/SKILL.md)

```text
Use the spark-seo-geo-content-audit skill on this page: [link]. It should be found by people who search for [phrase]. Give me the top five fixes, a new title and description, and an opening that answers the question. Do not change the page.
```

### 9. Client-Ready Project Update

**Apps:** Drive, Sheets  
**Skill:** [`spark-project-status-report`](../skills/business-workflows/spark-project-status-report/SKILL.md)

```text
Use the spark-project-status-report skill for [project name]. Use the plan in [file name]. Make two versions: one for my team, and one for the client without budgets or private comments. Do not send anything.
```

---

## Several Skills Together

Google says you can use more than one skill in a task. Start with one skill's result, check it, and then go on. [`spark-workflow-coordinator`](../skills/research-builder/spark-workflow-coordinator/SKILL.md) can plan it for you.

### From Question to Published Post

**Order:** research → content → design

```text
Use the spark-workflow-coordinator skill to plan this job:
1. spark-research-brief: research [question] with 5 sources and dates.
2. spark-content-engine: turn the 3 strongest findings into a carousel and an email.
3. spark-canva-creative-brief: write the design brief for the carousel.
Show me the plan first. Stop after every step so I can check it.
```

### From New Inquiry to First Call

**Order:** client intake → calendar → meeting prep

```text
Use the spark-workflow-coordinator skill to plan this job:
1. spark-client-intake: summarize the newest inquiry and draft a reply.
2. spark-calendar-planner: find three times next week for a 30-minute call.
3. spark-meeting-prep: prepare a one-page brief for the call.
Put the three times into the reply draft. Do not send it or create an event until I say yes to each one.
```

### Fix a Page That Lost Readers

**Order:** numbers → page check → new text

```text
Use the spark-workflow-coordinator skill to plan this job:
1. spark-analytics-report: compare the last 28 days with the 28 days before, and find the page that lost the most readers.
2. spark-seo-geo-content-audit: audit that page.
3. spark-docs-generator: write the improved version as a draft.
Keep guesses marked as guesses. Do not edit the live page.
```

### Friday Close

**Order:** money papers → project → week

```text
Use the spark-workflow-coordinator skill to plan this job:
1. spark-receipts-invoices: list this week's receipts and invoices.
2. spark-project-status-report: check [project name].
3. spark-weekly-ceo-dashboard: put it all into one weekly summary.
Read only. Do not change, send, or pay anything.
```

---

## Write Your Own Prompt

A good prompt has four parts:

1. **The skill:** "Use the spark-... skill"
2. **Where to look:** one folder, one week, or one thread
3. **What you want back:** a table, a draft, or a list
4. **What not to do:** "Do not send or change anything"

---

See also: [schedule ideas](../schedules/spark-schedule-ideas.md) · [all skills](../skills/README.md)

Back to [Gemini Spark Skills Library](../README.md).
