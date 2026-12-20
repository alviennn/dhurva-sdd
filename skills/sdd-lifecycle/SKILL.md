---
name: sdd-lifecycle
description: >-
  Complete Spec-Driven Development (SDD) playbook for Website, Mobile, and ML/AI
  projects from initial grounding through production release. Load when starting
  a new project, brownfield feature, major redesign, multi-module architecture,
  or production launch so only the relevant domain track and vault templates are
  loaded on demand. Also use before designing, changing or reviewing visible UI,
  including small styling fixes and skip-spec requests in any lane.
---

# Universal Spec-Driven Development (`sdd-lifecycle`)

Single unified SDD instrument for **Website**, **Mobile**, and **ML/AI** systems—from discovery to production operations.

## UI quality gate

Use for visible UI in every lane, even direct and skip-spec. Skip for nonvisual work. Run the steps separately, opening each named SKILL.md before using it. Reuse skills already read this session. If missing, name the gap and apply the concrete checks below manually. Never claim a skill ran from its catalog entry.

1. **Start before planning.** Read `antislop`, resolve and announce its mode per its own instructions. In `during` mode read `antislop-ui` now and apply both through implementation. In `after` mode defer AntiSlop checks to review and respect its fix selection. For review-only requests inspect the existing result without editing.
2. **Choose direction.** Read `design-taste-frontend` and `frontend-design`. Identify the user's primary task, actual content and an existing screen, approved reference or product constraint. Explain one concrete hierarchy or spacing choice and one rejected generic pattern. Preserve the existing system and scope. For a tiny fix one sentence suffices. For example, align a login action with the form fields and keep secondary help quiet. Avoid adding another panel around the button.
3. **Check before building.** For new layouts use `references/ui-design-system.md` and `references/ui-screens.md`. Walk through real copy, first action, typography, contrast, grouping and narrow-screen order. Challenge repeated cards, decorative gradients, identical sections and placeholder metrics. Keep only patterns justified by the task or approved design. Resolve conflicts before implementation. Apply `antislop-layoutmobile` for mobile layout in during mode, or at review in after mode. Preserve approval gates where required.
4. **Inspect the render.** Use `playwright-cli` for web or the platform equivalent. Open desktop and mobile screenshots for responsive web, or each targeted size for native UI. Compare matching content and state with the chosen direction. Test the affected action, keyboard focus and relevant recovery states. For design-only work inspect the mockups and mark runtime checks pending. Never infer visual quality from a build.
5. **Critique and repeat.** In after mode load `antislop-ui` now. Use `visual-audit` and `design-critique` on the rendered evidence. Identify the first focal point, any competing decoration and specific deviations. Treat obscured actions, unreadable content, broken mobile layout or violations of approved visual constraints as critical. Fix within authorized scope and inspect fresh captures again. If evidence is missing mark it UNVERIFIED. Block visual sign-off on missing required evidence or unresolved critical findings.

Record skills actually read and decisions applied, viewport/state, artifact paths, interaction results, findings, corrections and remaining limits. Use chat for direct, scoped tasks for assisted and Bolt evidence for guarded. Do not create vault files for direct work.

## 1. Progressive Disclosure — Load Only What Applies

Use **interactive choice buttons** for every decision, including yes/no, recovery and Gates 1–3. Invoke `request_user_input_async`, `request_user_input`, or the host's equivalent with actual options. Group 1–3 questions, each with 2–4 concise buttons in the user's language, `(Recommended)` first with a brief reason. Include a revise or defer choice for approvals. Wait for explicit submission. A preselection, silence or timeout never authorizes action. Never substitute typed replies, numbered lists or simulated buttons. If no interactive control is available, report `DECISION_PENDING` and pause dependent work until a button-capable session is available.
Use `sdd-teach` throughout all five stages and on the fast path. Explain consequential decisions and show the user how each result was verified.

**Keep SDD lightweight, useful, and token-efficient:**
- Accept plain-language requests (never ask the user to memorize skill names) and load at most **1–3 directly relevant skills** per step; skip unrelated tracks and only open `skills-catalog.md` when looking up a specialized skill.
- Keep vault docs compact: for feature/change work, use **scoped context** under `docs/vault/changes/<feature>/{spec,tasks}.md` and read only `AGENTS.md` + that change folder (open root `CODEBASE.md`/`INTENT.md`/`UNITS.md`/`DESIGN.md` only when shared contracts or design tokens are touched). Log verification as `<command> → <pass/fail summary>` (no raw log dumps).
- Offload wide repo exploration or isolated sub-tasks to `caveman-explore`, `cavecrew`, or `research` subagents; use targeted line-range reads for large files, recommend a fresh session (or `/compact`) after Gate 2 and between major Units, and use the Escape Hatch for small fixes.

