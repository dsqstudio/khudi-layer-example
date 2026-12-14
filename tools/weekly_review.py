#!/usr/bin/env python3
"""Scan Markdown files for action items and stale open tasks.

Exit codes:
    0: Scan completed (and summary written when --go is set).
    1: Operational error (missing path or unreadable/unwritable file).
    2: Invalid arguments (bad --today date or negative --stale-days).
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
from pathlib import Path

TASK_RE = re.compile(r"^\s*[-*]\s+\[(?P<mark>[ xX])\]\s+(?P<text>.+?)\s*$")
DATE_RE = re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")
SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv"}


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse CLI arguments."""
    parser = argparse.ArgumentParser(
        prog="weekly_review.py",
        description="Summarise Markdown action items and flag stale open tasks (dry-run by default).",
    )
    parser.add_argument(
        "target",
        nargs="?",
        default=".",
        help="Markdown file or directory to scan (default: current directory).",
    )
    parser.add_argument(
        "--stale-days",
        type=int,
        default=14,
        help="Days after an ISO date (YYYY-MM-DD) before an open task is marked stale (default: 14).",
    )
    parser.add_argument(
        "--today",
        default=None,
        help="Reference date in YYYY-MM-DD format (default: today).",
    )
    parser.add_argument(
        "--format",
        choices=("text", "json"),
        default="text",
        help="Output format (default: text).",
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Optional Markdown summary file path (written only when --go is also passed).",
    )
    parser.add_argument(
        "--go",
        action="store_true",
        help="Save the report to --output, or to this layer's private folder, or next to the notes without Khudi.",
    )
    return parser.parse_args(argv)


def _iter_markdown_files(target: Path) -> list[Path]:
    """Return sorted Markdown files under a file or directory target."""
    if target.is_file():
        return [target]
    files: list[Path] = []
    for path in sorted(target.rglob("*.md")):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        files.append(path)
    return files


def _extract_date(text: str) -> dt.date | None:
    """Return the first valid YYYY-MM-DD date inside task text, if any."""
    for match in DATE_RE.finditer(text):
        try:
            return dt.date.fromisoformat(match.group(1))
        except ValueError:
            continue
    return None


def scan_tasks(
    target: Path,
    *,
    today: dt.date,
    stale_days: int,
    base_dir: Path | None = None,
) -> dict:
    """Scan target for Markdown tasks and classify open, done, and stale items."""
    root = base_dir or (target.parent if target.is_file() else target)
    open_tasks: list[dict] = []
    done_tasks: list[dict] = []
    stale_tasks: list[dict] = []
    files = _iter_markdown_files(target)

    for md_file in files:
        rel = md_file.relative_to(root).as_posix() if md_file != root else md_file.name
        content = md_file.read_text(encoding="utf-8", errors="replace")
        for line_no, line in enumerate(content.splitlines(), 1):
            match = TASK_RE.match(line)
            if not match:
                continue
            done = match.group("mark").lower() == "x"
            text = match.group("text").strip()
            task_date = _extract_date(text)
            age_days = (today - task_date).days if task_date else None
            is_stale = (not done) and (age_days is not None) and (age_days >= stale_days)
            item = {
                "file": rel,
                "line": line_no,
                "text": text,
                "date": task_date.isoformat() if task_date else None,
                "age_days": age_days,
                "stale": is_stale,
            }
            if done:
                done_tasks.append(item)
            else:
                open_tasks.append(item)
                if is_stale:
                    stale_tasks.append(item)

    return {
        "target": str(target),
        "today": today.isoformat(),
        "stale_days": stale_days,
        "files_scanned": len(files),
        "counts": {
            "open": len(open_tasks),
            "done": len(done_tasks),
            "stale": len(stale_tasks),
        },
        "open_tasks": open_tasks,
        "stale_tasks": stale_tasks,
        "done_tasks": done_tasks,
    }


def render_markdown_report(summary: dict) -> str:
    """Format a concise Markdown summary report from a scan result."""
    counts = summary["counts"]
    lines = [
        f"# Weekly Review ({summary['today']})",
        "",
        f"- Files scanned: {summary['files_scanned']}",
        f"- Open tasks: {counts['open']}",
        f"- Stale open tasks (>= {summary['stale_days']} days): {counts['stale']}",
        f"- Completed tasks: {counts['done']}",
        "",
        "## Stale Open Tasks",
        "",
    ]
    if summary["stale_tasks"]:
        for item in summary["stale_tasks"]:
            lines.append(
                f"- `{item['file']}:{item['line']}` ({item['age_days']}d old): {item['text']}"
            )
    else:
        lines.append("- None.")

    lines.extend(["", "## All Open Tasks", ""])
    if summary["open_tasks"]:
        for item in summary["open_tasks"]:
            lines.append(f"- `{item['file']}:{item['line']}`: {item['text']}")
    else:
        lines.append("- None.")
    lines.append("")
    return "\n".join(lines)


def render_text_summary(summary: dict, *, write_note: str | None = None) -> str:
    """Format a plain-text terminal summary."""
    counts = summary["counts"]
    lines = [
        f"Weekly review ({summary['today']}): "
        f"{counts['open']} open, {counts['stale']} stale (>= {summary['stale_days']}d), "
        f"{counts['done']} done across {summary['files_scanned']} file(s).",
    ]
    if summary["stale_tasks"]:
        lines.append("Stale items:")
        for item in summary["stale_tasks"]:
            lines.append(f"  - {item['file']}:{item['line']} ({item['age_days']}d): {item['text']}")
    if write_note:
        lines.append(write_note)
    return "\n".join(lines)


def _atomic_write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.tmp")
    tmp.write_text(content, encoding="utf-8")
    os.replace(tmp, path)


def main(argv: list[str] | None = None) -> int:
    """CLI entry point."""
    args = parse_args(argv)
    if args.stale_days < 0:
        print("Error: --stale-days must be 0 or greater.", file=sys.stderr)
        return 2

    if args.today is not None:
        try:
            today = dt.date.fromisoformat(args.today)
        except ValueError:
            print(f"Error: invalid --today date '{args.today}' (expected YYYY-MM-DD).", file=sys.stderr)
            return 2
    else:
        today = dt.date.today()

    target = Path(args.target).expanduser().resolve()
    if not target.exists():
        print(f"Error: target path does not exist: {target}", file=sys.stderr)
        return 1

    try:
        summary = scan_tasks(target, today=today, stale_days=args.stale_days)
    except OSError as exc:
        print(f"Error: failed to scan {target}: {exc}", file=sys.stderr)
        return 1

    # `khudi run` sets KHUDI_LAYER_DATA to a private folder in the user's brain, so reports never end up in this layer.
    private = os.environ.get("KHUDI_LAYER_DATA")
    folder = Path(private) if private else (target.parent if target.is_file() else target)
    default_out = folder / f"weekly-review-{summary['today']}.md"
    out_path = Path(args.output).expanduser().resolve() if args.output else default_out

    write_note: str | None = None
    if args.go:
        try:
            _atomic_write(out_path, render_markdown_report(summary))
        except OSError as exc:
            print(f"Error: failed to write {out_path}: {exc}", file=sys.stderr)
            return 1
        summary["written_to"] = str(out_path)
        write_note = f"Wrote summary report: {out_path}"
    elif args.output:
        summary["dry_run_target"] = str(out_path)
        write_note = f"Dry-run: pass --go to write {out_path}"

    if args.format == "json":
        print(json.dumps(summary, indent=2))
    else:
        print(render_text_summary(summary, write_note=write_note))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
