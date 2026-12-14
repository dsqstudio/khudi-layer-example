# Khudi Layer Example (`weekly-review`)

A **Khudi layer** is a compartmentalised folder or git repository bundling `skills/` and deterministic `tools/` so you can isolate a domain (work, research, client delivery, or home admin) and share it across machines and AI harnesses.

Built by [dsq.studio](https://dsq.studio) under [MPL-2.0](LICENSE) as a minimal template for [Khudi](https://github.com/dsqstudio/khudi).

## Layout

```text
khudi-layer-example/
├── pack.toml                      # Layer metadata and optional [requires] binaries
├── skills/weekly-review/SKILL.md  # Skill instructions wiring the local tool
├── tools/weekly_review.py         # Deterministic Python stdlib CLI (dry-run by default)
└── tests/test_weekly_review.py    # Unit tests verifying tool behaviour
```

## Install & Remove

```bash
khudi layer add dsqstudio/khudi-layer-example
khudi layer list
khudi layer update dsqstudio/khudi-layer-example
khudi layer remove dsqstudio/khudi-layer-example
```

## Usage

Ask your AI: *"Run a weekly review of open and stale tasks in my notes."* Or run the tool directly:

```bash
python3 tools/weekly_review.py path/to/notes --format json
python3 tools/weekly_review.py path/to/notes --go --output weekly-review-summary.md
```

Customise any skill safely in `~/.khudi/profiles/<name>/brain/skills/<skill>/SKILL.md` so upstream `khudi layer update` never overwrites your edits.

## Test & Leak Check

```bash
python3 -m unittest discover -s tests -v
khudi lint --dir . --leaks-only
```
