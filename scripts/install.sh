#!/usr/bin/env bash
set -euo pipefail

TARGET="antigravity"
PROJECT=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --target) TARGET="$2"; shift 2 ;;
    --project) PROJECT="$2"; shift 2 ;;
    *) echo "Usage: $0 [--target antigravity|claude|codex|all|none] [--project /path/to/project]"; exit 1 ;;
  esac
done

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
GLOBAL_RULE_SRC="$REPO_ROOT/rules/GLOBAL_SDD.md"
SKILL_SRC="$REPO_ROOT/skills/sdd-lifecycle"

install_agent() {
  local name="$1"
  local rule_dest="$2"
  local skill_dest="$3"

  mkdir -p "$(dirname "$rule_dest")" "$skill_dest"
  cp "$GLOBAL_RULE_SRC" "$rule_dest"
  cp -R "$SKILL_SRC/"* "$skill_dest/"
  echo "[OK] Installed SDD for $name"
  echo "     Rule  : $rule_dest"
  echo "     Skill : $skill_dest"
}

if [[ "$TARGET" == "antigravity" || "$TARGET" == "all" ]]; then
  install_agent "Antigravity / Gemini" "$HOME/.gemini/config/GEMINI.md" "$HOME/.gemini/config/skills/sdd-lifecycle"
fi

if [[ "$TARGET" == "claude" || "$TARGET" == "all" ]]; then
  install_agent "Claude Code" "$HOME/.claude/CLAUDE.md" "$HOME/.claude/skills/sdd-lifecycle"
fi

if [[ "$TARGET" == "codex" || "$TARGET" == "all" ]]; then
  install_agent "Codex CLI" "$HOME/.codex/AGENTS.md" "$HOME/.codex/skills/sdd-lifecycle"
fi

if [[ -n "$PROJECT" ]]; then
  mkdir -p "$PROJECT/docs/vault" "$PROJECT/.cursor/rules" "$PROJECT/.github"
  if [[ ! -f "$PROJECT/AGENTS.md" ]]; then
    cp "$REPO_ROOT/templates/AGENTS.md" "$PROJECT/AGENTS.md"
  fi
  cp "$REPO_ROOT/templates/CLAUDE.md" "$PROJECT/CLAUDE.md"
  cp "$REPO_ROOT/templates/cursor-sdd.mdc" "$PROJECT/.cursor/rules/sdd.mdc"
  cp "$REPO_ROOT/templates/copilot-instructions.md" "$PROJECT/.github/copilot-instructions.md"
  echo "[OK] Bootstrapped multi-agent SDD Living Vault in $PROJECT"
fi
