param(
  [ValidateSet("antigravity", "claude", "codex", "all", "none")]
  [string]$Target = "antigravity",
  [string]$Project = ""
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $PSScriptRoot
$GlobalRuleSrc = Join-Path $RepoRoot "rules\GLOBAL_SDD.md"
$SkillSrc = Join-Path $RepoRoot "skills"

function Install-Rule($Source, $Destination) {
  if (Test-Path -LiteralPath $Destination) {
    $sourceBytes = [System.IO.File]::ReadAllBytes($Source)
    $existingBytes = [System.IO.File]::ReadAllBytes($Destination)
    if (-not [System.Collections.StructuralComparisons]::StructuralEqualityComparer.Equals($sourceBytes, $existingBytes)) {
      Write-Host "[KEEP] Review existing $Destination against $Source"
    }
    return
  }
  [System.IO.File]::Copy($Source, $Destination, $false)
}

function Install-AgentTarget {
  param(
    [string]$Name,
    [string]$RuleDest,
    [string]$SkillDest
  )

  $ruleDir = Split-Path -Parent $RuleDest
  New-Item -ItemType Directory -Force -Path $ruleDir | Out-Null
  New-Item -ItemType Directory -Force -Path $SkillDest | Out-Null

  Install-Rule $GlobalRuleSrc $RuleDest
  foreach ($skill in @("sdd-lifecycle", "ponytail", "playwright-cli", "sdd-teach")) {
    Copy-Item -LiteralPath (Join-Path $SkillSrc $skill) -Destination $SkillDest -Recurse -Force
  }
  Write-Host "[OK] Installed SDD for $Name"
  Write-Host "     Rule  : $RuleDest"
  Write-Host "     Skill : $SkillDest"
}

if ($Target -eq "antigravity" -or $Target -eq "all") {
  Install-AgentTarget -Name "Antigravity / Gemini" `
    -RuleDest (Join-Path $HOME ".gemini\config\GEMINI.md") `
    -SkillDest (Join-Path $HOME ".gemini\config\skills")
}

if ($Target -eq "claude" -or $Target -eq "all") {
  Install-AgentTarget -Name "Claude Code" `
    -RuleDest (Join-Path $HOME ".claude\CLAUDE.md") `
    -SkillDest (Join-Path $HOME ".claude\skills")
}

if ($Target -eq "codex" -or $Target -eq "all") {
  Install-AgentTarget -Name "Codex CLI" `
    -RuleDest (Join-Path $HOME ".codex\AGENTS.md") `
    -SkillDest (Join-Path $HOME ".codex\skills")
}

if ($Project -ne "") {
  $Project = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($Project)
  New-Item -ItemType Directory -Force -Path $Project | Out-Null
  $ignore = Join-Path $Project ".gitignore"
  if ((Test-Path -LiteralPath $ignore) -and ((Get-Item -LiteralPath $ignore -Force).Attributes -band [IO.FileAttributes]::ReparsePoint)) {
    throw "Refusing to edit a linked .gitignore"
  }
  $contents = if (Test-Path -LiteralPath $ignore) { [IO.File]::ReadAllText($ignore) } else { "" }
  if ($contents.TrimEnd() -notmatch '(?m)(^|\n)/docs/\z') {
    $newline = if ($contents.Contains("`r`n")) { "`r`n" } else { "`n" }
    $separator = if ($contents -and !$contents.EndsWith([string][char]10)) { $newline } else { "" }
    [IO.File]::AppendAllText($ignore, $separator + "/docs/" + $newline, [Text.UTF8Encoding]::new($false))
  }
  if (Get-Command git -ErrorAction SilentlyContinue) {
    $trackedDocs = git -C $Project ls-files -- docs 2>$null
    if ($trackedDocs) { Write-Host "[TRACKED_DOCS] Existing docs remain tracked. Exclude them from commits and request approval before untracking." }
  }
  New-Item -ItemType Directory -Force -Path (Join-Path $Project "docs\vault") | Out-Null
  New-Item -ItemType Directory -Force -Path (Join-Path $Project ".cursor\rules") | Out-Null
  New-Item -ItemType Directory -Force -Path (Join-Path $Project ".github") | Out-Null
  New-Item -ItemType Directory -Force -Path (Join-Path $Project ".sdd") | Out-Null
  Install-Rule (Join-Path $SkillSrc "sdd-lifecycle\scripts\validate-vault.py") (Join-Path $Project ".sdd\validate-vault.py")
  Install-Rule (Join-Path $SkillSrc "sdd-lifecycle\scripts\route_lane.py") (Join-Path $Project ".sdd\route_lane.py")

  $agentsDest = Join-Path $Project "AGENTS.md"
  Install-Rule (Join-Path $RepoRoot "templates\AGENTS.md") $agentsDest
  Install-Rule (Join-Path $RepoRoot "templates\CLAUDE.md") (Join-Path $Project "CLAUDE.md")
  Install-Rule (Join-Path $RepoRoot "templates\cursor-sdd.mdc") (Join-Path $Project ".cursor\rules\sdd.mdc")
  Install-Rule (Join-Path $RepoRoot "templates\copilot-instructions.md") (Join-Path $Project ".github\copilot-instructions.md")

  Write-Host "[OK] Bootstrapped multi-agent SDD Living Vault in $Project"
}
