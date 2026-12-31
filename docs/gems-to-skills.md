# Gems to Skills: Where Your Gemini Gems Went

Google is replacing Gems with skills. For adults with a personal Google Account, Gems were removed on December 17, 2026, and Google says it turns them into skills automatically. Here is how to find yours, fix what did not move, and make them better.

Checked on December 31, 2026, with [Google's page about Gems and skills](https://support.google.com/gemini/answer/18560919). Google may change these dates.

## When Gems Go Away

| Your Account | What Google Says |
|---|---|
| **Personal, 18 or over** | Read only from November 17, 2026. Removed on December 17, 2026 |
| **Personal, under 18** | Later. No date yet |
| **Work, business, or nonprofit** | March 2027 |
| **School or university** | June 2027 |

## Find Your Old Gems

1. On a computer, go to [gemini.google.com](https://gemini.google.com).
2. In the sidebar, open **Customize**, then **Skills**. If you do not see it, select **More** first.
3. Look for your Gem's name. Look under **All**, too. Gems that other people shared with you arrive there turned off, and you need to accept them.
4. Open the skill, read it, and turn it on.

Google's page for work and school accounts says moved Gems arrive as **drafts that are turned off** until you review them. If your skill does nothing, check that first.

## What May Not Have Moved

Google lists files that do not move from a Gem to a skill:

- Audio and video files
- GitHub files
- Older Office files: `.doc`, `.xls`, and `.ppt`
- Zip files and other archives
- The largest files, if all files together are over 100 MB

Skills cannot hold these file types, so save your own copy in a newer format first: a `.doc` as `.docx`, an `.xls` as `.xlsx`, or a zip file as its separate files. Then add it to the skill. For audio and video, add a written transcript instead. Google lists [every file type a skill accepts](https://support.google.com/gemini/answer/17094296).

Skills also do not work yet with some tools that Gems could use, such as Canvas, Deep Research, Guided Learning, and making videos or music.

## Gems and Skills: What Is Different?

| | Gem | Skill |
|---|---|---|
| **How it starts** | You open it on purpose | You call it by name, or Gemini starts it when it fits |
| **Where it works** | In its own chat | In any chat or task |
| **More than one at a time** | No | Yes |
| **From a file** | No | Yes, a `SKILL.md` file |

**The part most people miss:** Gemini reads a skill's **description** to decide when to use it. A Gem did not need that, so a moved Gem may start at the wrong time, or not at all. Fix the description first.

You can make as many skills as you like, and have up to 100 turned on at once.

## Make an Old Gem Better

Copy the text of your moved skill and paste it under this prompt:

```text
This skill came from one of my old Gems. Improve it, but keep its job.

1. Write a description that says what it does, then "Use when" with the words I would really type.
2. Say what to do when an app or a fact is missing.
3. List every action that needs my yes first.
4. Add one short example of a good result.

Keep my own rules and my way of writing. Show me the new version and a list of what you changed. Do not save anything.

[Paste your skill here]
```

Then:

- Check it with [`spark-skill-reviewer`](../skills/research-builder/spark-skill-reviewer/SKILL.md).
- Try [the five tests](testing-skills.md).
- Compare it with the [skill template](skill-template.md).

## Or Start With a Ready-Made Skill

Many Gems did a job that is already covered here. Look for yours in the [skills index](../skills/README.md):

| Your Gem Helped With | Try |
|---|---|
| Emails | [`spark-gmail-command-center`](../skills/google-workspace/spark-gmail-command-center/SKILL.md) |
| Writing and posts | [`spark-content-engine`](../skills/creator-workflows/spark-content-engine/SKILL.md) |
| Notes and documents | [`spark-docs-generator`](../skills/google-workspace/spark-docs-generator/SKILL.md) |
| Research | [`spark-research-brief`](../skills/research-builder/spark-research-brief/SKILL.md) |
| Trips | [`spark-maps-trip-planner`](../skills/research-builder/spark-maps-trip-planner/SKILL.md) |

---

Sources: [Gems to skills](https://support.google.com/gemini/answer/18560919), [skills](https://support.google.com/gemini/answer/17094296), [Gems at work and school](https://knowledge.workspace.google.com/p/gems-migration)

Next: [how to add a skill](install-gemini-skills.md) · [troubleshooting](troubleshooting.md)

Back to [Gemini Spark Skills Library](../README.md).
