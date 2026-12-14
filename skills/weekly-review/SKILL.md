---
name: weekly-review
description: Run a deterministic weekly Markdown review over open action items and stale tasks using the layer's weekly_review.py tool.
---

# Weekly Review

Use this skill when the user asks for a weekly task review, wants to spot stale open checkboxes in Markdown notes, or asks to generate a weekly summary report.

## State of Mind

* **Measure, then talk.** Scan Markdown checkboxes deterministically with the Python tool before summarising or guessing what is overdue.
* **Dry-run first.** Read-only JSON inspection is the default; never write a summary report to disk until the user explicitly confirms the destination path.
* **Actionable over exhaustive.** Highlight what is stale and needs a decision (close, reschedule, or delete) rather than dumping every completed task.

## Hard Invariants

* **Tool path resolution:** Resolve the script at `${KHUDI_HOME:-$HOME/.khudi}/layers/khudi-layer-example/tools/weekly_review.py` first; fall back to `./tools/weekly_review.py` only when running inside a local checkout of `khudi-layer-example`.
* **Dry-run by default:** Never pass `--go` on the first run.
* **Write only on confirmation:** Pass `--go` (and optional `--output <path>`) only after the user confirms writing the Markdown report.
* **Honour exit codes:**
  * `0`: scan succeeded (and report written when `--go` is set).
  * `1`: missing or unreadable target path, or write failure.
  * `2`: invalid CLI option (for example, bad `--today` date or negative `--stale-days`).

## Workflow

1. Identify the target directory or Markdown file the user wants reviewed (default `.`).
2. Resolve the tool path and run a read-only JSON scan:

```bash
TOOL="${KHUDI_HOME:-$HOME/.khudi}/layers/khudi-layer-example/tools/weekly_review.py"
[ -f "$TOOL" ] || TOOL="./tools/weekly_review.py"
python3 "$TOOL" <target> --format json
```

3. Present the results using the Consumable Output Contract below.
4. If the user asks to save a report file, confirm the destination path and run:

```bash
python3 "$TOOL" <target> --go --output weekly-review-summary.md
```

## Consumable Output Contract

Return labelled bullets with concrete counts and citations:

* **Open:** total open `- [ ]` items.
* **Stale:** open items whose embedded `YYYY-MM-DD` date is at least `--stale-days` (default `14`) old, each citing `file:line`.
* **Done:** total completed `- [x]` items.
* **Next actions:** short, concrete choices for the stale items (close, reschedule, or delete), plus an offer to write `weekly-review-summary.md` on confirmation.
