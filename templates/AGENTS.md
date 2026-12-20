# Project Agent Rules (Universal Multi-Agent Standard)

- Keep the project-root `/docs/` local. Before creating vault files, ensure the root .gitignore excludes `/docs/` while preserving existing rules. Stage only intended paths. Before each commit inspect `git diff --cached --name-only -- docs/` and block the commit if any root docs are staged. Never force-add them. If `git ls-files -- docs/` lists tracked files, warn and obtain explicit approval before untracking. Preserve local files and existing history. Nested example fixtures remain in scope.

- **Pipeline:** Follow `dhurva-sdd` execution lanes (`direct`, `assisted`, `guarded`: `Ground → Intent & PRD → Units & Design → Bolts → Release`).
- **Scoped Context First (Token Efficiency):** For feature work under `docs/vault/changes/<feature>/`, read only `AGENTS.md` + that folder's `spec.md` and `tasks.md`; open root vault docs only when a shared contract or design token is touched.
- **Living Vault Layout:**
  - `docs/vault/context.md` — Shared flows, data model, constraints, decisions and open items. Load only anchors referenced by the active Unit.
  - `docs/vault/changes/<feature>/{spec,tasks}.md` — Active per-feature scoped spec & Bolt tracker
  - `docs/vault/CODEBASE.md` — Brownfield grounding & baseline (binding gate)
  - `docs/vault/PRD.md` & `docs/vault/INTENT.md` — Product requirements & canonical `AC-XX` contract
  - `docs/vault/UNITS.md` — Short index. Read only the active `docs/vault/units/U-001.md` and necessary referenced contracts. Write Bolts and evidence there. Use workflow.py unit for legacy plans.
  - `DESIGN.md` / `docs/vault/MODEL_SPEC.md` / `docs/vault/RELEASE.md` — UI, ML/AI, and release specs (only when applicable)
- **Decision & Halt Protocol:** On ambiguity, missing required files, vault conflicts or failed validation, stop and align. Use **interactive choice buttons** for every decision, including yes/no, recovery and Gates 1–3. Invoke `request_user_input_async`, `request_user_input`, or the host's equivalent with actual options. Group 1–3 questions, each with 2–4 concise buttons in the user's language, `(Recommended)` first with a brief reason. Include a revise or defer choice for approvals. Wait for explicit submission. A preselection, silence or timeout never authorizes action. Never substitute typed replies, numbered lists or simulated buttons. If no interactive control is available, report `DECISION_PENDING` and pause dependent work until a button-capable session is available.
- **Anti-Hallucination:** Verify paths, symbols, APIs, and commands against the real workspace; run fresh checks before claiming completion.

## Build & Verification Commands
- **Build:** `<fill in>` | **Test:** `<fill in>` | **Lint / Typecheck:** `<fill in>`
- **Vault Check:** `python .sdd/validate-vault.py .` (`--close`, `--close --unit <id>`, `--diff`)

## Third-Party Boundaries
- `<external/managed services vs custom code>`

## Confirmed Decisions & Do-Not-Repeat Rules
| Date | Decision / Rule | Reason |
| --- | --- | --- |
