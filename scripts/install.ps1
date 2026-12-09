param(
  [ValidateSet("antigravity", "claude", "codex", "all", "none")]
  [string]$Target = "antigravity",
  [string]$Project = ""
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $PSScriptRoot
$GlobalRuleSrc = Join-Path $RepoRoot "rules\GLOBAL_SDD.md"
$SkillSrc = Join-Path $RepoRoot "skills\sdd-lifecycle"

function Install-AgentTarget {
  param(
    [string]$Name,
    [string]$RuleDest,
    [string]$SkillDest
  )

  $ruleDir = Split-Path -Parent $RuleDest
  New-Item -ItemType Directory -Force -Path $ruleDir | Out-Null
  New-Item -ItemType Directory -Force -Path $SkillDest | Out-Null

  Copy-Item -Force $GlobalRuleSrc $RuleDest
  Copy-Item -Recurse -Force (Join-Path $SkillSrc "*") $SkillDest
  Write-Host "[OK] Installed SDD for $Name"
  Write-Host "     Rule  : $RuleDest"
  Write-Host "     Skill : $SkillDest"
}

if ($Target -eq "antigravity" -or $Target -eq "all") {
  Install-AgentTarget -Name "Antigravity / Gemini" `
    -RuleDest (Join-Path $HOME ".gemini\config\GEMINI.md") `
    -SkillDest (Join-Path $HOME ".gemini\config\skills\sdd-lifecycle")
}

if ($Target -eq "claude" -or $Target -eq "all") {
  Install-AgentTarget -Name "Claude Code" `
    -RuleDest (Join-Path $HOME ".claude\CLAUDE.md") `
    -SkillDest (Join-Path $HOME ".claude\skills\sdd-lifecycle")
}

if ($Target -eq "codex" -or $Target -eq "all") {
  Install-AgentTarget -Name "Codex CLI" `
    -RuleDest (Join-Path $HOME ".codex\AGENTS.md") `
    -SkillDest (Join-Path $HOME ".codex\skills\sdd-lifecycle")
}

if ($Project -ne "") {
  New-Item -ItemType Directory -Force -Path $Project | Out-Null
  New-Item -ItemType Directory -Force -Path (Join-Path $Project "docs\vault") | Out-Null
  New-Item -ItemType Directory -Force -Path (Join-Path $Project ".cursor\rules") | Out-Null
  New-Item -ItemType Directory -Force -Path (Join-Path $Project ".github") | Out-Null

  $agentsDest = Join-Path $Project "AGENTS.md"
  if (-not (Test-Path $agentsDest)) {
    Copy-Item (Join-Path $RepoRoot "templates\AGENTS.md") $agentsDest
  }
  Copy-Item -Force (Join-Path $RepoRoot "templates\CLAUDE.md") (Join-Path $Project "CLAUDE.md")
  Copy-Item -Force (Join-Path $RepoRoot "templates\cursor-sdd.mdc") (Join-Path $Project ".cursor\rules\sdd.mdc")
  Copy-Item -Force (Join-Path $RepoRoot "templates\copilot-instructions.md") (Join-Path $Project ".github\copilot-instructions.md")

  Write-Host "[OK] Bootstrapped multi-agent SDD Living Vault in $Project"
}
