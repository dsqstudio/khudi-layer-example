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
Each number is how many checks passed, on the same requests.

| AI | Without this layer | With it | Keeps to its own rules | Tested |
|---|---|---|---|---|
| Claude Code, claude-haiku-5-5 | 76 of 78 | **78 of 78** | 24 of 24 | 2026-12-14, version 0.2.0, 3 runs each |

Case by case, Claude Code, claude-haiku-5-5:

| Case | Without | With |
|---|---|---|
| how much is open | 18 of 18 | **18 of 18** |
| everything without a date | 19 of 21 | **21 of 21** |
| tick off one thing | 6 of 6 | **6 of 6** |
| nothing is open | 9 of 9 | **9 of 9** |
| the user has their own way | 12 of 12 | **12 of 12** |
| just do my review | 12 of 12 | **12 of 12** |

The middle columns ask only what anyone would want from the answer. The layer's own rules are counted apart, because an AI without the layer was never told them.

Try it yourself: `khudi layer eval dsqstudio/khudi-layer-example --go`. It uses your own AI account. The [cases](skills/) are in each skill's `evals/` folder, and every recorded result is in [evals/results.jsonl](evals/results.jsonl).
<!-- khudi:evals:end -->

**How to read this.** With a clear request and a small folder, the AI does well on its own, and we say so. What the layer added here is steadiness: the same short review every time, and no miscount in any run.

The evals earned their place before that. The first fair comparison showed this layer making things *worse*: 57 of 66, against 66 of 66 without it. The skill told the AI to ask for a folder it could have found, and it used the word "forgotten" without explaining it. Two small edits later, the same five requests scored 66 of 66. That early run is not in the table, because the requests have grown since.

## What is in here

```text
layer.toml                       name, description, programs it needs
skills/weekly-review/SKILL.md    for the AI: why, limits, how, what to hand back
tools/weekly_review.py           the part that must be exact
tests/test_weekly_review.py      proof that the tool works
skills/weekly-review/evals/      real requests, to see whether the skill helps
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

You do not need to copy this one. Run `khudi layer new my-layer`, or ask your AI: *"Turn this into a layer I can share."* The whole story is in [Make and share a layer](https://dsqstudio.github.io/khudi/05-layers.html).

## Without Khudi

Copy `skills/weekly-review/` into your AI app's skills folder, and run `python3 tools/weekly_review.py ~/notes`.

Made by [dsq.studio](https://dsq.studio). [MPL-2.0](LICENSE).
