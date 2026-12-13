<!-- TEMPLATE: Keep this top section crisp! Click "Use this template" on GitHub to create your own Khudi layer, then replace everything marked TEMPLATE below. -->

# Khudi Layer Template (`khudi-layer-example`)

<!-- TEMPLATE: Replace with a 1-2 sentence human summary of what your layer gives a user's AI and why it exists. -->
An official Spacemacs-inspired **Khudi layer template** by [dsq.studio](https://dsq.studio). Out of the box it packages two practical household skills (`groceries-and-meals` and `smart-shopper`), one starter stub (`stubs/household-notes.md`), a `pack.toml` manifest ready for reproducible Nix binaries, and a read-only view (`ui/index.html`) that plugs straight into `khudi ui`.

## Install & Remove

Install cleanly into [Khudi](https://github.com/dsqstudio/khudi) with one command (works identically across Claude Code, Cursor, Antigravity, Codex, T3 Code, Hermes, OpenClaw, and Rakazo):

```bash
# Add this layer, seed missing stubs, and sync all 8 harnesses + SQLite FTS5
khudi layer add dsqstudio/khudi-layer-example

# Check status or open its Hub UI card at /layers/khudi-layer-example/
khudi layer list
khudi ui

# Pull updates anytime without touching your personal brain/ files
khudi layer update dsqstudio/khudi-layer-example

# Remove symmetrically whenever you want
khudi layer remove dsqstudio/khudi-layer-example
```

Or paste this straight to your AI:

> **Add the Khudi layer `dsqstudio/khudi-layer-example` and show me what new skills and Hub UI view it added.**

---

## What Is Included

<!-- TEMPLATE: List every skill, stub, local tool, and Hub view your layer ships. -->

| Component | Path | Purpose |
| :--- | :--- | :--- |
| **Skill: `groceries-and-meals`** | [`skills/groceries-and-meals/SKILL.md`](skills/groceries-and-meals/SKILL.md) | Pantry-first aisle grocery lists and high-protein vegan batch staples |
| **Skill: `smart-shopper`** | [`skills/smart-shopper/SKILL.md`](skills/smart-shopper/SKILL.md) | Fewer, better buying checks with total cost of ownership and a 48h cooling pause |
| **Starter Stub** | [`stubs/household-notes.md`](stubs/household-notes.md) | Optional note template seeded into `brain/` only if absent |
| **Manifest & UI Metadata** | [`pack.toml`](pack.toml) | Layer metadata, optional `[requires]` binaries (Nix/brew/apt), and Hub card config |
| **Hub UI Card** | [`ui/index.html`](ui/index.html) | Zero-build page served at `http://127.0.0.1:8420/layers/khudi-layer-example/` |

---

## Customise Without Fork Conflicts (`brain/skills/`)

Never fear losing personal tweaks when a layer updates upstream:

* Save any modified skill to `~/.khudi/profiles/<name>/brain/skills/<skill-name>/SKILL.md` and run `khudi sync`.
* Your private copy in `brain/skills/` automatically overrides this layer's version across all 8 harnesses and survives every `khudi layer update`.

---

## Reproducible Binaries & Nix Support (`pack.toml`)

<!-- TEMPLATE: If your layer expects external CLI tools (for instance jq, rclone, ffmpeg, pandoc, or cloudflared), declare them in pack.toml. -->

This example template uses pure Markdown (`bins = []`). When building a layer that expects CLI binaries, declare them cleanly inside `pack.toml`:

```toml
[requires]
bins = ["jq", "rclone"]
nix_pkgs = ["jq", "rclone"]
mcp = []
```

When a user installs your layer (`khudi layer add`) or runs diagnostics (`khudi doctor`):

* Khudi checks `$PATH` first so already-installed tools trigger zero prompts.
* For any missing binary, Khudi prints a clean install command preferring the **Nix package manager** (`nix profile install nixpkgs#jq` on Linux, macOS, or WSL without requiring NixOS) with `brew` and `apt` fallbacks, and installs only when the user explicitly confirms via `khudi layer install-deps <layer>`.

---

## Authoring Checklist (Before Publishing Your Own Layer)

1. Click **Use this template** on GitHub to create your own repository (such as `khudi-layer-fitness` or `khudi-layer-homelab`).
2. Update `[layer]`, `[requires]`, and `[ui]` in [`pack.toml`](pack.toml), add your skills under `skills/<name>/SKILL.md`, and remove our example skills.
3. Update the table and install URLs in this `README.md` (deleting `<!-- TEMPLATE: ... -->` comments).
4. Run Khudi's built-in leak check before committing so zero private emails, keys, or names ever ship:

```bash
khudi lint --dir stubs --no-state --leak-check
```

---

Open-sourced under [MPL-2.0](LICENSE) by **dsq.studio** ([dsq.studio](https://dsq.studio)).
