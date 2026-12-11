# PRD: `<Product / Feature Name>`

- **Owner:** `<role>` | **Status:** `Draft → Gate 1 → Gate 2 → Shipped` | **Tracks:** `[ ] Web [ ] Mobile [ ] ML/AI` | **Rev:** `v1 (YYYY-MM-DD)`
- **Vault Links:** `docs/vault/INTENT.md` · `docs/vault/UNITS.md` · `docs/vault/changes/<feature>/{spec,tasks}.md`

> **Rules:** Build `P0 → P1 → P2`. Never build **Non-Goals**. Halt and ask on any blocking **Open Question**. Canonical `AC-XX` checks live in `INTENT.md` (or scoped `spec.md`).

## 1. Problem, Evidence & Personas
- **Problem (1–2 sentences):** `<who, when, cost>`
- **Evidence / Trigger:** `<data, feedback, or business reason why now>`
- **Personas:** **Primary:** `<role & job>` | **Secondary:** `<role, if any>`

## 2. Success Metrics & Guardrails
| Type | Metric | Baseline | Target | How Measured |
| --- | --- | --- | --- | --- |
| KPI | `<primary metric>` | `<current>` | `<target>` | `<check / query>` |
| Guardrail | `<must-not-regress metric>` | `<baseline>` | `<bound>` | `<automated check>` |

## 3. Scope, Explicit Non-Goals & Phasing
- **In-Scope (Phase 1 / MVP):** `<bullets>`
- **Explicit Non-Goals (Do Not Build):** `<scope-creep firewall>`
- **Fast-Follow (Phase 2+):** `<deferred items>`

## 4. Core User Journeys & Recovery Flows
1. **Happy Path:** `<entry → action → observable result>`
2. **Error / Recovery:** `<conflict / invalid / offline / unauthorized → feedback → recovery>` *(link `DESIGN.md` Screen IDs if UI)*

## 5. Functional Requirements (`REQ-XX` → `AC-XX`)
| ID | Priority | Requirement (What, not how) | Linked AC | Verification |
| --- | --- | --- | --- | --- |
| REQ-01 | `P0` | `<observable capability>` | `AC-01` | `<test / browser / eval>` |
| REQ-02 | `P0` | `<recovery or compatibility rule>` | `AC-02` | `<automated check>` |

## 6. Non-Functional Guardrails (Invariants)
- **Perf / Security / A11y / Compatibility:** `<latency, auth/RLS, WCAG, backwards-compat invariants>`

## 7. Risks, Dependencies & Open Questions
- **Dependencies / Risks:** `<item → mitigation>`
- [ ] **Q1:** `<unresolved blocker — halt until answered>`

## 8. Decision Log
| Date | Decision | Rejected Alternatives | Rationale |
| --- | --- | --- | --- |
| YYYY-MM-DD | `<choice>` | `<option B>` | `<concrete trade-off>` |
