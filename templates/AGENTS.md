# Project Agent Rules (Universal Multi-Agent Standard)

- **Pipeline:** Follow Spec-Driven Development (`Ground → Intent → Units → Bolts → Release`).
- **Source of Truth (Living Vault):**
  - `docs/vault/CODEBASE.md` — Brownfield codebase grounding (binding gate)
  - `docs/vault/PRD.md` — Product requirements, personas, journeys, `REQ-XX` & decision log
  - `docs/vault/INTENT.md` — Lean binding contract, non-goals & canonical `AC-XX`
  - `docs/vault/UNITS.md` — Units, interfaces, ordered Bolts & live status
  - `DESIGN.md` — UI tokens & component contracts (Web / Mobile)
  - `docs/vault/MODEL_SPEC.md` — Data contract, eval harness & guardrails (ML / AI)
  - `docs/vault/RELEASE.md` — Production readiness, rollback & smoke tests
- **Decision Protocol:** On any ambiguity or trade-off, ask 1–3 concise multiple-choice questions with `(Recommended)` first.
- **Anti-Hallucination:** Verify all paths, symbols, APIs, and commands against the real workspace before asserting; run fresh verification before claiming completion.

## Starting a Project or Feature

At SDD intake, invoke the installed `sdd-lifecycle` skill and its applicable stage skills before drafting project artifacts. Use the lifecycle references alongside those skills.

For a migration, shared package, or a new client of an existing service, ground the affected contracts first. Read the matching route in the installed `sdd-lifecycle` skill's `references/project-workflows.md` when available.

- **New project:** When the repo contains only a brief or bootstrap files, begin with `docs/vault/PRD.md` and `docs/vault/INTENT.md`. Define the first user outcome, prioritized requirements (`REQ-XX`), and acceptance checks (`AC-XX`). After plan approval, implement a runnable first slice and record verified commands below.
- **Existing project:** For changes that depend on existing code, configuration, or contracts, begin with `docs/vault/CODEBASE.md`. Trace the affected workflow and record a baseline before editing. Preserve unrelated edits and check the new behavior alongside existing callers. Small fixes can use the fast path with a focused regression check.

## UI Design

For UI work, record semantic tokens, component contracts, screen IDs, flows, and recovery states in `DESIGN.md`. Verify each changed flow with representative data, supported layouts, and the project's input methods.

## Build & Verification Commands

- **Build:** `<fill in>`
- **Test:** `<fill in>`
- **Lint / Typecheck:** `<fill in>`

## Third-Party Boundaries
- `<list external/managed services vs custom code>`

## Confirmed Decisions & Do-Not-Repeat Rules
| Date | Decision / Rule | Reason |
| --- | --- | --- |
