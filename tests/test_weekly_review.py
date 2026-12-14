"""Unit tests for tools/weekly_review.py."""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOL_PATH = Path(__file__).resolve().parent.parent / "tools" / "weekly_review.py"


def _run_tool(*args: str, private: str = "") -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(TOOL_PATH), *args],
        capture_output=True,
        text=True,
        check=False,
        env={**os.environ, "KHUDI_LAYER_DATA": private},
    )


class TestWeeklyReviewCLI(unittest.TestCase):
    def test_help_flag(self) -> None:
        res = _run_tool("--help")
        self.assertEqual(res.returncode, 0)
        self.assertIn("--go", res.stdout)
        self.assertIn("--stale-days", res.stdout)

    def test_json_summary_counts_open_done_and_stale(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            notes = root / "notes.md"
            notes.write_text(
                "\n".join(
                    [
                        "# Notes",
                        "- [ ] Send quarterly invoice (2026-01-01)",
                        "- [ ] Review sprint backlog (2026-01-25)",
                        "- [x] Archive December receipts (2026-01-02)",
                    ]
                )
                + "\n",
                encoding="utf-8",
            )
            res = _run_tool(str(root), "--today", "2026-01-30", "--stale-days", "14", "--format", "json")
            self.assertEqual(res.returncode, 0, res.stderr)
            payload = json.loads(res.stdout)
            self.assertEqual(payload["counts"], {"open": 2, "done": 1, "stale": 1})
            self.assertEqual(payload["stale_tasks"][0]["line"], 2)
            self.assertEqual(payload["stale_tasks"][0]["age_days"], 29)

    def test_dry_run_does_not_write_output_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "tasks.md").write_text("- [ ] Call supplier (2026-01-01)\n", encoding="utf-8")
            out_file = root / "report.md"

            res = _run_tool(str(root), "--today", "2026-01-30", "--output", str(out_file))
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertFalse(out_file.exists())
            self.assertIn("Dry-run", res.stdout)

    def test_go_flag_writes_markdown_report(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "tasks.md").write_text("- [ ] Renew domain (2026-01-01)\n", encoding="utf-8")
            out_file = root / "report.md"

            res = _run_tool(str(root), "--today", "2026-01-30", "--output", str(out_file), "--go")
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertTrue(out_file.is_file())
            report = out_file.read_text(encoding="utf-8")
            self.assertIn("# Weekly Review (2026-01-30)", report)
            self.assertIn("Renew domain", report)

    def test_reports_go_to_the_private_folder(self) -> None:
        with tempfile.TemporaryDirectory() as notes, tempfile.TemporaryDirectory() as private:
            (Path(notes) / "tasks.md").write_text("- [ ] Renew domain (2026-01-01)\n", encoding="utf-8")
            self.assertEqual(_run_tool(notes, "--today", "2026-01-30", "--go", private=private).returncode, 0)
            self.assertTrue((Path(private) / "weekly-review-2026-01-30.md").is_file())
            self.assertEqual([p.name for p in Path(notes).iterdir()], ["tasks.md"])

    def test_missing_path_and_bad_args_exit_codes(self) -> None:
        missing = _run_tool("/nonexistent/path/for/weekly_review")
        self.assertEqual(missing.returncode, 1)

        bad_date = _run_tool(".", "--today", "not-a-date")
        self.assertEqual(bad_date.returncode, 2)

        neg_days = _run_tool(".", "--stale-days", "-1")
        self.assertEqual(neg_days.returncode, 2)


if __name__ == "__main__":
    unittest.main()
