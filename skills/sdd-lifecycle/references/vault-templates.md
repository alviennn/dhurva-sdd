# Living Vault Templates (Keep Lean — Tables & Bullets Only)

Use these compact skeletons when creating files in `docs/vault/` and root `AGENTS.md`. Never pad with prose.

> **Scoped Context First (Token Efficiency):** For discrete features or changes, prefer creating **`docs/vault/changes/<feature>/spec.md`** and **`docs/vault/changes/<feature>/tasks.md`**. Load only `AGENTS.md` plus that feature's `spec.md` and `tasks.md` during active sessions—do not load unrelated repo-wide vault docs unless a shared contract or design token is touched.

---

## `docs/vault/changes/<feature>/spec.md` (Scoped Feature Spec)
```markdown
# Change Spec: `<feature-name>`
- **Lane:** `assisted / guarded` | **Tracks:** `[ ] Web [ ] Mobile [ ] ML/AI` | **Status:** `Draft / Approved / Done`
- **Problem & Outcome (1–2 lines):** `<what changes for the user>`
- **In-Scope:** `<bullets>` | **Non-Goals:** `<bullets>`
- **Touched Files / Contracts:** `<paths or interfaces>`

## Acceptance Criteria
- [ ] AC-01 — Given `<state>`, when `<action>`, then `<observable result>`.
- [ ] AC-02 — `<recovery or backwards-compatibility check>`.
```

## `docs/vault/changes/<feature>/tasks.md` (Scoped Bolt Tracker)
```markdown
# Tasks: `<feature-name>`

## Unit 1: `<Scoped Unit Name>`
- **Files:** `<path/a, path/b>` *(used by `validate-vault.py --diff`)*

| Bolt | Criteria | Description | Files | Status | Verification Evidence |
| --- | --- | --- | --- | --- | --- |
| B1.1 | AC-01 | `<tight slice>` | `<path/a>` | `todo / in-progress / done` | `<PASS: command → observed result>` |
```

---

## `docs/vault/CODEBASE.md` (Stage 0 — Brownfield Binding Gate)
```markdown
# Codebase Grounding (Binding Gate)
- **Updated:** YYYY-MM-DD | **Branch/Commit:** `<ref>`
- **Stack & Versions:** `<framework, language, runtime, DB, key libs>`
- **Commands:** Build `<cmd>` | Test `<cmd>` | Lint `<cmd>` | Typecheck `<cmd>`

## Directory Map
| Path | Responsibility | Notes |
| --- | --- | --- |

## Verified Patterns, Schemas & Constraints
- **Affected path:** `<entry point → owning module → data or external service → consumers>`
- **Baseline:** `<revision, working directory, command or observation, actual outcome, limitations>`
- **Auth / API / Data:** `<verified facts>`
- **UI / Design / ML Pipelines:** `<verified facts>`
- **Hard Constraints (Do Not Violate):** `<list>`
```

---

## `docs/vault/PRD.md` (Stage 1 — Product Requirements Document)
Use for new products, major features, or multi-module work (standalone copy also available at `templates/PRD.md` in the toolkit repo). Skip on Escape Hatch fixes. Keep requirements linked to canonical `AC-XX` IDs in `INTENT.md` without duplicating prose.
```markdown
# PRD: `<Product / Feature Name>`
- **Owner:** `<role>` | **Status:** `Draft → Gate 1 Approved → Gate 2 Planned → Shipped`
- **Tracks:** `[ ] Web  [ ] Mobile  [ ] ML/AI` | **Revision:** `v1 (YYYY-MM-DD)`

## 1. Problem, Evidence & Personas
- **Problem:** `<1-2 sentences: who, when, cost>`
- **Evidence / Why Now:** `<data, user feedback, or trigger>`
- **Personas:** `<primary + secondary actors>`

## 2. Success Metrics & Guardrails
| Type | Metric | Baseline | Target | Measurement |
| --- | --- | --- | --- | --- |

## 3. Scope, Explicit Non-Goals & Phasing
- **In-Scope (MVP):** `<bullets>`
- **Explicit Non-Goals (Do Not Build):** `<scope-creep firewall>`
- **Fast-Follow (Phase 2+):** `<deferred items>`

## 4. Core User Journeys & Recovery Flows
1. **Happy Path:** `<entry → action → observable result>`
2. **Error / Recovery:** `<failure/conflict → feedback → recovery>`

## 5. Functional Requirements (`REQ-XX` → `AC-XX`)
| ID | Priority | Requirement | Linked AC (`INTENT.md`) | Verification |
| --- | --- | --- | --- | --- |
| REQ-01 | `P0` | `<observable capability>` | `AC-01` | `<test / browser / eval>` |

## 6. Non-Functional Requirements & Guardrails
- **Perf / Security / A11y / Compatibility:** `<hard constraints & invariants>`

## 7. Dependencies, Risks & Open Questions
- **Risks / Dependencies:** `<item → mitigation>`
- [ ] **Q1:** `<unresolved blocker — pause & ask, do not guess>`

## 8. Product Decision Log
| Date | Decision | Rejected Alternatives | Rationale |
| --- | --- | --- | --- |
```

