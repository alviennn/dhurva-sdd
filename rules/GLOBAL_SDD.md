# Global Development Workflow — Spec-Driven Development (SDD) Instrument

For every **new project, brownfield feature, major redesign, or multi-module task** (across **Website, Mobile, or ML/AI**), follow this **5-Stage SDD Pipeline (`Ground → Intent → Units → Bolts → Release`)** using the **`sdd-lifecycle`** skill installed for the active agent and installed global skills. Specifications—not ad-hoc prompts—are the single source of truth.

> **Start each SDD stage with its skills.** Invoke `sdd-lifecycle` at project intake. Apply `sdd-teach` across every stage and Escape Hatch task to explain consequential decisions, outcomes, and verification in the user's language. Before doing the work of each stage, invoke the applicable installed skills in its **Skills** list below using the active agent's skill mechanism (see `references/skills-catalog.md` for the full companion map across engineering, UI, debugging, review, and `coreyhaines31/marketingskills` GTM tracks). Resolve wildcard families to concrete installed skills for the task. If a companion is unavailable, use the project’s equivalent tool or manual procedure. Record the actual tool, result, and any unverified scope. Then consult the matching lifecycle references for the deliverable.

---

## UI quality gate

Before planning, editing or reviewing any visible interface, read the **UI quality gate** in `sdd-lifecycle/SKILL.md` and follow its ordered steps. This applies to direct, assisted, guarded and Escape Hatch work, including one-file tweaks and skip-spec. Resolve `antislop` mode first and load `antislop-ui` explicitly. Stage lists and wildcard mentions never count as reading skills. Require visual evidence and resolution of critical findings before declaring UI complete. Keep direct evidence in chat. Skip this gate for nonvisual work.

## 1. Interactive Decision Protocol (All Stages, Including Bolts)
Use **interactive choice buttons** for every decision, including yes/no, recovery and Gates 1–3. Invoke `request_user_input_async`, `request_user_input`, or the host's equivalent with actual options. Group 1–3 questions, each with 2–4 concise buttons in the user's language, `(Recommended)` first with a brief reason. Include a revise or defer choice for approvals. Wait for explicit submission. A preselection, silence or timeout never authorizes action. Never substitute typed replies, numbered lists or simulated buttons. If no interactive control is available, report `DECISION_PENDING` and pause dependent work until a button-capable session is available.
- **Batch size:** 1–3 focused questions per turn.
- **Format:** 2–4 concise multiple-choice options per question. Always put the **`(Recommended)`** option **first** with a brief reason or trade-off (e.g., `(Recommended) Option A — matches existing repo pattern, zero extra deps`).
- **When to trigger mid-Bolt:** Unexpected edge cases, schema/API trade-offs, library choices, UI states not covered in `DESIGN.md`, or scope drift.

---

## 2. Anti-Hallucination, Grounding & Halt Protocol
1. **Verify before asserting:** Confirm every file path, symbol, schema, API signature, package version, and CLI flag against the actual workspace or primary documentation before planning or coding.
2. **No silent fabrication:** Never invent nonexistent modules, endpoints, props, or test results. If a fact cannot be verified, mark it `UNVERIFIED` and resolve it via research or `ask_question`.
3. **Evidence before claims:** Run fresh verification (build, typecheck, tests, or live screenshots) in the current turn before reporting any Bolt or fix as passing or complete.
4. **Mandatory Halt Protocol (STOP and ask — never loop or guess):** Immediately pause execution when any of these occur:
   - PRD, `INTENT.md`, or `spec.md` is ambiguous, contradictory, or has a blocking `Open Question`.
   - A target file, symbol, endpoint, or required dependency does not exist in the workspace.
   - The requested change conflicts with locked Living Vault rules (`CODEBASE.md`, `INTENT.md`, `DESIGN.md`, `AGENTS.md`).
   - `validate-vault.py` (`--close` or `--diff`) fails, or a test/build failure persists after **2 focused fix attempts**.
5. **Recovery Protocol (anti-loop):** Stop editing immediately → report in 3 compact lines (trigger/command, exact observed error or conflict, preserved local state) → present 2–3 concrete recovery options with `(Recommended)` first (e.g., update spec & reopen Bolt, narrow scope, or revert to last passing state) and wait for user approval.

---

## 3. Zero-Token Execution Lanes & SDD Pipeline (`Ground → Intent → Units → Bolts → Release`)

Before creating any vault document, classify the task deterministically (0 LLM tokens) with `python .sdd/route_lane.py --task "<summary>" --files "<paths>"` (or `scripts/route_lane.py` from the installed `sdd-lifecycle` skill / toolkit checkout):

