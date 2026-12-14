---
name: weekly-review
description: >-
  Use when the user asks for a weekly review, what is still open, what they have
  forgotten, or to tidy up the tasks in their notes. Finds open and old tasks in
  Markdown files and helps the user decide on each.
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

Without Khudi, use `python3 tools/weekly_review.py` from this layer's folder. Ask which folder holds their notes if you do not know. `--stale-days 30` changes what counts as forgotten.

It exits 0 when it worked, 1 when it could not read or write something, and 2 for a wrong option. On 1 or 2, say what happened. Do not continue with partial results.

## What to hand back

> **12 open, 4 forgotten, 9 finished** in 31 notes. 3 open tasks have no date.
>
> 1. *Renew the domain*, 29 days old (`home.md:14`)
> 2. *Send Jordan the draft*, 22 days old (`work/june.md:8`)
>
> For each: do it this week, give it a new date, or let it go?

Then go through their answers and make only the changes they gave you.

## If Khudi is installed

Follow the user's rules in `<khudi-context>`. They beat anything written here: their week may start on Sunday, or they may hate numbered lists. When they correct how this works, log it with `khudi remember`.
