#!/usr/bin/env bash
# Copy Market Skills into a Claude-compatible skills directory.
# Usage:
#   bash tools/install-skills.sh
#   bash tools/install-skills.sh --dry-run
#   SKILLS_DIR=~/.codex/skills bash tools/install-skills.sh

set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SRC="$ROOT/skills"
DEST="${SKILLS_DIR:-$HOME/.claude/skills}"
DRY_RUN=0

for arg in "$@"; do
  case "$arg" in
    --dry-run) DRY_RUN=1 ;;
    -h|--help)
      sed -n '2,7p' "$0"
      exit 0
      ;;
    *)
      echo "Unknown flag: $arg" >&2
      exit 1
      ;;
  esac
done

if [[ ! -d "$SRC" ]]; then
  echo "Missing skills/ at $SRC" >&2
  exit 1
fi

mkdir -p "$DEST"

count=0
for skill_dir in "$SRC"/*/; do
  name="$(basename "$skill_dir")"
  if [[ ! -f "$skill_dir/SKILL.md" ]]; then
    echo "skip $name (no SKILL.md)"
    continue
  fi
  target="$DEST/$name"
  if [[ "$DRY_RUN" -eq 1 ]]; then
    echo "would install $name → $target/SKILL.md"
  else
    mkdir -p "$target"
    cp "$skill_dir/SKILL.md" "$target/SKILL.md"
    echo "installed $name → $target/SKILL.md"
  fi
  count=$((count + 1))
done

echo ""
echo "$count skill(s) → $DEST"
echo "Restart your agent, then attach an official filing and invoke a skill by name."
