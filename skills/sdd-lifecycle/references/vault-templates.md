# Living Vault Templates (Keep Lean — Tables & Bullets Only)

Use these compact skeletons when creating files in `docs/vault/` and root `AGENTS.md`. Never pad with prose.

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

## `docs/vault/INTENT.md` (Stage 1)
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
# Units & Bolts Breakdown
- **Plan approval:** `<revision, approver, date, approved artifacts>`

## Unit 1: `<Unit Name>`
- **Scope & Interfaces:** `<API/UI/Data contract>`
- **Dependencies / Risks:** `<list>`
- **Acceptance Criteria:** `<checkable list>`

| Bolt | Criteria | Description | Track | Status | Verification Evidence |
| --- | --- | --- | --- | --- | --- |
| B1.1 | AC-01 | `<tight slice>` | Web/Mobile/ML | `todo / in-progress / done` | `<on success: PASS: command or artifact and observed result>` |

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