---

## `docs/vault/INTENT.md` (Stage 1 — Lean Binding Contract & `AC-XX` Gate)
```markdown
# Project Intent
- **Tracks:** `[ ] Web  [ ] Mobile  [ ] ML/AI`
- **Goal & Business KPI:** `<1-2 lines>`
- **Target Users:** `<roles/personas>`

## Scope & Non-Goals
- **In-Scope:** `<bullet list>`
- **Non-Goals:** `<bullet list>`

## Confirmed Domain Facts & Constraints
- `<verified facts, compliance, budget, latency, platforms>`

## Approval and changes
- **Approved specification:** `<gate, revision or dated version, approver, decision>`

| AC | Old → new behavior | Approval / revision | Reopen Bolts and rerun |
| --- | --- | --- | --- |

## Acceptance Criteria
- [ ] AC-01 — Given `<starting state>`, when `<actor/action>`, then `<observable result>`.
- **Compatibility (existing systems):** `<existing caller or data case, behavior to preserve>`
```

---

## `docs/vault/UNITS.md` (Stage 2 & 3 Living Tracker)
```markdown
# Unit index
<!-- sdd:units-v1 -->
- **Plan approval:** `<revision, approver, date, approved artifacts>`

| Unit | Outcome | Depends on | Status |
| --- | --- | --- | --- |
| [U-001](units/U-001.md) | First observable flow | None | todo |
```

## `docs/vault/units/U-001.md` (repeat with stable IDs)

Keep the numeric heading unpadded. Put the next independent outcome in U-002.md. Keep the action, path and verification specific. Update status in the index when the Unit changes state. Read only the selected file and necessary shared contracts.

```markdown
## Unit 1: `<Unit Name>`
- **Files:** `<path/a, path/b, dir/>` *(used by `validate-vault.py --diff` for drift detection & incremental sync)*
- **Scope & Interfaces:** `<API/UI/Data contract>`
- **Dependencies / Risks:** `<list>`
- **Acceptance Criteria:** `<checkable list>`

| Bolt | Criteria | Description | Track | Status | Verification Evidence |
| --- | --- | --- | --- | --- | --- |
| B1.1 | AC-01 | `<tight slice>` | Web | todo | pending |

## Resume an Incomplete Bolt
- **Bolt / revision / local edits:** `<current state>`
- **Last check and open issue:** `<result, missing prerequisite or decision>`
- **Next action:** `<one reproducible step>`
```

---

## `AGENTS.md` (Universal Project Rules & Do-Not-Repeat Memory)
```markdown
# Project Agent Rules
- **Source of Truth:** `docs/vault/{CODEBASE,INTENT,UNITS,RELEASE}.md`, `DESIGN.md` / `docs/vault/MODEL_SPEC.md`.
- **Commands:** Build `<cmd>` | Test `<cmd>` | Lint `<cmd>` | Typecheck `<cmd>`
- **Third-Party Boundaries:** `<what is external/managed vs custom>`

## Confirmed Decisions & Do-Not-Repeat Rules
| Date | Decision / Rule | Reason |
| --- | --- | --- |
```

---

## `docs/vault/RELEASE.md` (Stage 4)
```markdown
# Production Release Sign-Off
- **Version / Tag:** `<vX.Y.Z>` | **Date:** YYYY-MM-DD | **Tracks:** `<Web/Mobile/ML>`
- **Pre-Flight Checks:** Build `[ ]` | Tests `[ ]` | Security `[ ]` | Env/Secrets `[ ]` | Rollback `[ ]`
- **Rollout:** `<order, health signal, rollback trigger, responsible person>`
- **Rollback Command / Steps:** `<exact steps>`
- **Post-Deploy Smoke Test:** `<verified results>`
```