At the start of each stage, invoke its applicable installed companion skills. For a new project begin Intent with `brainstorming` and `grilling` (and `prototype` if a quick proof is needed). For an existing project begin Ground with `caveman-explore`, `research`, or `investigate-first` when a wide scan or diagnosis is needed, then use the Intent skills. When entering UI or web engineering, invoke the applicable installed `design-taste-frontend`, `frontend-design`, `vercel-composition-patterns`, `vercel-react-best-practices`, `web-design-guidelines`, `antislop*`, or `figma-*` skills alongside the planning/verification skills (and `supabase-postgres-best-practices` for Postgres/Supabase schemas and queries). For marketing, CRO, SEO, analytics, or go-to-market scope, start with `product-marketing` and load only the matching `marketingskills` entries for the active stage. See [skills-catalog.md](./references/skills-catalog.md) for the full stage-by-stage companion catalog (including Matt Pocock engineering skills, Superpowers, Anthropic/Vercel/Supabase official skills, AntiSlop, Caveman, and `coreyhaines31/marketingskills`). If a companion is unavailable, run an equivalent check and record the method and limitations. Use the agent's catalog to resolve each family to a concrete skill.

Do **not** load every reference file. Read only the track(s) matching the active project:
- **Always on project start / new vault:** [vault-templates.md](./references/vault-templates.md)
- **Selecting a project workflow, planning a migration, or recovering an incomplete Bolt:** [project-workflows.md](./references/project-workflows.md). Read the matching route and affected boundaries.
- **Multi-agent setup (Claude Code, Codex, Cursor, Copilot, etc.):** [multi-agent.md](./references/multi-agent.md)
- **Website / Web App / API / Full-Stack:** [web.md](./references/web.md)
- **Mobile (iOS / Android / Flutter / React Native):** [mobile.md](./references/mobile.md)
- **UI foundations, components, or redesign:** [ui-design-system.md](./references/ui-design-system.md). Use its DESIGN.md outline and inventory the project's existing library.
- **Screen or flow design:** [ui-screens.md](./references/ui-screens.md). Connect each changed screen to its task, state transitions, fixtures, and implementation evidence.
- **ML / AI / LLM / RAG / Agents / Data:** [ml-ai.md](./references/ml-ai.md)
- **Choosing acceptance and release checks:** [standards.md](./references/standards.md) maps primary sources to evidence for each domain.
- **Selecting companion skills (engineering, UI, review, debugging, or Marketing/GTM):** [skills-catalog.md](./references/skills-catalog.md) maps all installed companion skills and `coreyhaines31/marketingskills` to Stages 0–4 and Escape Hatch.
- **Before staging / production launch:** [production.md](./references/production.md)

*(Hybrid projects—e.g. Mobile + Web API + AI backend—load the relevant tracks only as each Unit enters Stage 2/3.)*

---

## 2. Execution Lanes & 5-Stage Pipeline

Use the Mega-SDD document structure adapted in references/vault-templates.md. Start with the six-section team PRD and a concise INTENT. For guarded plans, write context.md with stable flow, data, constraint, decision and open-question IDs. Derive each Unit from one verifiable outcome and cite both PRD and context. Use the Unit frontmatter and sections in the template. Keep section headings under the numeric Unit heading at level three. Keep target_files and the Files line identical. State acceptance tests as verified commands or mark them UNVERIFIED. Preserve existing human decisions and legacy plans. Generate only documents applicable to this project.

Keep the project-root `/docs/` local. Before creating vault files, ensure the root .gitignore excludes `/docs/` while preserving existing rules. Stage only intended paths. Before each commit inspect `git diff --cached --name-only -- docs/` and block the commit if any root docs are staged. Never force-add them. If `git ls-files -- docs/` lists tracked files, warn and obtain explicit approval before untracking. Preserve local files and existing history. Nested example fixtures remain in scope.

At intake, run the installed skill's scripts/workflow.py inspect with the project root, task and affected files. Use its guarded result for high risk even when the legacy router reports direct for skip-spec. Resolve BLOCKED issues before dependent work. For guarded work, bind the active Unit's existing files and contracts before editing. Use preview for UI artifacts, checkpoint and resume at handoff, sync for external changes and delivery to check evidence. See references/project-workflows.md for usage. Never treat a presence check as an independent review.

Before drafting any vault file, run the zero-token router `python .sdd/route_lane.py --task "<summary>"` (or `scripts/route_lane.py` inside the installed `sdd-lifecycle` skill / toolkit checkout) and follow its lane:
- **`direct`:** Small 1–2 file fix, typo, or explicit fast-path → skip vault creation; fix and run a focused regression check.
- **`assisted`:** Moderate feature/refactor (3–5 files or medium risk) → brief clarification, scoped `docs/vault/changes/<feature>/{spec,tasks}.md`, build (`ponytail`/`tdd`), and verify + review.
- **`guarded`:** Large or high-risk work (auth, schema/migrations, billing, release, ML, greenfield, >=6 files, >=4 `REQ/AC`) → full 5-stage pipeline with Gates 1–3 and `--close`.

