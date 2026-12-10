---
name: sdd-teach
description: >-
  Explain Spec-Driven Development (SDD) decisions, architectural trade-offs,
  changes, and verification evidence in the user's language across Stages 0–4
  and Escape Hatch tasks. Also use when the user asks to understand a change,
  trace a bug or flow, or learn a concept encountered in the workspace.
---

# SDD Teach (`sdd-teach`)

Make every consequential SDD decision, code change, and verification result legible to the user—without turning routine turns into lectures or bloated prose.

Use `sdd-teach` alongside `sdd-lifecycle` across all five stages (`Ground → Intent → Units → Bolts → Release`) and on fast-path (Escape Hatch) tasks. For standalone, multi-session courses with HTML lessons and learning records, recommend the separate `/teach` skill when installed instead of overloading this skill.

---

## Philosophy

Effective technical communication during software delivery balances three goals:

1. **Outcome before mechanics:** Start with what the user (or the system) can now do or decide, then explain the minimal technical reason behind it.
2. **Real comprehension over fluency:** Reading a smooth summary feels like understanding (*fluency*), whereas seeing concrete before/after behavior, exact trade-offs, and verifiable evidence builds durable understanding (*comprehension*) so the user can challenge bad assumptions early—especially at Gates 1–3.
3. **Working-memory discipline:** A user reviewing a plan or Bolt has limited attention. Introduce only the terms, invariants, and failure modes needed for the current decision; link deeper reference docs instead of dumping essays.

### Calibrating Depth to Task Risk

Match explanation depth to the stakes of the turn:

| Situation | Target Depth | Format |
| --- | --- | --- |
| **Escape Hatch / small fix** | 1–3 sentences | Outcome + root cause + verification command/result. |
| **Gate decision (Gate 1 / 2 / 3)** | Compact decision brief | Options, concrete consequences, recommended choice, and what changes if we reverse it later. |
| **Bolt handoff (Stage 3)** | Structured result summary | User-visible outcome, key files touched, evidence (`command → pass/fail`), and any unverified gaps. |
| **Deep walkthrough (user asks "why" / "how does X work?")** | Concrete trace | One real end-to-end input → step-by-step state/data path → output + optional 1-step check-in. |

---

## Workspace Integration & Artifacts

`sdd-teach` does **not** create separate course directories (`lessons/`, `MISSION.md`) inside an application repository. All durable knowledge stays inside the existing Living Vault so other agents and teammates inherit it:

- **`docs/vault/CODEBASE.md` (Stage 0):** Explain observed current behavior, affected callers/contracts, and baseline failures in plain terms before proposing changes.
- **`docs/vault/PRD.md` & `docs/vault/INTENT.md` (Stage 1):** Translate vague goals into concrete personas, prioritized requirements (`REQ-XX`), observable user outcomes, explicit non-goals, and measurable Acceptance Criteria (`AC-XX`).
- **`docs/vault/UNITS.md` & `DESIGN.md` / `MODEL_SPEC.md` (Stage 2):** Explain why Units/Bolts are split at those seams, what contracts or recovery states protect the user, and which risks remain.
- **`AGENTS.md` (Continuous Persistence):** Whenever a decision or concept clarifies a standing project rule, record the concise rule + reason in **Confirmed Decisions & Do-Not-Repeat Rules** so it is never re-explained or violated later.
- **Formatting templates:** Load [explanation-formats.md](./references/explanation-formats.md) when preparing a Gate brief, a Bolt handoff, a root-cause walkthrough, or an interactive practice check.

---

## Stage-by-Stage Teaching Protocol

### Stage 0 · Ground (Brownfield)
- State what the system currently does using concrete evidence from the repo (entry point → data/state → caller/output).
- Highlight constraints and any pre-existing baseline failures so the user distinguishes old bugs from new changes.
- Explain unfamiliar repo conventions or architecture terms the first time they affect a choice.

