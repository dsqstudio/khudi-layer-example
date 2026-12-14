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

## Does it help?

<!-- khudi:evals:start -->
We gave an AI the same requests with this layer and without it, and checked every answer.

| AI | Without this layer | With it | |
|---|---|---|---|
| Claude Code, claude-haiku-5-5 | 91 of 93 | 92 of 93 | No clear difference |

<details><summary>Each request, and how this was tested</summary>

| Request, claude-haiku-5-5 | Without | With |
|---|---|---|
| how much is open | 18 of 18 | 17 of 18 |
| everything without a date | 21 of 21 | 21 of 21 |
| tick off one thing | 5 of 6 | 6 of 6 |
| nothing is open | 9 of 9 | 9 of 9 |
| the user has their own way | 11 of 12 | 12 of 12 |
| just do my review | 12 of 12 | 12 of 12 |
| half a year of notes | 15 of 15 | 15 of 15 |

- Tested on 2026-12-14: version 0.2.0, Claude Code 2.1.346 on Linux. Each request was asked 3 time(s) each way. claude-sonnet-5-5 graded the answers, without knowing which was which.
- The AI used the skill when it should: 21 of 21.
- It kept to the layer's own rules: 25 of 27. These are counted apart, because the AI without the layer was never told them.
- An answer took 15 seconds without the layer, and 13 with it.
- "Clearly" means that chance alone would do this at most 1 time in 20. The author could see these requests while working on the layer, so your own are the better test.
- The requests are in each skill's `evals/` folder under [skills](skills/), and every recorded result is in [evals/results.jsonl](evals/results.jsonl).

</details>

Try it yourself, on your own AI account:

```bash
khudi layer add dsqstudio/khudi-layer-example
khudi test dsqstudio/khudi-layer-example --go --app claude --model claude-haiku-5-5
```
<!-- khudi:evals:end -->

**What this tells you.** The AI in this test already handles a weekly review well, so the layer makes no clear difference overall. Its tool earns its place on longer notes. In an earlier round, the same AI miscounted half a year of notes in two of its three answers without the layer, and got them right with it. Three answers are too few to be sure, so try it on your own notes.

The tests have been more useful for improving the layer than for praising it. An early version made the AI worse, because the skill told it to ask for a folder it could have found, and never explained what it meant by "forgotten". Later, a test showed that the AI sometimes didn't open the skill at all, because the description left out half of what it can do. Each of those took a couple of sentences to fix. (Those first rounds used fewer requests, so they aren't in the table.)

## What is in here

```text
layer.toml                       name, description, programs it needs
skills/weekly-review/SKILL.md    for the AI: why, limits, how, what to hand back
tools/weekly_review.py           the part that must be exact
tests/test_weekly_review.py      proof that the tool works
skills/weekly-review/evals/      real requests, to test whether it helps
evals/results.jsonl              every recorded result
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

You do not need to copy this one. Run `khudi layer new my-layer`, or ask your AI: *"Turn this into a layer I can share."* The whole story is in [Make and share a layer](https://dsqstudio.github.io/khudi/06-layers.html).

## Without Khudi

Copy `skills/weekly-review/` into your AI app's skills folder, and run `python3 tools/weekly_review.py ~/notes`.

Made by [dsq.studio](https://dsq.studio). [MPL-2.0](LICENSE).
