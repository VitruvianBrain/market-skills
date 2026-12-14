# Setup

How to load these skills into your agent.

## With the skills installer

```bash
npx skills add VitruvianBrain/market-skills
```

Uses [`skills`](https://github.com/vercel-labs/skills) to place each folder under `skills/` where Claude Code, Cursor, Codex, and similar agents look for skills.

```bash
npx skills add VitruvianBrain/market-skills -g
npx skills add VitruvianBrain/market-skills -a claude-code -a cursor
npx skills add VitruvianBrain/market-skills --list
```

If the repo is private, the installer needs clone access. Otherwise use the local script below.

Restart the agent after install. A skill runs when you attach a matching filing, or when you name it (`/ipo-breakdown`, “use sebi-order-decoder on this order”).

## From this repo

```bash
git clone https://github.com/VitruvianBrain/market-skills.git
cd market-skills
bash tools/install-skills.sh
bash tools/install-skills.sh --dry-run
```

Default destination: `~/.claude/skills/<name>/SKILL.md`. Override with `SKILLS_DIR=/path bash tools/install-skills.sh` (for example `~/.codex/skills`).

## Claude.ai

1. Zip one skill folder.
2. Settings → Capabilities → Skills → upload.
3. Attach the official PDF and name the skill.

## Codex

```bash
npx skills add VitruvianBrain/market-skills -a codex -g
```

Or copy into `~/.codex/skills/<name>/SKILL.md`. Keep each skill’s YAML `description` on one line (≤600 characters).

## Manual copy

```bash
mkdir -p ~/.claude/skills/ipo-breakdown
cp skills/ipo-breakdown/SKILL.md ~/.claude/skills/ipo-breakdown/SKILL.md

mkdir -p .claude/skills/ipo-breakdown
cp skills/ipo-breakdown/SKILL.md .claude/skills/ipo-breakdown/SKILL.md
```

If the agent has no skills folder, paste the body of `SKILL.md` (skip the YAML frontmatter) into its instructions, then attach the document.

## Plugin metadata

[`.claude-plugin/`](../.claude-plugin/) has `plugin.json` and `marketplace.json` for Claude Code builds that load a repo as a plugin.

These skills run inside your existing agent. You need the official PDF or filing URL; the pack does not ship its own API key.
