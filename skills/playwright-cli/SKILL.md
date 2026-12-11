---
name: playwright-cli
description: Automate browser interactions, test web pages and work with Playwright tests.
allowed-tools: Bash(playwright-cli:*) Bash(npx playwright:*) Bash(npx --no-install playwright:*)
---

# Browser Automation with `playwright-cli`

Compact operational guide for driving live browsers, capturing responsive snapshots/screenshots, and verifying web UI flows. Load detailed subcommand groups on demand from [references/command-reference.md](references/command-reference.md).

## Quick Start

```bash
playwright-cli open https://example.com
playwright-cli snapshot                 # inspect element refs (e1, e2, ...)
playwright-cli fill e5 "user@example.com" --submit
playwright-cli click e15
playwright-cli screenshot --filename=after.png
playwright-cli close
```

## Core Commands

```bash
playwright-cli open [url] [--mobile] [--device="iPhone 15"] [--browser=chrome|firefox|webkit|msedge]
playwright-cli goto <url>
playwright-cli click <ref> | dblclick <ref> | hover <ref>
playwright-cli type "<text>" | fill <ref> "<text>" [--submit]
playwright-cli press Enter | select <ref> "<value>" | check <ref> | uncheck <ref>
playwright-cli upload ./file.pdf | drag <src> <dst> | drop <ref> --path=./img.png
playwright-cli dialog-accept ["text"] | dialog-dismiss
playwright-cli resize 1440 900
playwright-cli console [warning] | requests | request <id>
playwright-cli eval "document.title" | eval "el => el.getAttribute('data-testid')" e5
playwright-cli close | close-all
```

> **Windows `&` gotcha:** Escape `&` in query strings as `^&` in `cmd.exe`, or use `playwright-cli --% goto "https://example.com/?a=1&b=2"` in PowerShell.

## Snapshots & Element Targeting

Prefer lightweight snapshots and `--mobile` when acceptable to minimize token usage:

```bash
playwright-cli snapshot                       # saves timestamped YAML snapshot
playwright-cli snapshot "#main" --depth=4     # scoped, shallow snapshot
playwright-cli snapshot --filename=after.yaml --boxes
playwright-cli find "Sign in"                 # grep-style match without full dump
playwright-cli find --regex "/sign (in|up)/i" --filename=results.md
```

Target elements by snapshot ref (`e15`), CSS selector (`"#main > button.submit"`), or Playwright locator (`"getByRole('button', { name: 'Submit' })"`).

## Installation & Local Fallback

Check for a project-local Playwright (`>= 1.59`) first via `npx --no-install playwright --version` and use `npx playwright cli ...` when available. Otherwise install globally with `npm install -g @playwright/cli@latest` (only with user approval).

## Attaching Screenshots to PRs

With `gh` 2.99+, attach before/after UI evidence directly:

```bash
playwright-cli screenshot --filename=settings-after.png
gh pr comment 123 --body "Settings page after the fix." --attach ./settings-after.png
```

## Task-Specific References (Load Only What You Need)

- **Full command reference (Storage, Emulation, Network, DevTools, WebMCP, Sessions, Raw/JSON):** [references/command-reference.md](references/command-reference.md)
- **Running and debugging Playwright tests:** [references/playwright-tests.md](references/playwright-tests.md)
- **Request mocking:** [references/request-mocking.md](references/request-mocking.md)
- **Running Playwright code:** [references/running-code.md](references/running-code.md)
- **Browser session management & attaching to user browser:** [references/session-management.md](references/session-management.md)
- **Storage state (cookies, localStorage):** [references/storage-state.md](references/storage-state.md)
- **Test generation (plan / generate / heal):** [references/test-generation.md](references/test-generation.md)
- **Tracing:** [references/tracing.md](references/tracing.md)
- **Video recording:** [references/video-recording.md](references/video-recording.md)
- **PR attachments:** [references/pr-attachments.md](references/pr-attachments.md)
- **Inspecting element attributes:** [references/element-attributes.md](references/element-attributes.md)
