---
name: weekly-review
description: >-
  Use for any question about the tasks or to-dos in someone's notes: a weekly
  review, how many are open, which are old, forgotten, or undated, or ticking
  one off. Finds and counts them exactly in Markdown files, and helps the user
  decide on each.
---
# Weekly review

## Why this exists

Tasks do not get lost because people are careless. They get lost because last month's note is closed. A weekly review opens those notes again and asks one kind question about each old task: *is this still yours?*

The usual AI mistake is to read a few files, miss the rest, and present a confident list. The other is to hand over forty tasks and call it a review. So the tool does the counting, and you do the thinking.

## What must always hold

- Run the tool first. Never list or count tasks from memory or from reading files yourself.
- Never change, tick off, or delete a task in the user's notes unless they say so for that task.
- Do not save a report until the user agrees. `--go` saves it in their own private folder, which `khudi layer data weekly-review` shows. Nothing of theirs is ever saved in this layer.
- Show at most seven forgotten tasks at a time, oldest first. Say how many more there are.
- "Forgotten" means an open task whose own date is 14 or more days old. A task without a date is open, not forgotten: say how many have none.
- Letting go is a good result. Never sound disappointed.

## How to run it

```bash
khudi run weekly-review <folder-or-file> --format json
khudi run weekly-review <folder-or-file> --go   # after the user agrees
```

Without Khudi, use `python3 tools/weekly_review.py` from this layer's folder. If they did not name a folder, look first: list the current folder, and use the one that holds Markdown notes. Ask only if there is none, or if two could be meant. `--stale-days 30` changes what counts as forgotten.

It exits 0 when it worked, 1 when it could not read or write something, and 2 for a wrong option. On 1 or 2, say what happened. Do not continue with partial results.

## What to hand back

Open with the real counts from the tool, then the tasks:

> **[number] open, [number] finished** in [number] notes. Of the open ones, [number] are forgotten (dated two weeks ago or more), and [number] have no date.
>
> 1. *[oldest task]*, [number] days old (`[file]:[line]`)
> 2. *[next oldest]*, [number] days old (`[file]:[line]`)
>
> For each: do it this week, give it a new date, or let it go?

If they asked something narrower, such as which tasks have no date, answer that and skip the rest.

Then go through their answers and make only the changes they gave you.

## If Khudi is installed

Follow the user's rules in `<khudi-context>`. They beat anything written here: their week may start on Sunday, or they may hate numbered lists. When they correct how this works, log it with `khudi remember`.
