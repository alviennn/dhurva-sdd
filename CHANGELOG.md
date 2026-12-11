# Changelog

All notable changes to `dhurva-sdd` are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- **Scoped Context per feature:** Support for `docs/vault/changes/<feature>/{spec.md, tasks.md}` in vault templates, multi-agent layout, `SKILL.md`, `GLOBAL_SDD.md`, and `validate-vault.py --change <feature>` so active sessions load only the current change.
- **Zero-Token Lane Router (`route_lane.py`):** Deterministic Python stdlib script (`skills/sdd-lifecycle/scripts/route_lane.py` + `scripts/route_lane.py`, bootstrapped to `.sdd/route_lane.py`) routing tasks into `direct`, `assisted`, or `guarded` execution lanes before creating vault docs.
- **Halt Protocol & Anti-Loop Recovery:** Explicit stop triggers (ambiguous PRD/spec, missing files, vault conflict, failed validator, >2 failed fix attempts) and structured recovery options across `rules/GLOBAL_SDD.md`, `skills/sdd-lifecycle/SKILL.md`, and `references/project-workflows.md`.
- **Git-Diff Drift Detection (`--diff`):** Extended `validate-vault.py` with `--diff`, `--base`, and `--json` to detect unplanned file edits outside declared `UNITS.md`/`tasks.md` scope and identify affected Units for incremental vault sync.
- **Repository Governance:** Added [CONTRIBUTING.md](CONTRIBUTING.md) (invariants, skill/template size budgets, verification rules) and `CHANGELOG.md`.
- **Scenario Fixtures & Automated Coverage:** Added `tests/scenarios/` (`direct`, `guarded`, `brownfield-diff`, `halt-recovery`) plus automated tests for `route_lane.py` and `validate-vault.py --diff` in `tests/test_toolkit.py` and CI.

### Changed
- Slimmed `skills/playwright-cli/SKILL.md` from 510 lines to under 100 lines by offloading extended command tables to `skills/playwright-cli/references/command-reference.md`.
- Trimmed boilerplate from `templates/AGENTS.md` and `templates/PRD.md` to reduce per-turn token overhead.

### Fixed
- Preserve LF in shell installers on Windows checkouts and use explicit UTF-8 decoding for CLI tests and Git output. The router and vault validator now read NUL-delimited Git paths so non-ASCII filenames survive drift checks.

## [0.2.0] - 2026-12-10

### Added
- Modern AI-ready `templates/PRD.md` and Stage 1 `Intent & PRD` workflow mapped to canonical `AC-XX` checks.
- Complete bundled `sdd-teach` skill with `references/explanation-formats.md`, alongside bundled `ponytail` and `playwright-cli`.
- Portable vault validator (`skills/sdd-lifecycle/scripts/validate-vault.py` and `.sdd/validate-vault.py`) with `--close` and `--unit` closure gates.
- Companion skills catalog (`skills/sdd-lifecycle/references/skills-catalog.md`) covering engineering, UI/AntiSlop, Postgres, and Marketing/GTM tracks.
- Runnable Playwright UI example (`examples/web-form/`) and reproducible offline ML evaluation example (`examples/ml-classifier/`).
- Branded `README.md` with `dhurva tech` hero banner, vector architecture SVGs, and isometric blueprint illustration under `assets/`.

## [0.1.0] - 2026-12-09

### Added
- Initial multi-agent Spec-Driven Development toolkit (`rules/GLOBAL_SDD.md`, `skills/sdd-lifecycle/`, domain track references for Web, Mobile, ML/AI, Production, UI Design System, Screens, and Standards).
- Cross-platform PowerShell (`scripts/install.ps1`) and Bash (`scripts/install.sh`) installers with non-destructive `[KEEP]` rule preservation.
- Runnable brownfield CSV export example (`examples/csv-export/`), vault validator, unit tests, and GitHub Actions CI matrix.
