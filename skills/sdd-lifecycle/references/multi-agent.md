# Multi-Agent Portability & Adapters

This SDD system is **agent-agnostic**: every AI coding agent (Antigravity, Claude Code, Codex, Cursor, Windsurf, GitHub Copilot, Gemini CLI) reads the exact same **Living Vault** (`AGENTS.md` + `docs/vault/` + `DESIGN.md`).

## 1. Universal Project Layout (Works in Every Agent)
```text
project-root/
├── AGENTS.md                    # Universal project rules + Do-Not-Repeat memory (read by all agents)
├── CLAUDE.md                    # Optional 2-line pointer to AGENTS.md (for Claude Code)
├── .cursor/rules/sdd.mdc        # Optional 3-line pointer to AGENTS.md (for Cursor)
├── .github/copilot-instructions.md # Optional 2-line pointer to AGENTS.md (for Copilot)
├── DESIGN.md                    # UI tokens & component contracts (Web / Mobile)
└── docs/vault/
    ├── changes/
    │   └── <feature>/
    │       ├── spec.md          # Scoped per-feature spec & AC-XX (default read unit)
    │       └── tasks.md         # Scoped per-feature Bolts, touched files & PASS evidence
    ├── CODEBASE.md              # Stage 0: Brownfield grounding (binding gate)
    ├── PRD.md                   # Stage 1: Product requirements, personas, journeys, REQ-XX, decision log
    ├── INTENT.md                # Stage 1: Lean binding contract, non-goals, canonical AC-XX
    ├── UNITS.md                 # Stage 2 & 3: Units, ordered Bolts, live status
    ├── MODEL_SPEC.md            # Stage 2 (ML/AI): Data, eval harness, guardrails
    └── RELEASE.md               # Stage 4: Production checklist, rollback, ops sign-off
```

## 2. Thin Adapter Shims (Zero Duplication)
Never copy-paste rules across agent files. Keep **all rules in `AGENTS.md`** and use 2-line pointers for other tools:

- **`CLAUDE.md` (Claude Code):**
  ```markdown
  @AGENTS.md
  Follow the SDD pipeline (`Ground → Intent → Units → Bolts → Release`) and Living Vault in `docs/vault/`.
  ```
- **`.cursor/rules/sdd.mdc` (Cursor):**
  ```markdown
  ---
  alwaysApply: true
  ---
  Follow `AGENTS.md` and the Spec-Driven Development Living Vault in `docs/vault/` strictly.
  ```
- **`.github/copilot-instructions.md` (GitHub Copilot):**
  ```markdown
  Follow `AGENTS.md` and the Spec-Driven Development Living Vault in `docs/vault/` strictly.
  ```

## 3. Global Machine Setup (Install Once per Agent)
To make **every** agent on this machine follow the same SDD workflow by default, copy or symlink the same global rule into each agent's global instruction path:
- **Antigravity / Gemini:** `~/.gemini/config/GEMINI.md` *(already active)*
- **Claude Code:** `~/.claude/CLAUDE.md`
- **Codex CLI:** `~/.codex/AGENTS.md`
- **OpenCode / other `AGENTS.md` tools:** `~/.config/<tool>/AGENTS.md`

## 4. Multi-Agent Handoff Protocol
Because all state lives in plain Markdown inside `docs/vault/` and `AGENTS.md`, you can switch agents mid-project (e.g., plan in Antigravity → build a Bolt in Claude Code → audit in Codex) with zero context loss:
1. Before switching agents, ensure the current Bolt's status and any new decisions are synced in `docs/vault/UNITS.md` and `AGENTS.md`.
2. In the new agent, simply say: *"Read `AGENTS.md` and `docs/vault/`, then continue with the next Bolt in `UNITS.md`."*
