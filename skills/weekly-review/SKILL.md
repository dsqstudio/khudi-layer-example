---
name: weekly-review
description: Run a deterministic weekly Markdown review over open action items and stale tasks using tools/weekly_review.py.
---

# Weekly Review

Use this skill when the user asks for a weekly task review, wants to spot stale open checkboxes in Markdown notes, or asks to generate a weekly summary report.

## Contract

* **Tool:** `tools/weekly_review.py` (Python 3 standard library, dry-run by default).
* **Dry-run first:** run without `--go` to inspect open, done, and stale items safely.
* **Write only on confirmation:** pass `--go` (and optional `--output <path>`) only after the user confirms writing the Markdown report.
* **Exit codes:**
  * `0`: scan succeeded (and report written when `--go` is set).
  * `1`: missing or unreadable target path, or write failure.
  * `2`: invalid CLI option (for example bad `--today` date or negative `--stale-days`).

## Workflow

1. Identify the target directory or Markdown file the user wants reviewed (default `.`).
2. Run a read-only JSON scan first:

```bash
python3 tools/weekly_review.py <target> --format json
```

3. Present the results concisely as labelled bullets:
   * **Open:** total open `- [ ]` items.
   * **Stale:** open items whose embedded `YYYY-MM-DD` date is at least `--stale-days` (default `14`) old, citing `file:line`.
   * **Done:** completed `- [x]` items.
4. Offer next actions (close, reschedule, or delete stale items). If the user asks to save a report file, confirm the destination path and run:

```bash
python3 tools/weekly_review.py <target> --go --output weekly-review-summary.md
```
