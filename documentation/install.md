# Install

[← back to README](../README.md)

Market Skills ships as an **agent skill pack** (six `SKILL.md` folders). There is no separate CLI runtime — the agent that loads the skill *is* the runner.

## One command, every agent

```bash
npx skills add VitruvianBrain/market-skills
```

The [`skills`](https://github.com/vercel-labs/skills) CLI detects which agent you use and drops each folder under `skills/` into the right place. Supports Claude Code, Claude.ai, Cursor, Codex, Cline, Continue, Gemini CLI, Windsurf, and many more.

Restart your agent. Skills trigger when you attach the matching document type, or when you invoke them by name (for example `/ipo-breakdown` or “use sebi-order-decoder on this order”).

Useful flags:

```bash
npx skills add VitruvianBrain/market-skills -g              # global install
npx skills add VitruvianBrain/market-skills -a claude-code -a cursor
npx skills add VitruvianBrain/market-skills --copy
npx skills add VitruvianBrain/market-skills --list
```

> **Private repo note:** until the GitHub repo is public, `npx skills add` needs a machine that can clone `VitruvianBrain/market-skills`. Use the local install script below if you already have the clone.

## Local install (from clone)

```bash
git clone https://github.com/VitruvianBrain/market-skills.git
cd market-skills
bash tools/install-skills.sh          # → ~/.claude/skills/<name>/
bash tools/install-skills.sh --dry-run
```

The script copies each `skills/<name>/` folder into `~/.claude/skills/<name>/`. Override the target with `SKILLS_DIR=/path bash tools/install-skills.sh`.

## Claude.ai (web / desktop)

1. Zip one skill folder, or use a pack zip from a release / site download.
2. Settings → Capabilities → Skills → upload the zip.
3. Attach the official PDF in the chat, then name the skill or let it auto-match.

## Codex (OpenAI)

```bash
npx skills add VitruvianBrain/market-skills -a codex -g
```

Or copy folders into `~/.codex/skills/<name>/SKILL.md`. Keep each skill’s YAML `description` on **one line** (≤600 chars) — some Codex builds fail on multi-line descriptions.

## Manual copy

```bash
# Claude Code (global) — one skill
mkdir -p ~/.claude/skills/ipo-breakdown
cp skills/ipo-breakdown/SKILL.md ~/.claude/skills/ipo-breakdown/SKILL.md

# Claude Code (per-project)
mkdir -p .claude/skills/ipo-breakdown
cp skills/ipo-breakdown/SKILL.md .claude/skills/ipo-breakdown/SKILL.md
```

For agents without a skills folder: paste the body of `SKILL.md` (skip the YAML frontmatter) into the system prompt or rules field, then attach the document.

## Claude plugin marketplace

This repo includes [`.claude-plugin/`](../.claude-plugin/) (`plugin.json` + `marketplace.json`) so Claude Code can load the pack as a plugin when that path is supported on your build.

## What you do *not* install

There is no `npm install` package and no API key for Market Skills itself. The skills run inside your existing agent. You only need access to the official PDF or filing you want analysed.
