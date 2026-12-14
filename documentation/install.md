# Install

[← back to README](../README.md)

Market Skills is a pack of six `SKILL.md` folders. There is no separate runtime or npm package — your coding agent loads the skill and runs it when you attach a filing.

## Recommended: skills CLI

```bash
npx skills add VitruvianBrain/market-skills
```

This uses the open [`skills`](https://github.com/vercel-labs/skills) installer. It places each folder from `skills/` where your agent looks for skills (Claude Code, Cursor, Codex, and others).

```bash
npx skills add VitruvianBrain/market-skills -g                 # global
npx skills add VitruvianBrain/market-skills -a claude-code -a cursor
npx skills add VitruvianBrain/market-skills --list
```

If the GitHub repo is still private, the installer needs credentials that can clone it. Otherwise use the local script below on a machine that already has the repo.

After install, restart the agent. Skills fire when you attach a matching document, or when you name them (`/ipo-breakdown`, “use sebi-order-decoder on this order”).

## Local script (from this repo)

```bash
git clone https://github.com/VitruvianBrain/market-skills.git
cd market-skills
bash tools/install-skills.sh
bash tools/install-skills.sh --dry-run
```

Default target: `~/.claude/skills/<name>/SKILL.md`. Override with `SKILLS_DIR=/path bash tools/install-skills.sh` (for example `~/.codex/skills`).

## Claude.ai

1. Zip a single skill folder (or a pack zip if you publish one).
2. Settings → Capabilities → Skills → upload.
3. In chat, attach the official PDF and name the skill.

## Codex

```bash
npx skills add VitruvianBrain/market-skills -a codex -g
```

Or copy into `~/.codex/skills/<name>/SKILL.md`. Keep each skill’s YAML `description` on one line (≤600 characters); some Codex builds reject multi-line descriptions.

## Manual copy

```bash
mkdir -p ~/.claude/skills/ipo-breakdown
cp skills/ipo-breakdown/SKILL.md ~/.claude/skills/ipo-breakdown/SKILL.md

mkdir -p .claude/skills/ipo-breakdown
cp skills/ipo-breakdown/SKILL.md .claude/skills/ipo-breakdown/SKILL.md
```

Agents without a skills directory: paste the body of `SKILL.md` (omit the YAML frontmatter) into system instructions, then attach the document.

## Claude Code plugin files

[`.claude-plugin/`](../.claude-plugin/) holds `plugin.json` and `marketplace.json` for builds that load a repo as a plugin marketplace entry.

## What this pack does not need

No API key and no `npm install` for Market Skills itself. You only need your agent plus the official PDF or filing URL.