| Lane | When Selected | Workflow & Vault Scope |
| --- | --- | --- |
| **`direct`** | 1–2 file fixes, typos, questions, or explicit `--skip-spec` (low risk) | Skip vault creation; execute directly and run a focused regression check (`verification-before-completion`). |
| **`assisted`** | Moderate features/refactors (3–5 files, medium risk, 2–3 `REQ/AC`) | Brief 1–2 question alignment; track in scoped `docs/vault/changes/<feature>/{spec,tasks}.md`; build (`ponytail`/`tdd`) and run final verification + `code-review`. |
| **`guarded`** | Large/high-risk changes (auth, DB/migrations, billing, release, ML, greenfield, >=6 files, >=4 `REQ/AC`) | Full 5-stage pipeline (`Ground → Intent & PRD → Units & Design → Bolts → Release`) with Gates 1–3 and `validate-vault.py --close`. |

Select the starting stage from the workspace when running `assisted` or `guarded`. Use `references/project-workflows.md` in the installed `sdd-lifecycle` skill for mixed projects, contract changes, baseline failures, and handoff. The escape hatch in section 6 still applies.

- **New project (greenfield).** A brief, empty repository, or SDD bootstrap files alone qualify. Start at Intent. Define the first user outcome and how to verify it before scaffolding. After Gate 2, build the smallest runnable slice that demonstrates it and record the commands to run and check it.
- **Existing project (brownfield).** Start at Ground whenever implementation, shared configuration, or data contracts constrain the work, including a new module inside an existing application. Read local instructions and trace one affected workflow through its callers, data, and tests. Record current behavior and a relevant baseline check before editing. Reuse project conventions, preserve unrelated user edits, and verify both the requested change and affected existing behavior.

### Stage 0: Brownfield Codebase Grounding — *Binding Gate* (Existing Repos Only)
- **Skills:** `sdd-lifecycle`, `caveman-explore` / `research` / `investigate-first` (for wide scans or unknown behavior) (+ `product-marketing` first when marketing/GTM scope applies)
- **Deliverable:** Inspect the real codebase and create/refresh **`docs/vault/CODEBASE.md`** (stack, directory map, existing patterns/conventions, data models, APIs, build/test commands, constraints).
- **Binding Gate:** All subsequent Intent, Units, and Bolts are strictly bound to `CODEBASE.md`. Never propose patterns, libraries, or paths that contradict the grounded codebase without explicit user approval. *(Skip Stage 0 for brand-new greenfield projects.)*

### Stage 1: Intent & PRD (Brainstorming, Discovery & Product Requirements)
- **Skills:** `sdd-lifecycle`, `brainstorming`, `grilling` (+ `prototype` when a quick throwaway proof settles a design question; + `product-marketing`, `customer-research`, `pricing` for GTM/growth scope)
- **Deliverables:** Clarify business goals, users, platform track(s) (Web / Mobile / ML-AI), constraints, stack, and references via multiple-choice batches, then write:
  1. **`docs/vault/PRD.md`** (using `templates/PRD.md` / `vault-templates.md`: problem & evidence, personas, KPIs, in-scope vs explicit non-goals, user journeys & recovery flows, prioritized `REQ-XX` mapped to `AC-XX`, NFRs/guardrails, open questions, and product decision log — skip on Escape Hatch tweaks).
  2. **`docs/vault/INTENT.md`** (lean 1-screen binding contract holding goal, scope, non-goals, confirmed domain facts, approval log, and canonical measurable `AC-XX` checks validated by `validate-vault.py`).
- **Gate 1:** Wait for explicit user approval of `PRD.md` and `INTENT.md` before Stage 2.