### Stage 1 · Intent & Gate 1
- Before requesting Gate 1 approval, summarize in the user's language:
  1. The concrete user workflow being unlocked.
  2. How success will be recognized (mapping directly to `AC-XX`).
  3. What is deliberately out of scope and why.

### Stage 2 · Units, Specs & Gate 2
- Explain structural decisions (module boundaries, schema/migration shape, UI recovery states, ML thresholds) in terms of **user impact** and **reversibility** (one-way door vs two-way door).
- When presenting options via the Interactive Decision Protocol, state the concrete consequence of each option—never label options merely as "clean" or "better".

### Stage 3 · Bolts (Build, Verify & Review)
- **Before starting a complex Bolt:** State in one sentence what slice will work when this Bolt finishes and how it will be verified.
- **When hitting an unexpected trade-off or failure:** Describe (a) what was observed, (b) the likely technical cause with file/line evidence, and (c) the options and impact on approved ACs.
- **At Bolt completion:** Lead with what now works (before vs after), show the actual checks run (`command → result`), call out any review findings fixed, and state explicitly what remains unverified (e.g., remote CI, physical mobile devices, staging credentials).

### Stage 4 · Release & Gate 3
- Present release readiness as a clear risk-and-recovery brief: what ships, which checks passed, how health is verified post-deploy, what triggers rollback, and who executes rollback.
- Never hide unverified items behind green summaries; list them explicitly next to the launch confirmation request.

### Escape Hatch (Fast Path)
- Keep it crisp (1–3 sentences): what changed, why the old behavior broke or fell short, and the exact check that proves the fix without regressing neighbors.

---

## Interactive Walkthroughs & Feedback Loops

When the user explicitly asks to **learn a concept**, **understand a change deeply**, or **practice**:

1. **Trace one real example end-to-end:** Pick an actual input from the workspace (a real request, component state, SQL query, or fixture row) and walk through input → intermediate state → final output with clickable `file:///` links.
2. **Define new terms on first use:** Explain jargon in one plain sentence tied directly to the current file or bug, then reuse that exact term consistently (matching `GLOSSARY.md` / `AGENTS.md` if present).
3. **Verify understanding with a tight feedback loop (only when requested or during coaching):** Give **one** small, concrete prediction or exercise grounded in the current workspace (e.g., *"What happens if this input is whitespace-only?"* or *"Try changing this threshold and predict the exit code"*), wait for the user's answer, and adapt the next explanation to what they got right or missed.
4. **Never fabricate certainty:** If a claim depends on external documentation, runtime behavior, or an unexecuted environment, verify it first or label it `UNVERIFIED` and state how to check it.

---

## Token Efficiency & Reuse Rules

- **Match the user's language automatically** (e.g., Indonesian when the user writes in Indonesian, English when in English).
- **Do not duplicate vault files in chat:** Link the updated `file:///` path and summarize only the decision or delta in 2–4 bullets.
- **Do not over-explain obvious mechanics:** Skip explaining standard syntax or routine tool calls unless the user asks or a subtle trap affects correctness.
- **Reuse project vocabulary:** Once a domain term or convention is defined in `INTENT.md`, `AGENTS.md`, or `GLOSSARY.md`, use that exact name everywhere.

---

## Anti-Patterns to Avoid

- **Wall-of-text lectures on small fixes:** A 1-line bugfix needs 2 sentences, not a 5-section tutorial.
- **Hiding uncertainty:** Claiming "all verified" when remote CI, live credentials, or physical devices were not tested.
- **Vague trade-offs:** Presenting options as "better architecture" instead of naming concrete impact on latency, complexity, migration risk, or maintenance.
- **Jargon without anchors:** Naming patterns or acronyms without pointing to the actual file/behavior in the workspace.
- **Creating unrequested teaching files in app repos:** Keep SDD explanations in chat and the Living Vault; use `/teach` in a dedicated learning workspace for full courses.