Choose the entry point from the actual workspace. A repository containing only a brief and toolkit files starts at Stage 1. A feature that depends on existing code, data, or shared build configuration starts at Stage 0, even when its own directory is new. Apply the project’s fast path for small fixes where appropriate.

- **Greenfield:** In `INTENT.md`, describe the first user workflow, its success criterion, and constraints on stack choices. In `UNITS.md`, plan a runnable first slice. After Gate 2, implement it and verify the setup, run, and check commands before recording them in `AGENTS.md`.
- **Brownfield:** Read the repository instructions and inspect local changes. Trace the affected entry point to its callers, storage, and tests as applicable. In `CODEBASE.md`, record current behavior and the baseline command and result, including any pre-existing failure or reason the check could not run. Scope the Bolt to the requested behavior and preserve unrelated edits. Rerun the baseline alongside a check for the new behavior and report any remaining verification gap.

### Stage 0: Brownfield Codebase Grounding (*Binding Gate* — Existing Repos Only)
1. Inspect the real workspace (`caveman-explore` / `research` for wide scans).
2. Write/refresh `docs/vault/CODEBASE.md` using [vault-templates.md](./references/vault-templates.md): stack & versions, directory map, architecture patterns, data/API schemas, existing UI tokens or ML pipelines, build/test/lint commands, and hard constraints.
3. **Binding Rule:** Every subsequent Intent, Unit, and Bolt must strictly conform to `CODEBASE.md`. Contradicting an existing convention requires explicit user approval via `ask_question`.

### Stage 1: Intent & PRD (Brainstorming, Framing & Requirements)
1. Clarify goals and trade-offs using the interactive buttons above.
2. Confirm: target users/personas, problem evidence, business KPI/success metric, platform track(s) (Web / Mobile / ML-AI), explicit non-goals, constraints (budget, latency, privacy, offline, compliance), and stack.
3. Write `docs/vault/PRD.md` (problem, personas, metrics, scope/non-goals, user journeys, prioritized `REQ-XX` mapped to `AC-XX`, NFRs/guardrails, open questions, decision log) and the lean binding contract `docs/vault/INTENT.md` (canonical `AC-XX` list validated by `validate-vault.py`).
4. **Gate 1:** Explicit user approval of `PRD.md` and `INTENT.md`.

### Stage 2: Units, Specs & Design System
1. Read the matching domain track reference (`web.md`, `mobile.md`, and/or `ml-ai.md`).
2. Derive independently testable outcomes from the approved flows. Write a short `docs/vault/UNITS.md` index in dependency order and one focused `docs/vault/units/U-001.md` per Unit using references/vault-templates.md. Keep contracts, paths, risks, AC IDs, ordered Bolts and evidence in the owning file only. Preserve stable IDs and link dependencies. Avoid repeating the PRD.
3. Produce track-specific specs:
   - **API-only:** Keep request/response, errors, compatibility and consumer checks in the owning Unit.
   - **Human-facing UI:** `DESIGN.md` (WCAG AA palette, typography, spacing/grid/radius/z-index units, component states `default/hover/focus/disabled/empty/loading/error`, responsive/safe-area rules) + Figma Variables/Screens 1:1 when Figma is used.
   - **ML / AI:** Data Contract, Baseline & Offline Eval Spec (golden dataset, metrics, latency/cost budget, hallucination/safety guardrails) inside `docs/vault/MODEL_SPEC.md`.
4. Lock project conventions and **Confirmed Decisions & Do-Not-Repeat Rules** in root **`AGENTS.md`** (universal across all agents; add thin shims from [multi-agent.md](./references/multi-agent.md) if using Claude Code, Cursor, or Copilot).
5. **Gate 2:** Explicit user approval of `UNITS.md`, applicable UI or model specs, and `AGENTS.md`.

Record the approved revision for each gate. For a changed AC, log the delta and approval, reopen impacted Bolts, and replace superseded evidence after rerunning checks.

