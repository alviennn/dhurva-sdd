# SDD Toolkit — Universal Spec-Driven Development for AI Coding Agents

**Spec-Driven Development (SDD)** toolkit yang **multi-agent** (Antigravity, Claude Code, Codex, Cursor, Windsurf, GitHub Copilot) untuk membangun **Website, Mobile, hingga ML/AI** dari nol hingga **Production**.

Menggantikan *ad-hoc vibe coding* dengan pipeline terstruktur:
**`Stage 0: Ground → Stage 1: Intent → Stage 2: Units & Specs → Stage 3: Bolts → Stage 4: Release`**

---

## Fitur Utama

- **Brownfield Codebase Grounding (*Binding Gate*):** Pada repo lama, agent wajib memetakan codebase nyata dulu ke `docs/vault/CODEBASE.md` sebelum merancang atau menulis kode.
- **Anti-Hallucination Guarantees:** Wajib verifikasi path, symbol, schema, API, dan package nyata sebelum diklaim; dilarang mengarang; wajib bukti verifikasi segar (build/test/screenshot/eval) sebelum klaim selesai.
- **Interactive Decision Protocol:** Di semua fase (termasuk tengah development/Bolt), agent otomatis berhenti dan bertanya dengan **pilihan ganda** (opsi **`(Recommended)`** selalu pertama beserta alasan/trade-off singkat).
- **Continuous-Sync Living Vault:** `AGENTS.md`, `DESIGN.md`, dan `docs/vault/{CODEBASE,INTENT,UNITS,MODEL_SPEC,RELEASE}.md` selalu disinkronkan setelah tiap Bolt + *Two-Strike Persistence* agar aturan/koreksi tidak pernah terulang.
- **Progressive Disclosure (Hemat Token):** Rule global hanya ~83 baris; track domain (**Web**, **Mobile**, **ML/AI**, **Production**) hanya dimuat saat dibutuhkan.
- **Multi-Agent Portable:** Satu Living Vault (`AGENTS.md` + `docs/vault/`) bisa dipakai lintas agent tanpa kehilangan konteks.

---

## Struktur Repository

```text
sdd-toolkit/
├── rules/
│   └── GLOBAL_SDD.md                 # Tier 1: Global rule (~83 baris, hemat token)
├── skills/
│   └── sdd-lifecycle/
│       ├── SKILL.md                  # Master playbook 5-stage SDD
│       └── references/
│           ├── web.md                # Track Website / Web App / API
│           ├── mobile.md             # Track Mobile (iOS / Android / Flutter / RN)
│           ├── ml-ai.md              # Track ML / AI / LLM / RAG / Agents
│           ├── production.md         # Stage 4: Production Release & Ops Gate
│           ├── vault-templates.md    # Template ringkas Living Vault
│           └── multi-agent.md        # Panduan & adapter lintas agent
├── templates/                        # Starter file untuk bootstrap proyek baru
│   ├── AGENTS.md
│   ├── CLAUDE.md
│   ├── cursor-sdd.mdc
│   └── copilot-instructions.md
└── scripts/
    ├── install.ps1                   # Installer otomatis Windows (PowerShell)
    └── install.sh                    # Installer otomatis macOS / Linux (Bash)
```

---

## Cara Install

### 1. Install Global di PC (Sekali saja per perangkat)

#### Windows (PowerShell)
```powershell
git clone https://github.com/alviennn/sdd-toolkit.git
cd sdd-toolkit

# Install untuk Antigravity / Gemini (default)
.\scripts\install.ps1 -Target antigravity

# Atau install untuk semua agent sekaligus (Antigravity + Claude Code + Codex)
.\scripts\install.ps1 -Target all
```

#### macOS / Linux (Bash)
```bash
git clone https://github.com/alviennn/sdd-toolkit.git
cd sdd-toolkit
chmod +x scripts/install.sh

# Install untuk Antigravity / Gemini
./scripts/install.sh --target antigravity

# Atau install untuk semua agent sekaligus (Antigravity + Claude Code + Codex)
./scripts/install.sh --target all
```

Lokasi target global installer:
| Agent | File Global Rule | Folder Skill |
| --- | --- | --- |
| **Antigravity / Gemini** | `~/.gemini/config/GEMINI.md` | `~/.gemini/config/skills/sdd-lifecycle/` |
| **Claude Code** | `~/.claude/CLAUDE.md` | `~/.claude/skills/sdd-lifecycle/` |
| **Codex CLI** | `~/.codex/AGENTS.md` | `~/.codex/skills/sdd-lifecycle/` |

---

### 2. Bootstrap ke Proyek (Opsional — untuk Multi-Agent / Tim)

Jika ingin repo proyekmu langsung punya `AGENTS.md`, folder `docs/vault/`, dan adapter untuk **Claude Code, Cursor, dan GitHub Copilot**:

#### Windows
```powershell
.\scripts\install.ps1 -Project "D:\Project\nama-proyek-kamu"
```

#### macOS / Linux
```bash
./scripts/install.sh --project "/path/to/nama-proyek-kamu"
```

---

## Cara Penggunaan Sehari-hari

### A. Memulai Proyek Baru (Greenfield)
Buka folder proyek di agent pilihanmu (Antigravity / Claude Code / Codex / Cursor) dan mulai chat baru:
> *"Aku mau bikin aplikasi [Web / Mobile / ML-AI] untuk [tujuan proyek]."*

Agent otomatis masuk **Stage 1 (Intent)**, mengajukan pertanyaan pilihan ganda (`(Recommended)` pertama), menyusun `docs/vault/INTENT.md`, lalu lanjut ke **Stage 2 (Units & Design/Model Spec)** setelah kamu setujui.

### B. Menambah Fitur di Repo Lama (Brownfield)
> *"Aku mau tambah fitur [nama fitur] di repo ini."*

Agent otomatis menjalankan **Stage 0 (Brownfield Codebase Grounding)** dulu untuk memetakan codebase nyata ke `docs/vault/CODEBASE.md` (*Binding Gate*) sebelum menyusun Intent dan Units.

### C. Pindah Agent di Tengah Proyek (Multi-Agent Handoff)
Karena semua memori ada di `AGENTS.md` dan `docs/vault/`, kamu bebas berpindah agent kapan saja (mis. plan di Antigravity → coding Bolt di Claude Code/Cursor → audit di Codex). Di agent baru, cukup ketik:
> *"Baca `AGENTS.md` dan `docs/vault/`, lalu lanjutkan Bolt berikutnya di `docs/vault/UNITS.md`."*

### D. Jalur Cepat (Escape Hatch)
Untuk pertanyaan singkat, typo, atau bugfix kecil, agent otomatis melewati Gate. Kamu juga bisa memaksa jalur cepat kapan saja dengan bilang: *"langsung coding"* atau *"skip spec"*.

---

## Tips Hemat Token
1. Buka **chat baru** setelah **Gate 2** (saat spec `INTENT.md`, `UNITS.md`, `DESIGN.md`/`MODEL_SPEC.md`, dan `AGENTS.md` sudah disetujui) sebelum masuk **Stage 3 (Bolts)**.
2. Gunakan `/compact` jika satu sesi Bolt mulai panjang.
3. Jangan taruh dokumentasi panjang di `AGENTS.md` — jaga tetap ringkas (tabel & poin) dan simpan detail per domain di `docs/vault/`.

---

## License
MIT License.
