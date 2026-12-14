# weekly-review

Finds the open and forgotten tasks in your Markdown notes, so your AI can help you decide what to do with each: do it, move it, or let it go.

It is also the example layer for [Khudi](https://github.com/dsqstudio/khudi): small enough to read in five minutes, and real enough to use.

## Install

```bash
khudi layer add dsqstudio/khudi-layer-example
```

## Use

Ask your AI: *"Do my weekly review."*

Or run the tool yourself. It only looks, until you add `--go`:

```bash
khudi run weekly-review ~/notes
khudi run weekly-review ~/notes --go
```

A task is any line like `- [ ] Call the plumber (2026-05-01)`. One with a date 14 or more days old counts as forgotten. Change that with `--stale-days`.

## What is in here

```text
layer.toml                       name, description, programs it needs
skills/weekly-review/SKILL.md    for the AI: why, limits, how, what to hand back
tools/weekly_review.py           the part that must be exact
tests/test_weekly_review.py      proof that it works
```

A skill alone can tell an AI to look for old tasks. It will read some files, miss others, and sound sure of itself. The tool counts them the same way every time. That is why a layer holds both.

## What you get, and what stays yours

| | Here | Who has it |
|---|---|---|
| **The method** | How to run a review, and the tool that counts | Everyone who adds this layer |
| **Your taste** | "My week starts on Sunday" | Only you, in your Khudi log |
| **Your results** | Your reports | Only you. `khudi layer data weekly-review` shows the folder |

That is why a layer can be shared without sharing your life.

## Make your own

You do not need to copy this one. Run `khudi layer new my-layer`, or ask your AI: *"Turn this into a layer I can share."* The whole story is in [Make and share a layer](https://dsqstudio.github.io/khudi/05-layers.html).

## Without Khudi

Copy `skills/weekly-review/` into your AI app's skills folder, and run `python3 tools/weekly_review.py ~/notes`.

Made by [dsq.studio](https://dsq.studio). [MPL-2.0](LICENSE).
