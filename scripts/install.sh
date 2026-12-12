#!/usr/bin/env bash
# Copy the skills into the folder an agent reads them from.
# Usage: install.sh --agent claude|codex|antigravity|copilot|cursor [--project [DIR]] [--skill NAME]
#        install.sh --dir SKILLS_FOLDER [--skill NAME]     (any other agent)
# Run it from a clone of the repository or from the unzipped shipsafe archive.
set -euo pipefail
here=$(cd "$(dirname "$0")/.." && pwd)
agent="" scope=user project=. target="" only=""

while [ $# -gt 0 ]; do
  case "$1" in
    --agent) agent=${2:?}; shift 2 ;;
    --project) scope=project; if [ $# -gt 1 ] && [ "${2#--}" = "$2" ]; then project=$2; shift; fi; shift ;;
    --dir) target=${2:?}; shift 2 ;;
    --skill) only=${2:?}; shift 2 ;;
    -h|--help) sed -n '2,5p' "$0"; exit 0 ;;
    *) echo "Unknown option: $1" >&2; exit 2 ;;
  esac
done

if [ -z "$target" ]; then
  case "$agent:$scope" in
    claude:user) target=$HOME/.claude/skills ;;
    claude:project) target=$project/.claude/skills ;;
    codex:user | copilot:user) target=$HOME/.agents/skills ;;
    codex:project | antigravity:project) target=$project/.agents/skills ;;
    antigravity:user) target=$HOME/.gemini/config/skills ;;
    copilot:project) target=$project/.github/skills ;;
    cursor:user) target=$HOME/.cursor/skills ;;
    cursor:project) target=$project/.cursor/skills ;;
    *) echo "Choose --agent claude|codex|antigravity|copilot|cursor, or --dir." >&2; exit 2 ;;
  esac
fi

[ -d "$here/skills" ] || { echo "No skills/ folder next to this script." >&2; exit 1; }
count=0
for source in "$here"/skills/*/; do
  name=$(basename "$source")
  [ -f "$source/SKILL.md" ] || continue
  [ -z "$only" ] || [ "$only" = "$name" ] || continue
  mkdir -p "$target"
  rm -rf "${target:?}/$name"
  cp -R "$source" "$target/$name"
  find "$target/$name" -name __pycache__ -prune -exec rm -rf {} +
  echo "Installed $name -> $target/$name"
  count=$((count + 1))
done
[ "$count" -gt 0 ] || { echo "No skill matched." >&2; exit 1; }
echo "Restart the agent or start a new session so it finds the skills."
