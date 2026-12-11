# Project Agent Rules (Universal Multi-Agent Standard)

- **Pipeline:** Follow `dhurva-sdd` execution lanes (`direct`, `assisted`, `guarded`: `Ground → Intent & PRD → Units & Design → Bolts → Release`).
- **Scoped Context First (Token Efficiency):** For feature work under `docs/vault/changes/<feature>/`, read only `AGENTS.md` + that folder's `spec.md` and `tasks.md`; open root vault docs only when a shared contract or design token is touched.
- **Living Vault Layout:**
  - `docs/vault/changes/<feature>/{spec,tasks}.md` — Active per-feature scoped spec & Bolt tracker
  - `docs/vault/CODEBASE.md` — Brownfield grounding & baseline (binding gate)
  - `docs/vault/PRD.md` & `docs/vault/INTENT.md` — Product requirements & canonical `AC-XX` contract
  - `docs/vault/UNITS.md` — Repo-level Units, Bolts & `PASS:` verification evidence
  - `DESIGN.md` / `docs/vault/MODEL_SPEC.md` / `docs/vault/RELEASE.md` — UI, ML/AI, and release specs (only when applicable)
- **Decision & Halt Protocol:** On ambiguity, missing files, vault conflicts, or failed validation, stop and ask 1–3 multiple-choice questions with `(Recommended)` first. Never guess or loop blindly.
- **Anti-Hallucination:** Verify paths, symbols, APIs, and commands against the real workspace; run fresh checks before claiming completion.

## Build & Verification Commands
- **Build:** `<fill in>` | **Test:** `<fill in>` | **Lint / Typecheck:** `<fill in>`
- **Vault Check:** `python .sdd/validate-vault.py .` (`--close`, `--close --unit <id>`, `--diff`)

## Third-Party Boundaries
- `<external/managed services vs custom code>`

## Confirmed Decisions & Do-Not-Repeat Rules
| Date | Decision / Rule | Reason |
| --- | --- | --- |
