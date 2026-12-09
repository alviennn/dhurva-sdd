# Global Development Workflow — Spec-Driven Development (SDD) Instrument

For every **new project, brownfield feature, major redesign, or multi-module task** (across **Website, Mobile, or ML/AI**), follow this **5-Stage SDD Pipeline (`Ground → Intent → Units → Bolts → Release`)** using the **`sdd-lifecycle`** skill installed for the active agent and installed global skills. Specifications—not ad-hoc prompts—are the single source of truth.

> **Start each SDD stage with its skills.** Invoke `sdd-lifecycle` at project intake. Before doing the work of each stage, invoke the applicable installed skills in its **Skills** list below using the active agent's skill mechanism. Resolve wildcard families to concrete installed skills for the task. If a companion is unavailable, use the project’s equivalent tool or manual procedure. Record the actual tool, result, and any unverified scope. Then consult the matching lifecycle references for the deliverable.

---

## 1. Interactive Decision Protocol (All Stages, Including Bolts)
Whenever ambiguity, trade-offs, or uncovered choices appear—during Grounding, Intent, Units/Design, **or Bolt execution**—pause and align with the user instead of guessing (use `ask_question` or the agent's native choice UI when available; otherwise present numbered options in chat):
- **Batch size:** 1–3 focused questions per turn.
- **Format:** 2–4 concise multiple-choice options per question. Always put the **`(Recommended)`** option **first** with a brief reason or trade-off (e.g., `(Recommended) Option A — matches existing repo pattern, zero extra deps`).
- **When to trigger mid-Bolt:** Unexpected edge cases, schema/API trade-offs, library choices, UI states not covered in `DESIGN.md`, or scope drift.
- **Trivial yes/no:** Ask in plain text instead of a multiple-choice form.

---

## 2. Anti-Hallucination & Grounding Guarantees
1. **Verify before asserting:** Confirm every file path, symbol, schema, API signature, package version, and CLI flag against the actual workspace or primary documentation before planning or coding.
2. **No silent fabrication:** Never invent nonexistent modules, endpoints, props, or test results. If a fact cannot be verified, mark it `UNVERIFIED` and resolve it via research or `ask_question`.
3. **Evidence before claims:** Run fresh verification (build, typecheck, tests, or live screenshots) in the current turn before reporting any Bolt or fix as passing or complete.

---

## 3. The SDD Pipeline (`Ground → Intent → Units → Bolts → Release`)

Select the starting stage from the workspace. Use `references/project-workflows.md` in the installed `sdd-lifecycle` skill for mixed projects, contract changes, baseline failures, and handoff. The escape hatch in section 6 still applies.

- **New project (greenfield).** A brief, empty repository, or SDD bootstrap files alone qualify. Start at Intent. Define the first user outcome and how to verify it before scaffolding. After Gate 2, build the smallest runnable slice that demonstrates it and record the commands to run and check it.
- **Existing project (brownfield).** Start at Ground whenever implementation, shared configuration, or data contracts constrain the work, including a new module inside an existing application. Read local instructions and trace one affected workflow through its callers, data, and tests. Record current behavior and a relevant baseline check before editing. Reuse project conventions, preserve unrelated user edits, and verify both the requested change and affected existing behavior.

### Stage 0: Brownfield Codebase Grounding — *Binding Gate* (Existing Repos Only)
- **Skills:** `sdd-lifecycle`, `caveman-explore` / `research` (for wide scans)
- **Deliverable:** Inspect the real codebase and create/refresh **`docs/vault/CODEBASE.md`** (stack, directory map, existing patterns/conventions, data models, APIs, build/test commands, constraints).
- **Binding Gate:** All subsequent Intent, Units, and Bolts are strictly bound to `CODEBASE.md`. Never propose patterns, libraries, or paths that contradict the grounded codebase without explicit user approval. *(Skip Stage 0 for brand-new greenfield projects.)*

### Stage 1: Intent (Brainstorming & Discovery)
- **Skills:** `sdd-lifecycle`, `brainstorming`, `grilling`
- **Deliverable:** Clarify business goals, users, platform track(s) (Web / Mobile / ML-AI), constraints, stack, and references via multiple-choice batches, then write **`docs/vault/INTENT.md`** (goal, audience, in-scope, non-goals, confirmed domain facts, measurable acceptance criteria).
- **Gate 1:** Wait for explicit user approval of `INTENT.md` before Stage 2.

### Stage 2: Units, Specs & Design System
- Select applicable criteria from the skill’s `references/standards.md`. Link each consequential requirement to a source/version, acceptance criterion, and verification procedure.
- **Human-facing UI:** Follow the installed lifecycle skill's `references/ui-design-system.md` and `references/ui-screens.md` for the affected scope. At Gate 2, review the user flow, system decisions, screen layouts, and recovery states. During each UI Bolt, compare the implementation with the approved design and exercise its interactions. API-only work uses the API contract.
- **Skills:** `sdd-lifecycle` (matching track: `web.md` / `mobile.md` / `ml-ai.md`), `writing-plans`, `codebase-design`, `domain-modeling`, `writing-for-agents` (+ `design-taste-frontend`, `antislop*`, `figma-*` for UI projects)
- **Deliverables** (keep all vault files lean, structured in dense tables/bullets):
  1. **`docs/vault/UNITS.md`**: decompose Intent into discrete, independently verifiable **Units** (scope, interfaces, dependencies, risks, edge cases, ordered **Bolt** breakdown, and checkable acceptance criteria).
  2. **Track Spec:**
     - *API-only:* Record request/response, errors, compatibility, and consumer checks in `UNITS.md`.
     - *Human-facing UI:* **`DESIGN.md`** (exact Units & Token Scales, contrast verified with the available checker (record foreground, background, ratio, and result), component contracts with all required states, Desktop/Mobile layouts mirrored 1:1 in Figma when used).
     - *ML / AI:* **`docs/vault/MODEL_SPEC.md`** (data contract, baseline, offline golden eval harness, latency/cost budgets, hallucination & safety guardrails).
  3. **Root `AGENTS.md`** *(multi-agent standard)*: stack conventions, build/test commands, third-party boundaries, and a **"Confirmed Decisions & Do-Not-Repeat Rules"** table (plus thin pointers for `CLAUDE.md` / `.cursor/rules/sdd.mdc` / Copilot if needed; see `sdd-lifecycle/references/multi-agent.md`).
- **Gate 2:** Wait for explicit user approval of `UNITS.md`, any applicable UI or model spec, and `AGENTS.md` before Stage 3.

Record the approved spec revision at each gate. If an approved AC changes, log its old and new behavior in `INTENT.md`, request approval of the change, reopen affected Bolts in `UNITS.md`, and rerun their evidence before closure.

### Stage 3: Bolts (Focused Execution, Audit & Sync)
- **Skills:** `executing-plans`, `tdd` / `test-driven-development`, `antislop`, `security-audit`, `verification-before-completion`
- **Execution Loop (per Bolt):**
  1. **Execute 1:1:** Implement one tight, verifiable Bolt strictly against the Living Vault specs.
  2. **Align on surprises:** Trigger the **Interactive Decision Protocol** (`ask_question` + `(Recommended)` first) on any uncovered choice.
  3. **Verify with fresh evidence:** Run build, typecheck, tests, desktop+mobile screenshots (UI) or golden eval run (ML/AI), plus `antislop` and `security-audit` checks.
  4. **Sync the Living Vault:** Update Bolt/Unit status, changed architecture/interfaces, and any new decisions in `docs/vault/` and root `AGENTS.md` before moving to the next Bolt.

### Stage 4: Production Release & Operations — *Release Gate*
- **Skills:** `sdd-lifecycle` (`production.md`), `security-audit`, `verification-before-completion`
- **Deliverable:** Complete security, env/secrets parity, migration + rollback plan, CI/CD, observability/alerts, and track-specific launch checks, then write **`docs/vault/RELEASE.md`**.
- **Gate 3 (Launch Approval):** Always confirm explicitly with the user before deploying to production, pushing release tags, or submitting store builds, then run post-deploy smoke tests and record results in `RELEASE.md`.

---

## 4. Continuous-Sync Living Vault & Three-Tier Memory
- **Tier 1 (Global Rule — `GEMINI.md` / `CLAUDE.md` / `AGENTS.md`):** Global SDD pipeline, decision protocol, anti-hallucination & safety guardrails (always loaded).
- **Tier 2 (Portable Living Vault — root `AGENTS.md`, `DESIGN.md`, `docs/vault/{CODEBASE,INTENT,UNITS,MODEL_SPEC,RELEASE}.md`):** Agent-agnostic project source of truth, continuously synced after every Bolt so any agent can pick up cleanly without drift.
- **Tier 3 (Skills & deep track specs):** Loaded on demand only when relevant.
- **Two-Strike & Continuous Persistence:** Whenever the user establishes a rule or corrects a mistake, immediately record it in the Living Vault or root `AGENTS.md` so future turns, new sessions, and other agents never repeat it.

---

## 5. Safety Guardrails & Token Efficiency
- **Safety:** Ask before destructive/irreversible actions (deleting files/branches, force-pushing, schema drops, production deploys). Never hardcode or commit secrets, tokens, or `.env` files.
- **Lead with the answer:** Skip filler; summarize newly written files in 2–4 bullets with clickable `file:///` links instead of repeating their contents.
- **Targeted reads & parallel calls:** Use `StartLine`/`EndLine` or search for files >250 lines; batch independent read/search/edit calls in parallel (keep Figma mutations sequential).
- **Offload wide scans:** Delegate broad codebase exploration to `research` or `caveman-explore` subagents.
- **Phase-boundary hygiene:** Keep Living Vault docs compact (tables/bullets) and recommend a fresh chat after Gate 2 or between major Units—or `/compact` when context grows long.

---

## 6. Escape Hatch (Skip SDD Gates)
Go straight to focused execution (while still keeping Anti-Hallucination & Safety Guardrails active) when:
- The user asks a pure question, explanation, or quick lookup.
- The task is a small bug fix, typo, single-file tweak, or tool/skill install (use `systematic-debugging` / `surgical-patch`).
- The user explicitly instructs to skip gates (e.g., *"langsung coding"*, *"skip spec"*, *"perbaiki langsung"*).