### Stage 3: Bolts (Iterative Build, Verify, Review & Living Vault Sync)
Choose the next unblocked Unit from the index. When the ID is known, open only its file or run `python scripts/workflow.py unit . --unit 4` using the installed skill script. Read specific referenced contracts only as needed. Never load every Unit into agent context. Existing monolithic plans remain supported. For each Bolt in the selected Unit:
1. **Build 1:1** against the locked specs (`tdd`, `executing-plans`, `lean-build`). For implementation, invoke `ponytail` to choose the smallest change that meets every approved acceptance criterion.
2. **Pause & Align** using multiple-choice options (`(Recommended)` first) on any uncovered trade-off, edge case, or scope change.
3. **Verify with fresh evidence** in the current turn (`verification-before-completion`):
   - Code: build, typecheck, lint, unit/integration tests.
   - Browser UI: invoke `playwright-cli` to exercise the changed flow and its recovery state at the approved viewports. Run the relevant existing end-to-end tests and link the result to the Bolt acceptance criterion.
   - UI (Web/Mobile): real desktop + mobile/device screenshots + accessibility/contrast checks (`antislop*`, `web-design-guidelines`).
   - React / Postgres (when applicable): apply `vercel-react-best-practices` and `supabase-postgres-best-practices` during build and diff review.
   - ML/AI: reproducible eval run against golden dataset (quality, latency, cost, failure cases).
   - Security: targeted `security-audit` on auth, inputs, secrets, permissions, and prompt/data boundaries.
4. **Review & Integrate:** Run two-axis `code-review` (Standards + Spec) against the base commit/branch (or `requesting-code-review` / `caveman-review`) and resolve findings. Check for unplanned file drift and affected Units with `--diff` (`python .sdd/validate-vault.py . --diff`), then verify closure with `--close --unit <id>` (or `--change <feature>` for scoped changes; global-only installs use `scripts/validate-vault.py` inside the installed lifecycle skill). Use `finishing-a-development-branch` and `pr` when ready to merge.
5. **Incremental Living Vault Sync:** Update only the affected Unit(s) reported by `--diff` (or `docs/vault/changes/<feature>/tasks.md`), recording Bolt status, `PASS:` evidence, changed schemas/interfaces, and any new user rules in root `AGENTS.md`.

### Stage 4: Production Release & Operations (*Release Gate*)
1. Load [production.md](./references/production.md).
2. Rerun the acceptance checks, inspect their actual results, and run the validator with `--close` across the whole project and complete the full pre-flight audit (`security-audit`, env/secrets parity, migrations + rollback, CI/CD, observability/alerts, track-specific launch checks).
3. Use `wizard` for human-only infrastructure, secrets, or cutover steps, `pr` for the release PR with before/after evidence, and GTM launch skills (`launch`, `directory-submissions`, `marketing-loops`) when shipping a public launch.
4. Write `docs/vault/RELEASE.md` with fresh verification evidence, rollback procedure, and post-deploy smoke test results.
5. **Gate 3 (Launch Approval):** Never deploy, push production tags, or submit store builds without explicit user confirmation. After post-deploy smoke tests pass, optionally run `/retro` to fold lessons back into `AGENTS.md` and automated checks.

---

## 3. Halt Protocol & Anti-Loop Recovery
Stop editing and ask the user immediately—never guess or retry blindly—when:
- **Ambiguous / conflicting spec:** PRD/spec has a blocking `Open Question` or contradicts an approved `AC-XX` / `CODEBASE.md` / `DESIGN.md` rule.
- **Missing target:** An expected file, symbol, migration, or dependency is absent from the workspace.
- **Validation or check failure:** `validate-vault.py` (`--close` / `--diff`) fails, or the same test/build check still fails after **2 focused fix attempts**.

**Recovery steps:** (1) Halt edits and preserve local state; (2) state the exact trigger, observed error/diff, and affected Bolt/AC in 2–3 lines; (3) offer 2–3 recovery choices (`(Recommended)` first—e.g., clarify & update spec, align out-of-plan diff, or roll back the Bolt) and wait for confirmation. See [project-workflows.md](./references/project-workflows.md) for partial-Bolt handoff and baseline-failure handling.

---

## 4. Universal Living Vault Layout (Multi-Agent Portable)
```text
project-root/
├── AGENTS.md                    # Universal project rules, commands, Do-Not-Repeat memory
├── DESIGN.md                    # UI tokens, component contracts (Web / Mobile)
└── docs/vault/
    ├── changes/<feature>/
    │   ├── spec.md              # Scoped per-feature spec & AC-XX (read first to save tokens)
    │   └── tasks.md             # Scoped per-feature Bolts, files & PASS evidence
    ├── CODEBASE.md              # Stage 0: Brownfield grounding (binding gate)
    ├── PRD.md                   # Stage 1: Product requirements, personas, journeys, REQ-XX, decision log
    ├── INTENT.md                # Stage 1: Lean binding contract, non-goals, canonical AC-XX
    ├── UNITS.md                 # Index of links, prerequisites and status
    ├── units/U-001.md           # One deliverable, its Bolts and evidence
    ├── MODEL_SPEC.md            # Stage 2 (ML/AI): Data, eval harness, guardrails
    └── RELEASE.md               # Stage 4: Launch checklist, rollback, ops sign-off
```
