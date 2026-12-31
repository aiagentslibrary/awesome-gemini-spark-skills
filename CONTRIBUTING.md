# Contributing to Awesome Gemini Spark Skills

Ideas, fixes, and new skills are welcome. This library should stay simple, practical, and easy to scan.

## Three Ways to Help

1. **Tell us about a problem.** [Open an issue](https://github.com/aiagentslibrary/awesome-gemini-spark-skills/issues/new/choose) and say what you typed and what went wrong.
2. **Suggest a skill.** Describe the job, not the solution. "I lose track of who owes me a reply" is a great start.
3. **Send a change.** Follow the steps below.

You do not need to know how to code.

## Is It a Good Fit?

A good skill:

- Does **one job** that people do again and again
- Does something Gemini would not do well without it
- Is not already covered by a skill here. Improving one is better than adding a twin
- Uses only features Google lists. See [compatibility](docs/compatibility.md)
- Asks before it sends, changes, shares, or deletes anything

We say no to skills that send people to a paid product, collect private data, get around a website's rules, or pretend to be someone else.

**Is it about a tool you made or work for?** That is fine. Please tell us. The skill has to be useful without buying anything, and we may write it in a general way.

## Add a Skill

1. Copy the [template](docs/skill-template.md) to `skills/category/spark-your-skill/SKILL.md`. The folder name and the `name:` must match.
2. Fill in every section, in the same order.
3. Add one line to [`scripts/catalog.json`](scripts/catalog.json).
4. Update every list:

   ```bash
   python3 scripts/build_index.py
   ```

5. Check your work:

   ```bash
   python3 scripts/check_skills.py
   ```

6. Run [the five tests](docs/testing-skills.md).
7. Open a pull request, and say what you tested and what you did not.

The scripts need Python 3 and nothing else. If you cannot run them, open the pull request anyway. GitHub runs the check for you.

## Change a Skill

- Keep what already works. Change the part with the problem.
- Do not rename a skill or move its folder. People have saved those links.
- Add a line to the [changelog](CHANGELOG.md).

## Writing Style

- Short sentences and everyday words. Write for a smart beginner.
- Say what to do, not only what to avoid.
- Name the exact app and the exact action.
- Use made-up names and data in examples. Never use a real person's details.
- No promises like "guaranteed" or "100% safe".
- When Google changes something, link to Google's page and add the date you checked.

## Pull Request Checklist

- [ ] The skill does one clear job, and no other skill does it already.
- [ ] The description says what it does, then "Use when".
- [ ] It says what to do when an app or a fact is missing.
- [ ] The approval rules cover every action it could take.
- [ ] Nothing in it is invented, private, or unsupported by Google.
- [ ] `python3 scripts/check_skills.py` passes.

By contributing, you agree that your work is shared under this project's [license](LICENSE). Please also read the [code of conduct](CODE_OF_CONDUCT.md).

---

Back to [Gemini Spark Skills Library](README.md).
