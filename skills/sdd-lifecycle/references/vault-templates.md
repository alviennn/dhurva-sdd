# Living Vault Templates (Keep Lean — Tables & Bullets Only)

Adapted from [Mega-SDD planning](https://github.com/FarhanRiuzaki/Mega-SDD/tree/main/plugins/mega-sdd/skills/plan) and [team PRD](https://github.com/FarhanRiuzaki/Mega-SDD/blob/main/plugins/mega-sdd/skills/emit-prd/references/prd-template.md). Retain the toolkit's validator-compatible Bolt tables and IDs. Write in the team's language. Replace placeholders and remove examples before approval.

For every applicable document, record its revision, source, owner and approval state. Cite a stable section or file and symbol for each important claim. Link rather than duplicate shared decisions. Mark missing evidence UNVERIFIED. A resolved question keeps its original ID, origin, decision, date and impact. Use interactive buttons for unresolved decisions.

| Artifact | Required handoff |
| --- | --- |
| CODEBASE | Observed entry point → consumer → schema → baseline. Link evidence from claims. |
| PRD and INTENT | REQ → UJ → measurable AC. Keep canonical acceptance checks in INTENT. |
| context and AGENTS | F-U / F-S → data and constraints → D / OQ. Preserve locked rules and source references. |
| DESIGN | Cite the affected flow and AC for each screen, state and recovery check. Use the [design outline](ui-design-system.md). |
| MODEL_SPEC | Map each requirement to its dataset revision, baseline, threshold, evaluation command and rollback. Use [ML guidance](ml-ai.md). |
| Unit and Bolt | Cite source, dependency and changed interface. Keep claims, anchors, hard rules, steps and acceptance evidence local to that Unit. |
| RELEASE | Link verified Units, remaining risks, owner, rollback trigger, approval, smoke checks and outcome. |

Use these compact skeletons when creating files in `docs/vault/` and root `AGENTS.md`. Never pad with prose.

> **Scoped Context First (Token Efficiency):** For discrete features or changes, prefer creating **`docs/vault/changes/<feature>/spec.md`** and **`docs/vault/changes/<feature>/tasks.md`**. Load only `AGENTS.md` plus that feature's `spec.md` and `tasks.md` during active sessions—do not load unrelated repo-wide vault docs unless a shared contract or design token is touched.

---

## `docs/vault/changes/<feature>/spec.md` (Scoped Feature Spec)
```markdown
# Change Spec: `<feature-name>`
- **Source:** <brief or PRD section> · **Decision:** <D-ID or pending OQ-ID> · **Revision:** <version>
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
| B1.1 | AC-01 | <primary flow> | <path/a> | todo | pending |
| B1.2 | AC-02 | <recovery> | <path/b> | todo | pending |
```

---

## `docs/vault/CODEBASE.md` (Stage 0 — Brownfield Binding Gate)
```markdown
# Codebase Grounding (Binding Gate)
- **Source:** <revision, paths, entry point, caller and test> · **Open items:** <OQ-ID, severity, owner>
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
---
title: "<nama produk> — PRD"
version: "<revisi>"
date: "<YYYY-MM-DD>"
classification: Internal
mode: forward
maturity: draft
source: "<brief atau bukti sistem lama>"
---

# <Nama produk> — PRD

Pemilik <peran> · Platform <cakupan> · Persetujuan <revisi, tanggal, pemberi keputusan>

## 1. Latar Belakang & Tujuan
### 1.1 Latar Belakang
<Siapa yang mengalami masalah, dalam kondisi apa, dampak dan sumber bukti.>
### 1.2 Tujuan
| Sasaran | Baseline | Target | Cara ukur | Sumber |
| --- | --- | --- | --- | --- |
| <hasil pengguna> | UNVERIFIED | <ambang> | <pengukuran> | <rujukan> |

## 2. Aktor
| Aktor | Tanggung jawab dan batas akses | Sumber |
| --- | --- | --- |
| <peran> | <aksi yang boleh dan tidak boleh dilakukan> | <rujukan> |

## 3. Kebutuhan Fungsional
### 3.1 <Modul>
| ID | Prioritas | Perilaku dan aturan bisnis | Alur | Kriteria | Sumber |
| --- | --- | --- | --- | --- | --- |
| REQ-01 | P0 | <pemicu dan hasil> | UJ-1 | AC-01 | <keputusan atau bukti> |

### Non-Goals
<Di luar rilis ini dan alasan.>

## 4. User Journey
### UJ-1 — <tujuan aktor>
- Aktor, kondisi awal dan pemicu <...>
- Langkah pengguna → respons sistem → perubahan data <...>
- Gagal, pembatalan, pemulihan dan kondisi akhir <...>
- Rujukan REQ-01 → AC-01 di INTENT.md

## 5. Kebutuhan Non-Fungsional
| Aspek | Batas yang disepakati | Verifikasi | Sumber |
| --- | --- | --- | --- |
| Performa | <beban dan ambang> | <uji> | <bukti> |
| Keamanan | <akses dan data> | <uji izin dan penolakan> | <bukti> |
| Ketersediaan | <target dan pemulihan> | <simulasi> | <bukti> |
| Kepatuhan dan batas lain | <aturan relevan> | <pemeriksaan> | <versi> |

## 6. Open Items
| ID | Pertanyaan atau keputusan | Prioritas | Asal | Pemilik | Status dan dampak |
| --- | --- | --- | --- | --- | --- |
| OQ-FL-1 | <ketidakpastian> | P1 | UJ-1 | <peran> | <terbuka atau keputusan D-001> |

### Riwayat keputusan
- D-001 · <tanggal, alasan, pemberi persetujuan, revisi dan AC terdampak>.
```

## `docs/vault/context.md` (shared references for guarded work)
```markdown
---
type: context
vault_version: "<revision>"
project_shape: "<web, mobile, api, ML or mixed>"
implementation_mode: "<greenfield, existing or migration>"
prd_status: "<approved revision>"
---
# <Product> — Context
## Overview
<Actors, problem and measurable outcome. Cite the PRD section.>
## Flows
### F-U-001
<UJ-1, actor, preconditions, ordered transitions, failure, recovery and outcome.>
### F-S-001
<Background trigger, ownership, effects, retry and cancellation if applicable.>
## Data model
<Entities, relationships, constraints, verified schema or DBML when applicable.>
## Constraints
<Technical, business, nonfunctional and visual limits with evidence.>
## Decisions
### D-001
<Choice, alternatives, reason, consequences, approval and source.>
## Open Questions
- [ ] OQ-FL-1 [P1] [business] [origin: F-U-001] <owner and question>
```

For a short brief, capture the original request, decisions, product, users, problem, goals, scope, exclusions, constraints, implementation mode and unknowns. For a reverse PRD cite observed behavior and mark maturity draft until reviewed. When regenerating, retain resolved questions and approvals. Read only the referenced sections. Keep durable invariants in AGENTS.md and reference them from each relevant Unit.

## `docs/vault/INTENT.md` (Stage 1 — Lean Binding Contract & `AC-XX` Gate)
```markdown
# Project Intent
- **PRD source:** <revision and REQ IDs> · **Flow:** <UJ ID> · **Decision references:** <D-ID>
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
---
id: U-001
title: "<kata kerja dan hasil terukur>"
context_source: "context.md#F-U-001"
prd_source: "PRD.md#REQ-01"
task_type: build
grounding_confidence: unverified
module: "<modul>"
depends_on: []
target_files: ["src/example.py"]
existing_interfaces: []
acceptance_test: "<perintah uji yang dikonfirmasi>"
binding_refs: []
---

## Unit 1: <Hasil terukur>

### Goal
<Perubahan yang dialami aktor dalam F-U-001.>

### Context
- **Files:** `src/example.py`
- <Kontrak yang dipakai, prasyarat dan risiko utama.>

### Claims
| Klaim | Bukti | Status |
| --- | --- | --- |
| <perilaku awal> | <lokasi atau tes> | UNVERIFIED |

### Anchors
- <jalur, simbol atau kontrak dan revisi terakhir yang diperiksa>

### Hard rules
- <Invarian yang harus tetap benar dan cara mengujinya.>

### Implementation steps
1. Reproduksi kondisi awal dan tulis tes untuk AC-01.
2. Terapkan perubahan terbatas pada target, lalu uji alur utama dan pemulihan.

### Acceptance criteria
- AC-01 · <kondisi awal → aksi → hasil yang dapat diamati>

| Bolt | Criteria | Description | Status | Verification Evidence |
| --- | --- | --- | --- | --- |
| B1.1 | AC-01 | <satu perubahan teruji> | todo | pending |

### Out of scope
- <batas perubahan dan dependensi yang tidak boleh disentuh>

### Resume an Incomplete Bolt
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
- **Source:** <revision, Units and AC evidence> · **Approval:** <Gate 3 decision, approver, timestamp>
- **Residual risks:** <open item, mitigation, owner, review date>
- **Version / Tag:** `<vX.Y.Z>` | **Date:** YYYY-MM-DD | **Tracks:** `<Web/Mobile/ML>`
- **Pre-Flight Checks:** Build `[ ]` | Tests `[ ]` | Security `[ ]` | Env/Secrets `[ ]` | Rollback `[ ]`
- **Rollout:** `<order, health signal, rollback trigger, responsible person>`
- **Rollback Command / Steps:** `<exact steps>`
- **Post-Deploy Smoke Test:** `<verified results>`
```
