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

case "$TARGET" in
  antigravity|claude|codex|all|none) ;;
  *) echo "Unknown target: $TARGET" >&2; exit 2 ;;
esac

install_rule() {
  local src="$1" dest="$2"
  if [[ -e "$dest" || -L "$dest" ]]; then
    if ! cmp -s "$src" "$dest"; then
      echo "[KEEP] Review existing $dest against $src"
    fi
    return
  fi
  cp -n "$src" "$dest"
}

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
GLOBAL_RULE_SRC="$REPO_ROOT/rules/GLOBAL_SDD.md"
SKILL_SRC="$REPO_ROOT/skills"

install_agent() {
  local name="$1"
  local rule_dest="$2"
  local skill_dest="$3"

  mkdir -p "$(dirname "$rule_dest")" "$skill_dest"
  install_rule "$GLOBAL_RULE_SRC" "$rule_dest"
  cp -R "$SKILL_SRC/sdd-lifecycle" "$SKILL_SRC/ponytail" "$SKILL_SRC/playwright-cli" "$SKILL_SRC/sdd-teach" "$skill_dest/"
  echo "[OK] Installed SDD for $name"
  echo "     Rule  : $rule_dest"
  echo "     Skill : $skill_dest"
}

if [[ "$TARGET" == "antigravity" || "$TARGET" == "all" ]]; then
  install_agent "Antigravity / Gemini" "$HOME/.gemini/config/GEMINI.md" "$HOME/.gemini/config/skills"
fi

if [[ "$TARGET" == "claude" || "$TARGET" == "all" ]]; then
  install_agent "Claude Code" "$HOME/.claude/CLAUDE.md" "$HOME/.claude/skills"
fi

if [[ "$TARGET" == "codex" || "$TARGET" == "all" ]]; then
  install_agent "Codex CLI" "$HOME/.codex/AGENTS.md" "$HOME/.codex/skills"
fi

if [[ -n "$PROJECT" ]]; then
  mkdir -p "$PROJECT"
  ignore="$PROJECT/.gitignore"
  if [[ -L "$ignore" ]]; then
    echo "Refusing to edit a linked .gitignore" >&2
    exit 1
  fi
  if [[ ! -f "$ignore" || "$(tail -n 1 "$ignore" | tr -d '\r')" != "/docs/" ]]; then
    if [[ -s "$ignore" && -n "$(tail -c 1 "$ignore")" ]]; then
      printf '\n' >> "$ignore"
    fi
    printf '/docs/\n' >> "$ignore"
  fi
  if command -v git >/dev/null && [[ -n "$(git -C "$PROJECT" ls-files -- docs 2>/dev/null)" ]]; then
    echo "[TRACKED_DOCS] Existing docs remain tracked. Exclude them from commits and request approval before untracking."
  fi
  mkdir -p "$PROJECT/docs/vault" "$PROJECT/.cursor/rules" "$PROJECT/.github" "$PROJECT/.sdd"
  install_rule "$SKILL_SRC/sdd-lifecycle/scripts/validate-vault.py" "$PROJECT/.sdd/validate-vault.py"
  install_rule "$SKILL_SRC/sdd-lifecycle/scripts/route_lane.py" "$PROJECT/.sdd/route_lane.py"
  install_rule "$REPO_ROOT/templates/AGENTS.md" "$PROJECT/AGENTS.md"
  install_rule "$REPO_ROOT/templates/CLAUDE.md" "$PROJECT/CLAUDE.md"
  install_rule "$REPO_ROOT/templates/cursor-sdd.mdc" "$PROJECT/.cursor/rules/sdd.mdc"
  install_rule "$REPO_ROOT/templates/copilot-instructions.md" "$PROJECT/.github/copilot-instructions.md"
  echo "[OK] Bootstrapped multi-agent SDD Living Vault in $PROJECT"
fi
