# Contributing to `dhurva-sdd`

Thank you for helping improve `dhurva-sdd`. This toolkit is designed to keep AI coding agents disciplined, portable, and token-efficient. Every contribution must preserve the invariants and size budgets below.

---

## 1. Core Engineering Invariants (Do Not Break)

1. **Multi-agent portability:** Living Vault files (`AGENTS.md`, `DESIGN.md`, `docs/vault/`) and adapter templates (`CLAUDE.md`, `.cursor/rules/sdd.mdc`, `.github/copilot-instructions.md`) must remain plain Markdown usable across Antigravity, Codex CLI, Claude Code, Cursor, and GitHub Copilot.
2. **Cross-OS installers:** Changes to `scripts/install.ps1` and `scripts/install.sh` must stay in lockstep. Keep `scripts/install.sh` in pure **LF (`\n`)** line endings. Installers must **never overwrite** existing user rule files (`[KEEP]` behavior).
3. **Python 3.10+ stdlib only for core scripts:** Core scripts (`skills/sdd-lifecycle/scripts/validate-vault.py`, `skills/sdd-lifecycle/scripts/route_lane.py`, and checkout wrappers under `scripts/`) must not add external third-party dependencies.
4. **Zero-token determinism first:** Prefer deterministic local Python scripts for routing (`route_lane.py`), closure checks (`--close`), and drift detection (`--diff`) over verbose LLM prompt rules or multi-agent roleplay.
5. **Explicit Halt & Anti-Loop Guardrails:** Do not weaken the Halt Protocol, Gate 1–3 approvals, or evidence-before-claims requirements in `rules/GLOBAL_SDD.md` or `skills/sdd-lifecycle/SKILL.md`.
6. **Backward compatibility for consumers:** Existing commands from a toolkit checkout (`python scripts/validate-vault.py <project>`) and consumer roots (`python .sdd/validate-vault.py .`) must remain compatible.

---

## 2. Token-Efficiency & Size Budgets

To prevent prompt bloat and context snowballing across sessions:

| Asset Type | Target Size | Hard Limit | Rule |
| --- | --- | --- | --- |
| `skills/*/SKILL.md` | **<= 300 lines** | **400 lines** | Move detailed tables, command lists, and formats into `references/` via progressive disclosure. |
| `rules/GLOBAL_SDD.md` | **<= 16 KB** | **18 KB** | Must stay well below 24 KB host rule caps. |
| `templates/*.md` | **<= 60 lines** | **80 lines** | Tables and compact bullets only; zero boilerplate prose. |
| Scoped vault docs (`docs/vault/changes/<feature>/{spec,tasks}.md`) | **<= 1 screen each** | — | Load only the active change folder during routine Bolts. |

---

## 3. Adding or Updating Skills

- **Complete, operational custom skills:** Any custom skill authored for this repo must include valid YAML frontmatter (`name`, `description`), clear scope/philosophy, workspace/artifact conventions, concrete procedures, verification/feedback loops, and anti-patterns—never thin stubs.
- **Zero name collisions:** Check against widely used external skill packs before naming a new bundled skill (for example, `sdd-teach` is prefixed to avoid colliding with standalone `/teach`).
- **Keep external packs out of `skills/`:** Reference third-party skill ecosystems in `skills/sdd-lifecycle/references/skills-catalog.md` rather than vendoring large external repos into `dhurva-sdd`.
- **Installer parity:** When adding or renaming a bundled skill under `skills/`, update `scripts/install.ps1`, `scripts/install.sh`, `skills/sdd-lifecycle/references/skills-catalog.md`, and `README.md` together.

---

## 4. Verification Checklist Before Opening a PR

Run all checks locally from the repository root:

```sh
python -m unittest discover -s tests -v
python -m unittest discover -s examples/csv-export -v
python -m unittest discover -s examples/ml-classifier -v
python scripts/validate-vault.py examples/csv-export --close
python scripts/validate-vault.py examples/ml-classifier --close
python scripts/validate-vault.py examples/web-form --close
```

If you touch `examples/web-form/` or UI browser workflows, also run the Playwright suite:

```sh
python -m unittest discover -s examples/web-form -v
```

### Commit & PR Hygiene
- Split commits per logical section (e.g., scripts, skills, docs, tests, CI) using clear Conventional Commits (`feat(...)`, `fix(...)`, `docs(...)`, `test(...)`, `ci(...)`).
- Do not commit internal working scratch notes, `.env` files, or `__pycache__/`.
- Confirm all relative Markdown links pass `test_document_links` in `tests/test_toolkit.py`.