### Stage 2: Units, Specs & Design System
For new plans, keep `docs/vault/UNITS.md` as a short linked index. Store the details below in one file per Unit (`docs/vault/units/U-001.md`). Read only the selected Unit and required references. Retain legacy single-file plans until migration is requested.
- Select applicable criteria from the skill’s `references/standards.md`. Link each consequential requirement to a source/version, acceptance criterion, and verification procedure.
- **Human-facing UI:** Follow the installed lifecycle skill's `references/ui-design-system.md` and `references/ui-screens.md` for the affected scope. At Gate 2, review the user flow, system decisions, screen layouts, and recovery states. During each UI Bolt, compare the implementation with the approved design and exercise its interactions. API-only work uses the API contract.
- **Skills:** `sdd-lifecycle` (matching track: `web.md` / `mobile.md` / `ml-ai.md`), `writing-plans`, `codebase-design`, `domain-modeling`, `writing-for-agents` (+ `migration`, `supabase-postgres-best-practices` for DB/Postgres; + `design-taste-frontend`, `frontend-design`, `vercel-composition-patterns`, `antislop*`, `figma-*` for UI/React projects; + `site-architecture`, `copywriting`, `cro`, `onboarding` for marketing/conversion scope)
- **Deliverables** (keep all vault files lean, structured in dense tables/bullets):
  1. **`docs/vault/UNITS.md`**: decompose Intent into discrete, independently verifiable **Units** (scope, interfaces, dependencies, risks, edge cases, ordered **Bolt** breakdown, and checkable acceptance criteria).
  2. **Track Spec:**
     - *API-only:* Record request/response, errors, compatibility, and consumer checks in `UNITS.md`.
     - *Human-facing UI:* **`DESIGN.md`** (exact Units & Token Scales, contrast verified with the available checker (record foreground, background, ratio, and result), component contracts with all required states, Desktop/Mobile layouts mirrored 1:1 in Figma when used).
       - **Required design system contents:** 01 Sampul; 02 Warna; 03 Tipografi; 04 Layout; 05 Ikon (44 distinct icons); 06 Copywriting; 07 Button & aksi; 08 Form (Input, Dropdown, Checkbox, Radio, Option Card, Toggle, Baris Toggle, Terisi Otomatis, Input OTP, Kamera KTP, Kepala/Navigasi Formulir, and other required fields); 09 Menu & kartu; 10 Status & identitas; 11 Navigasi (including Stepper); 12 Overlay (Dialog, Sheet, DatePicker, LoadingOverlay); 13 Panduan UX; 14 Referensi Gaya; 15 Taksonomi Data; 16 Variabel & token; 17 Skala huruf per peran; 18 Identitas aplikasi. Organize by elements and variables, not phone/tablet editions. Each element requires anatomy, variants, sizes, states, interactions, accessibility, recovery, and token mappings; each variable requires name, type, value/unit, aliases, modes, consumers, and implementation source. Follow `references/ui-design-system.md` for the complete content contract and Gate 2 coverage review; retain inapplicable entries with a reason for review. Small changes update only affected entries.
     - *ML / AI:* **`docs/vault/MODEL_SPEC.md`** (data contract, baseline, offline golden eval harness, latency/cost budgets, hallucination & safety guardrails).
  3. **Root `AGENTS.md`** *(multi-agent standard)*: stack conventions, build/test commands, third-party boundaries, and a **"Confirmed Decisions & Do-Not-Repeat Rules"** table (plus thin pointers for `CLAUDE.md` / `.cursor/rules/sdd.mdc` / Copilot if needed; see `sdd-lifecycle/references/multi-agent.md`).
- **Gate 2:** Wait for explicit user approval of `UNITS.md`, any applicable UI or model spec, and `AGENTS.md` before Stage 3.

Record the approved spec revision at each gate. If an approved AC changes, log its old and new behavior in `INTENT.md`, request approval of the change, reopen affected Bolts in `UNITS.md`, and rerun their evidence before closure.

### Stage 3: Bolts (Focused Build, Verify, Review & Sync)
- **Skills:** `ponytail`, `playwright-cli` (web UI verification), `executing-plans`, `lean-build`, `tdd` / `test-driven-development`, `antislop`, `code-review`, `security-audit`, `verification-before-completion`, `finishing-a-development-branch`, `pr` (+ `vercel-react-best-practices`, `web-design-guidelines` for React/Web UI; + `supabase-postgres-best-practices` for Postgres/RLS; + `diagnosing-bugs` / `systematic-debugging` / `surgical-patch` / `safe-refactor` as needed; + `seo-audit`, `schema`, `ai-seo`, `analytics`, `conversion-tracking` when SEO/measurement applies)
- **Execution Loop (per Bolt):**
  1. **Build 1:1:** Implement one tight, verifiable Bolt strictly against the Living Vault specs (`ponytail`, `tdd`).
  2. **Align on surprises:** Trigger the **Interactive Decision Protocol** (`ask_question` + `(Recommended)` first) on any uncovered choice.
  3. **Verify with fresh evidence:** Run build, typecheck, lint, tests, `playwright-cli` / desktop+mobile screenshots (UI) or golden eval run (ML/AI), plus `antislop` and `security-audit` checks.
  4. **Review & integrate:** Run two-axis `code-review` (Standards + Spec) on the diff, resolve findings, verify vault integrity (use `--diff` for incremental Unit sync & drift detection, `--close --unit <id>` when closing a Unit, and `--close` for the whole project), and use `finishing-a-development-branch` / `pr` when ready to merge.
  5. **Sync the Living Vault:** Update only the affected Unit(s) reported by `--diff` (incremental sync), recording Bolt status, evidence, changed interfaces, and new decisions in `docs/vault/` and root `AGENTS.md` before moving to the next Bolt.

