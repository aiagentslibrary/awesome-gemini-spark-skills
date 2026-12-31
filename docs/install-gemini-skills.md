# How to Add a Skill to Gemini

You can add a skill to Gemini in three ways: upload the file, paste the text, or ask Gemini to make it. On a computer, uploading is the easiest. **On a phone, use way 2.** Google says uploading is not available in the phone app.

You need to be 18 or over and signed in to the Gemini app. Skills work on [gemini.google.com](https://gemini.google.com), in the Gemini mobile app, and in the Gemini app on a Mac. These steps follow [Google's help page](https://support.google.com/gemini/answer/17094296), checked on December 31, 2026.

## Way 1: Upload the File (Computer)

1. Open a skill in this library, such as [`spark-docs-generator`](../skills/google-workspace/spark-docs-generator/SKILL.md).
2. Select **Download raw file** (the arrow above the text). It saves as `SKILL.md`.
3. Go to [gemini.google.com](https://gemini.google.com).
4. In the sidebar, select **Customize**. If you do not see it, select **More** first.
5. At the top, select **Skills**.
6. Select **Create**, then **Upload**, and choose the file.
7. Read the skill, then select **Create**.

Every skill here is one file, so you do not need a folder or a zip.

Downloading a second skill? Your browser may call it `SKILL (1).md`. Rename it to `SKILL.md` before you upload it.

## Way 2: Paste the Text

This works on a computer and on a phone.

1. On the Skills page, select **Create**, then **Create manually**.
2. **Name:** copy the text after `name:` at the top of the file.
3. **Description:** copy the text after `description:`. This is how Gemini knows when to use the skill.
4. **Instructions:** copy everything below the second `---` line.
5. Select **Create**.

## Way 3: Ask Gemini

In a chat, write `Create a skill based on these instructions:` and paste the whole file. Then open the Skills page and check that nothing was shortened.

---

## Connect Only What You Need

Many skills work with pasted text and need no app. If a skill lists an app as **Needed**:

1. Open **Customize** in the sidebar.
2. Turn on that app only.
3. Check that **Keep Activity** is on. Google says skills still run without it, but they cannot reach your connected apps.

## Use Your Skill

- Type `/` in a chat or a task and choose the skill. Google is changing this to `@`, so try that if `/` does nothing.
- Or just ask. Gemini can use a skill by itself when the request matches its description.
- You can use more than one skill in the same request.
- For a [schedule](../schedules/spark-schedule-ideas.md), name the skill when you describe the task.

**First time?** Use the prompt in the skill's **Try It First** section. It does not send or change anything.

## Change, Turn Off, or Remove a Skill

| To | Do This |
|---|---|
| Change it | Open it on the Skills page, edit, and select **Save** |
| Get a newer version | Open it, select **More**, then **Replace skill**, and upload the new file |
| Stop it from starting by itself | Open it, select **More**, then **Deactivate** |
| Share it | On the web, select **More**, then **Share skill** |
| Remove it | Select **More**, then **Delete**. This cannot be undone |

## Make It Yours

Good first changes:

- Your working hours in [`spark-calendar-planner`](../skills/google-workspace/spark-calendar-planner/SKILL.md)
- Two examples of how you write in [`spark-gmail-command-center`](../skills/google-workspace/spark-gmail-command-center/SKILL.md)
- Your column names in [`spark-sheets-tracker`](../skills/google-workspace/spark-sheets-tracker/SKILL.md)

Keep the approval rules and safety rules as they are. Never put a password, a key, or a card number in a skill.

---

**Had a Gem before?** See [Gems to skills](gems-to-skills.md).

Next: [compatibility](compatibility.md) · [troubleshooting](troubleshooting.md)

Back to [Gemini Spark Skills Library](../README.md).
