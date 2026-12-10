# PRD: `<Product / Feature Name>`

- **Owner:** `<name / role>` | **Status:** `Draft → Gate 1 Approved → Gate 2 Planned → Shipped`
- **Tracks:** `[ ] Web  [ ] Mobile  [ ] ML/AI` | **Revision:** `v1 (YYYY-MM-DD)`
- **Linked Living Vault:** `docs/vault/CODEBASE.md` *(if brownfield)* · `docs/vault/INTENT.md` · `docs/vault/UNITS.md` · `DESIGN.md` / `MODEL_SPEC.md`

> **Agent & Team Rules:** Build strictly in priority order (`P0 → P1 → P2`). Never implement items under **Explicit Non-Goals**. If any **Open Question** blocks implementation, pause and ask via the Interactive Decision Protocol—never guess. Keep canonical `AC-XX` checks in `INTENT.md` so `validate-vault.py` remains the single closure gate.

---

## 1. Problem Statement & Evidence
- **Core Problem (1–2 sentences):** `<Who faces the problem, when it happens, and what it costs them>`
- **Evidence / Trigger:** `<User feedback, metrics, support issues, or business trigger explaining why now>`
- **Target Personas / Actors:**
  - **Primary:** `<Role, context, primary job-to-be-done>`
  - **Secondary / Admin (if any):** `<Role, permissions, key interaction>`

## 2. Objectives & Success Metrics
| Metric Type | Metric | Baseline | Target | How Measured |
| --- | --- | --- | --- | --- |
| Primary KPI | `<e.g., Booking completion rate>` | `<current or N/A>` | `<target>` | `<analytics / query / test>` |
| Guardrail | `<e.g., Existing CSV export compatibility / p95 latency>` | `<baseline>` | `<must not regress>` | `<automated check / monitoring>` |

## 3. Scope, Explicit Non-Goals & Phasing
- **In-Scope (Phase 1 / MVP):**
  - `<Core capability 1>`
  - `<Core capability 2>`
- **Explicit Non-Goals (Out of Scope — Do Not Build):**
  - `<Deliberately excluded feature, platform, or edge case>`
  - `<Second boundary preventing scope creep>`
- **Future / Fast-Follow (Phase 2+):**
  - `<Deferred enhancement once MVP validates>`

## 4. Core User Journeys & Recovery Flows
1. **Primary Flow (Happy Path):** `<Entry point → user actions → system response → observable end state>`
2. **Key Error / Recovery Flows:**
   - `<Conflict / invalid input / offline / unauthorized state → user feedback → recovery path>`
   - *(For UI features, link concrete Screen IDs and component states in `DESIGN.md` during Stage 2.)*

## 5. Functional Requirements (`REQ-XX` → `AC-XX`)
| ID | Priority | Requirement (What, not implementation) | Linked AC (`INTENT.md`) | Verification Method |
| --- | --- | --- | --- | --- |
| REQ-01 | `P0` | `<Precise observable capability>` | `AC-01` | `<Unit/integration test, browser flow, or eval>` |
| REQ-02 | `P0` | `<Error / recovery or compatibility behavior>` | `AC-02` | `<Automated check / screenshot / fixture>` |
| REQ-03 | `P1` | `<Important secondary requirement>` | `AC-03` | `<Verification method>` |

## 6. Non-Functional Requirements & Guardrails (Invariants)
- **Performance & Scale:** `<Latency budget, payload size, concurrency, or Core Web Vitals target>`
- **Security, Privacy & Permissions:** `<Authn/authz rules, RLS/tenant boundaries, PII handling, audit needs>`
- **Accessibility & Platforms:** `<WCAG AA, keyboard/focus, supported desktop/mobile viewports or OS versions>`
- **Compatibility & System Invariants (Must Not Break):** `<Existing APIs, schemas, callers, or data contracts to preserve>`

## 7. Dependencies, Risks & Open Questions
- **External / Internal Dependencies:** `<APIs, services, datasets, or upstream teams>`
- **Key Risks & Mitigations:** `<Risk → mitigation or fallback>`
- **Open Questions (Blockers Must Be Resolved Before Gate 2):**
  - [ ] **Q1:** `<Unresolved product or constraint question>` — *Owner / Status*

## 8. Product Decision Log (Do Not Re-Litigate)
| Date | Decision | Rejected Alternatives | Rationale |
| --- | --- | --- | --- |
| YYYY-MM-DD | `<Chosen direction>` | `<Option B / C>` | `<Concrete trade-off or constraint>` |