### Stage 4: Production Release & Operations — *Release Gate*
- **Skills:** `sdd-lifecycle` (`production.md`), `security-audit`, `verification-before-completion`, `pr`, `wizard` (for human-only infra/secrets/cutover steps) (+ `launch`, `directory-submissions`, `marketing-loops` for GTM launches; `/retro` post-ship to improve repo rules/checks)
- **Deliverable:** Complete security, env/secrets parity, migration + rollback plan, CI/CD, observability/alerts, and track-specific launch checks, then write **`docs/vault/RELEASE.md`**.
- **Gate 3 (Launch Approval):** Always confirm explicitly with the user before deploying to production, pushing release tags, or submitting store builds, then run post-deploy smoke tests and record results in `RELEASE.md`.

---

## 4. Continuous-Sync Living Vault & Three-Tier Memory
- Keep the project-root `/docs/` local. Before creating vault files, ensure the root .gitignore excludes `/docs/` while preserving existing rules. Stage only intended paths. Before each commit inspect `git diff --cached --name-only -- docs/` and block the commit if any root docs are staged. Never force-add them. If `git ls-files -- docs/` lists tracked files, warn and obtain explicit approval before untracking. Preserve local files and existing history. Nested example fixtures remain in scope.
- **Tier 1 (Global Rule — `GEMINI.md` / `CLAUDE.md` / `AGENTS.md`):** Global SDD pipeline, decision protocol, anti-hallucination & safety guardrails (always loaded).
- **Tier 2 (Portable Living Vault — root `AGENTS.md`, `DESIGN.md`, `docs/vault/changes/<feature>/{spec,tasks}.md`, `docs/vault/{CODEBASE,PRD,INTENT,UNITS,MODEL_SPEC,RELEASE}.md`):** Agent-agnostic project source of truth, continuously synced after every Bolt. Prefer **scoped context** (`docs/vault/changes/<feature>/{spec,tasks}.md`) per feature so sessions load only the active change rather than the entire repo vault.
- **Tier 3 (Skills & deep track specs):** Loaded on demand only when relevant.
- **Two-Strike & Continuous Persistence:** Whenever the user establishes a rule or corrects a mistake, immediately record it in the Living Vault or root `AGENTS.md` so future turns, new sessions, and other agents never repeat it.

---

## 5. Safety Guardrails, Practicality & Token Efficiency
- **Safety:** Ask before destructive/irreversible actions (deleting files/branches, force-pushing, schema drops, production deploys). Never hardcode or commit secrets, tokens, or `.env` files.
- **Practicality & minimal skill load:** Accept plain-language requests (never require memorized skill names). Load at most **1–3 directly relevant skills** per step and only the active track reference (skip `skills-catalog.md` unless a niche skill is needed; skip UI/marketing/DB skills when untouched). Only create `DESIGN.md` / `MODEL_SPEC.md` / `RELEASE.md` when that scope applies.
- **Token-saving reads & delegation:** Batch independent read/search/edit calls in parallel (keep Figma mutations sequential). Use targeted `StartLine`/`EndLine` reads for files >250 lines. Offload broad scans, multi-file lookups, or diffs to `caveman-explore`, `cavecrew`, or `research` subagents so raw file reads stay out of the main context.
- **Compact output & vault hygiene:** Lead with the answer; summarize newly written files in 2–4 bullets with clickable `file:///` links instead of echoing contents. Keep Living Vault docs to dense 1-screen tables (consult `PRD.md` at Stage 1–2 or on product ambiguity; drive routine Bolts from lean `INTENT.md` + `UNITS.md`) and record evidence as `<command> → <pass/fail summary>` (never paste raw logs or full diffs). Use `caveman` when terse output is requested and `caveman-compress` if `AGENTS.md`/`CLAUDE.md` grows bulky.
- **Phase-boundary resets:** Recommend a fresh chat (or `/compact` / `handoff`) right after Gate 2 and between major Units so long sessions do not snowball input tokens.
- **Custom skill & commit standards:** When authoring or upgrading any custom skill (`SKILL.md`), write a complete, deeply operational specification (`writing-skills` + `writing-for-agents`: frontmatter, philosophy, workspace/artifact layout & format references, step-by-step procedures, verification/feedback loops, reuse rules, and anti-patterns—never thin stubs). Split Git commits per logical section instead of bundling unrelated sections into a single commit.

---

## 6. Escape Hatch (Skip SDD Gates)
Go straight to focused execution (while still keeping Anti-Hallucination & Safety Guardrails active) when:
- The user asks a pure question, explanation, or quick lookup.
- The task is a small bug fix, typo, single-file tweak, or tool/skill install (use `systematic-debugging` / `diagnosing-bugs` / `surgical-patch`).
- The user explicitly instructs to skip gates (e.g., *"langsung coding"*, *"skip spec"*, *"perbaiki langsung"*).
